"""Requirements for each answer: how many are specific and supported, generic, or wrong.

The judged shares say "of 100 requirements". A version can also write fewer requirements for each answer.
This table multiplies the two: mean number of requirements for each answer (from the records of the run)
times the judged share of each label (from the judgments of the round).
Usage: python yield_table.py <run name> <round name>
Read only, except one result file in the scratch folder.
"""
import collections
import json
import sys
from pathlib import Path

run_name, round_name = sys.argv[1], sys.argv[2]
RT = Path("/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/tuning")
SP = Path("/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/build_lab")
run = RT / run_name
key = json.load(open(run / "judging" / round_name / "private" / "key.json", encoding="utf-8"))
judg = json.load(open(SP / f"judgments_{run_name}_{round_name}.json", encoding="utf-8"))

# requirements for each answer, from the records (the last good record of each job)
n_req = collections.defaultdict(list)
seen = {}
for f in sorted(run.glob("*/*/records.jsonl")):
    for line in open(f, encoding="utf-8"):
        d = json.loads(line)
        if d.get("error"):
            continue
        seen[(d["config_id"], d["model"], d["story_id"], d["run"])] = int(d.get("n_requirements") or 0)
for (v, m, s, r), n in seen.items():
    n_req[(v, m)].append(n)

# judged shares: cell = (version, model, story); mean over judges, then over stories
cell = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
for story, seats in judg.items():
    for seat, rows in seats.items():
        for r in rows:
            k = key[r["qid"]]
            cell[(k["version"], k["model"], k["story_id"])][seat][r["label"]] += 1
versions = sorted({k["version"] for k in key.values()})
models = sorted({k["model"] for k in key.values()})
stories = sorted({k["story_id"] for k in key.values()})


def share(v, m, lab):
    vals = []
    for s in stories:
        per_seat = []
        for seat, c in cell[(v, m, s)].items():
            n = sum(c.values())
            if n:
                per_seat.append(c[lab] / n)
        if per_seat:
            vals.append(sum(per_seat) / len(per_seat))
    return sum(vals) / len(vals) if vals else float("nan")


L = [f"# Run {run_name}, round {round_name}: requirements for each answer", "",
     "| version | model | answers | requirements for each answer | specific and supported | generic | wrong | specific minus wrong |",
     "|---|---|---|---|---|---|---|---|"]
both = collections.defaultdict(list)
for v in versions:
    for m in models:
        ns = n_req[(v, m)]
        mean_n = sum(ns) / len(ns) if ns else float("nan")
        s, g, u = (share(v, m, x) for x in "SGU")
        L.append(f"| {v} | {m} | {len(ns)} | {mean_n:.2f} | {mean_n * s:.2f} | {mean_n * g:.2f} | {mean_n * u:.2f} | {mean_n * (s - u):+.2f} |")
        both[v].append((mean_n, mean_n * s, mean_n * g, mean_n * u))
    xs = both[v]
    mean = [sum(x[i] for x in xs) / len(xs) for i in range(4)]
    L.append(f"| {v} | both (mean) | | {mean[0]:.2f} | {mean[1]:.2f} | {mean[2]:.2f} | {mean[3]:.2f} | {mean[1] - mean[3]:+.2f} |")
out = SP / f"yield_{run_name}_{round_name}.md"
out.write_text("\n".join(L) + "\n", encoding="utf-8")
print("\n".join(L))
