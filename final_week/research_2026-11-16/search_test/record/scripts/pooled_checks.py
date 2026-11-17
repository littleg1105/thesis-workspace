"""Pool the final labels of several check runs (each with the same three versions).

Usage: python pooled_checks.py <group label>=<run>[,<run>...] [<group label>=...]
For each run it needs the final judgments file judgments_<run>_j1.json (seat "final") in the scratch folder and
the key of round j1. A story value is the mean of the two models of (S share minus U share).
Read only. Run from coded_project/secreqgen with PYTHONPATH=src:scripts.
"""
import collections, json, math, statistics as st, sys
from pathlib import Path

RT = Path("/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/tuning")
SP = Path("/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/build_lab")
V = ["v3_pn_render_fact_hits", "s1_word_3000", "s1_both_3000"]
NAME = dict(zip(V, ["old search", "word search", "embeddings + words"]))


def load(run):
    key = json.load(open(RT / run / "judging" / "j1" / "private" / "key.json", encoding="utf-8"))
    judg = json.load(open(SP / f"judgments_{run}_j1.json", encoding="utf-8"))
    lab = {r["qid"]: r["label"] for seats in judg.values() for r in seats["final"]}
    cell = collections.defaultdict(collections.Counter)
    for q, l in lab.items():
        k = key[q]
        cell[(k["story_id"], k["version"], k["model"])][l] += 1
    nreq = collections.defaultdict(list)
    for f in sorted((RT / run).glob("*/*/records.jsonl")):
        for line in open(f, encoding="utf-8"):
            r = json.loads(line)
            if r.get("requirements"):
                nreq[(r["config_id"], r["model"])].append(len(r["requirements"]))
    return cell, nreq


def story_net(cell, story, version):
    vals = []
    for (s, v, m), c in cell.items():
        if s == story and v == version:
            n = sum(c.values()); vals.append((c["S"] - c["U"]) / n)
    return st.mean(vals)


def report(label, runs):
    cells, nreqs = {}, collections.defaultdict(list)
    for run in runs:
        c, n = load(run)
        cells.update(c)
        for k, v in n.items():
            nreqs[k].extend(v)
    stories = sorted({s for (s, v, m) in cells})
    tot = {v: collections.Counter() for v in V}
    for (s, v, m), c in cells.items():
        tot[v].update(c)
    print(f"\n===== {label}: {len(stories)} stories, runs {', '.join(runs)}")
    for v in V:
        c = tot[v]; n = sum(c.values())
        models = sorted({m for (vv, m) in nreqs if vv == v})
        per_answer = st.mean(st.mean(nreqs[(v, m)]) for m in models)
        # yield for each answer: mean over models of (requirements for each answer * share of the label in the cells of that model)
        ys = collections.Counter()
        for m in models:
            cm = collections.Counter()
            for (s, vv, mm), c2 in cells.items():
                if vv == v and mm == m: cm.update(c2)
            nm = sum(cm.values())
            for l in "SGU": ys[l] += st.mean(nreqs[(v, m)]) * cm[l] / nm / len(models)
        print(f"  {NAME[v]:20s} S {100*c['S']/n:5.1f}  G {100*c['G']/n:5.1f}  U {100*c['U']/n:5.1f}  (n={n}) | for each answer: {per_answer:.2f} requirements, {ys['S']:.2f} S, {ys['G']:.2f} G, {ys['U']:.2f} U")
    for v in V[1:]:
        d = [story_net(cells, s, v) - story_net(cells, s, V[0]) for s in stories]
        se = st.stdev(d) / math.sqrt(len(d))
        print(f"  {NAME[v]} minus old search: mean {100*st.mean(d):+.1f} points, SE {100*se:.1f}, ratio {st.mean(d)/se:+.2f} | stories higher {sum(x > 1e-9 for x in d)}, equal {sum(abs(x) <= 1e-9 for x in d)}, lower {sum(x < -1e-9 for x in d)}")
    d = [story_net(cells, s, V[1]) - story_net(cells, s, V[2]) for s in stories]
    se = st.stdev(d) / math.sqrt(len(d))
    print(f"  word search minus embeddings + words: mean {100*st.mean(d):+.1f} points, SE {100*se:.1f}, ratio {st.mean(d)/se:+.2f}")
    return {s: {v: story_net(cells, s, v) for v in V} for s in stories}


out = {}
for arg in sys.argv[1:]:
    label, runs = arg.split("=", 1)
    out[label] = report(label, runs.split(","))
(SP / "pooled_checks_last.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
