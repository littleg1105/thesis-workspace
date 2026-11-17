"""Join the manual labels of one story (or of all stories) with the key and with the Sonnet labels.

Usage: python manual_read_score.py <story id> | all
Label file: manual_read/<story>_labels.txt, one line for each code: "R001 S", "R002 G", "R003 U kind: note".
"""
import collections
import json
import sys
from pathlib import Path

OUT = Path("/Users/georgeg/Documents/Uni Docs/Thesis/final_week/research_2026-11-16/search_test/manual_read")
SP = Path("/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/build_lab")
V = ["v3_pn_render_fact_hits", "s1_word_3000", "s1_both_3000", "s1_both_4500"]
NAME = {"v3_pn_render_fact_hits": "PRESENT", "s1_word_3000": "word_3000", "s1_both_3000": "both_3000", "s1_both_4500": "both_4500"}
judg = json.load(open(SP / "judgments_s1b_search_j1.json"))
sonnet = {r["qid"]: r for by in judg.values() for r in by["judge1"]}


def load(sid):
    key = json.load(open(OUT / "private" / f"{sid}_key.json"))
    labels = {}
    for line in open(OUT / f"{sid}_labels.txt", encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        code, _, rest = line.partition(" ")
        label, _, note = rest.partition(" ")
        if label not in ("S", "G", "U"):
            raise SystemExit(f"{sid} {code}: bad label {label!r}")
        if code in labels:
            raise SystemExit(f"{sid} {code}: two lines")
        labels[code] = (label, note.strip())
    missing = sorted(set(key) - set(labels)); extra = sorted(set(labels) - set(key))
    if missing or extra:
        raise SystemExit(f"{sid}: missing {missing[:8]} ({len(missing)}), extra {extra[:8]}")
    return key, labels


def story_table(sid, show=True):
    key, labels = load(sid)
    cnt = collections.defaultdict(collections.Counter)
    agree = collections.Counter(); dis = []
    for code, k in key.items():
        lab, note = labels[code]
        cnt[(k["version"], k["model"])][lab] += 1
        cnt[(k["version"], "all")][lab] += 1
        if k["qid"]:
            s = sonnet[k["qid"]]
            agree["both"] += 1
            if s["label"] == lab:
                agree["equal"] += 1
            else:
                dis.append((code, NAME[k["version"]], k["model"].split(":")[0], lab, s["label"], note, s["why"]))
    if show:
        print(f"== {sid}: {len(key)} requirements | sampled by Sonnet {agree['both']}, equal labels {agree['equal']}")
        for v in V:
            c = cnt[(v, "all")]; n = sum(c.values())
            q = cnt[(v, "qwen3.8:27b")]; g = cnt[(v, "gemma4:26b")]
            print(f"  {NAME[v]:10s} n={n:3d} S {c['S']:3d} G {c['G']:3d} U {c['U']:3d} | of 100: {100*c['S']/n:5.1f} {100*c['G']/n:5.1f} {100*c['U']/n:5.1f} | qwen S,G,U {q['S']},{q['G']},{q['U']} | gemma {g['S']},{g['G']},{g['U']}")
        for d in dis:
            print(f"  differs {d[0]} [{d[1]} {d[2]}] mine {d[3]} / Sonnet {d[4]} | mine: {d[5][:110]} | Sonnet: {d[6][:150]}")
    return key, labels, cnt, agree


if sys.argv[1] != "all":
    story_table(sys.argv[1])
else:
    done = sorted(p.name[: -len("_labels.txt")] for p in OUT.glob("*_labels.txt"))
    total = collections.defaultdict(collections.Counter); agree = collections.Counter(); per_story = {}
    for sid in done:
        key, labels, cnt, ag = story_table(sid, show=False)
        agree.update(ag)
        per_story[sid] = {}
        for v in V:
            for m in ("qwen3.8:27b", "gemma4:26b", "all"):
                total[(v, m)].update(cnt[(v, m)])
            # story value: mean of the two models of (S share - U share), as in the lab
            vals = []
            for m in ("qwen3.8:27b", "gemma4:26b"):
                c = cnt[(v, m)]; n = sum(c.values())
                if n:
                    vals.append((c["S"] / n, c["G"] / n, c["U"] / n))
            per_story[sid][v] = tuple(sum(x[i] for x in vals) / len(vals) for i in range(3))
    print("stories done:", len(done), done)
    print("agreement with the Sonnet judge on the sampled requirements:", agree["equal"], "of", agree["both"])
    for v in V:
        c = total[(v, "all")]; n = sum(c.values())
        print(f"  {NAME[v]:10s} n={n:4d} S {c['S']:4d} G {c['G']:3d} U {c['U']:3d} | of 100: {100*c['S']/n:5.1f} {100*c['G']/n:5.1f} {100*c['U']/n:5.1f}")
        for m in ("qwen3.8:27b", "gemma4:26b"):
            c = total[(v, m)]; n = sum(c.values())
            print(f"      {m:12s} n={n:4d} of 100: {100*c['S']/n:5.1f} {100*c['G']/n:5.1f} {100*c['U']/n:5.1f}")
    base = V[0]
    print("mean of the story differences against the present search (score = S share - U share, story value = mean of the two models):")
    for v in V[1:]:
        d = [100 * ((per_story[s][v][0] - per_story[s][v][2]) - (per_story[s][base][0] - per_story[s][base][2])) for s in done]
        ds = [100 * (per_story[s][v][0] - per_story[s][base][0]) for s in done]
        du = [100 * (per_story[s][v][2] - per_story[s][base][2]) for s in done]
        n = len(d); mean = sum(d) / n
        se = (sum((x - mean) ** 2 for x in d) / (n - 1)) ** 0.5 / n ** 0.5 if n > 1 else float("nan")
        print(f"  {NAME[v]:10s} score {mean:+6.1f} (SE {se:4.1f}, ratio {mean/se if se else float('nan'):+.2f}) | S {sum(ds)/n:+6.1f} | U {sum(du)/n:+6.1f} | up {sum(1 for x in d if x > 0)} equal {sum(1 for x in d if x == 0)} down {sum(1 for x in d if x < 0)}")
    for a, b2 in (("s1_word_3000", "s1_both_3000"), ("s1_both_4500", "s1_both_3000")):
        d = [100 * ((per_story[s][a][0] - per_story[s][a][2]) - (per_story[s][b2][0] - per_story[s][b2][2])) for s in done]
        n = len(d); mean = sum(d) / n
        se = (sum((x - mean) ** 2 for x in d) / (n - 1)) ** 0.5 / n ** 0.5 if n > 1 else float("nan")
        print(f"  {NAME[a]} minus {NAME[b2]}: {mean:+.1f} (SE {se:.1f}, ratio {mean/se if se else float('nan'):+.2f})")
    json.dump({s: {NAME[v]: per_story[s][v] for v in V} for s in done}, open(OUT / "manual_per_story.json", "w"), indent=1)
