"""Compare the labels of the four Opus judges with the labels of the Sonnet judge on the blind check sample of round 2.

Usage: python score_opus_check_r2.py <journal of the Opus workflow>
Read only, except one result file in the scratch folder.
"""
import collections
import json
import sys
from pathlib import Path

SP = Path("/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/build_lab")
key = json.load(open(SP / "opus_r2_private" / "check_key.json", encoding="utf-8"))

labels = {}
opus = {}
for line in open(sys.argv[1], encoding="utf-8"):
    try:
        d = json.loads(line)
    except Exception:
        continue
    if d.get("type") == "started":
        labels[d["agentId"]] = d.get("label")
    elif d.get("type") == "result":
        lab = labels.get(d.get("agentId"), "?")
        if not lab.startswith("opus-check:"):
            continue
        r = d.get("result")
        if isinstance(r, str):
            try:
                r = json.loads(r)
            except Exception:
                r = None
        for row in (r or {}).get("rows") or []:
            opus[row["qid"]] = row

print("items in the key:", len(key), "| Opus rows:", len(opus), "| missing:", [q for q in key if q not in opus][:5])

conf = collections.Counter()
by_ver = collections.defaultdict(lambda: {"sonnet": collections.Counter(), "opus": collections.Counter()})
by_ver_story = collections.defaultdict(lambda: {"sonnet": collections.Counter(), "opus": collections.Counter()})
agree = collections.Counter()
n = collections.Counter()
disagreements = []
for q, k in key.items():
    if q not in opus:
        continue
    s, o = k["sonnet_label"], opus[q]["label"]
    conf[(s, o)] += 1
    v = k["version"]
    by_ver[v]["sonnet"][s] += 1
    by_ver[v]["opus"][o] += 1
    by_ver_story[(v, k["story_id"])]["sonnet"][s] += 1
    by_ver_story[(v, k["story_id"])]["opus"][o] += 1
    n[v] += 1
    n["all"] += 1
    if s == o:
        agree[v] += 1
        agree["all"] += 1
    else:
        disagreements.append((q, v, k["model"], s, o, opus[q].get("kind"), opus[q].get("claim"), opus[q].get("why")))

L = ["# Blind check of the Sonnet judge by Opus judges (round 2, 4 stories, 96 requirements)", ""]
L.append(f"Agreement on the label: {agree['all']} of {n['all']}.")
for v in ("v0_old", "v2_passage_notes"):
    L.append(f"- {v}: {agree[v]} of {n[v]}")
# kappa
tot = n["all"]
po = agree["all"] / tot if tot else 0
ms = collections.Counter()
mo = collections.Counter()
for (s, o), c in conf.items():
    ms[s] += c
    mo[o] += c
pe = sum(ms[x] * mo[x] for x in "SGU") / (tot * tot) if tot else 0
kappa = (po - pe) / (1 - pe) if pe < 1 else float("nan")
L += ["", f"Cohen's kappa: {kappa:.2f}", "", "## Table: Sonnet label (rows) against Opus label (columns)", "", "| Sonnet | Opus S | Opus G | Opus U |", "|---|---|---|---|"]
for s in "SGU":
    L.append(f"| {s} | {conf[(s, 'S')]} | {conf[(s, 'G')]} | {conf[(s, 'U')]} |")
L += ["", "## S, G, U for each version (48 requirements each)", "", "| version | judge | S | G | U |", "|---|---|---|---|---|"]
for v in ("v0_old", "v2_passage_notes"):
    for j in ("sonnet", "opus"):
        c = by_ver[v][j]
        L.append(f"| {v} | {j} | {c['S']} | {c['G']} | {c['U']} |")
L += ["", "## By story (12 requirements for each version)", "", "| story | version | Sonnet S/G/U | Opus S/G/U |", "|---|---|---|---|"]
for (v, s), d in sorted(by_ver_story.items(), key=lambda x: (x[0][1], x[0][0])):
    L.append(f"| {s} | {v} | {d['sonnet']['S']}/{d['sonnet']['G']}/{d['sonnet']['U']} | {d['opus']['S']}/{d['opus']['G']}/{d['opus']['U']} |")
L += ["", "## Each disagreement", ""]
for q, v, m, s, o, kind, claim, why in sorted(disagreements):
    L.append(f"- {q} ({v}, {m}): Sonnet {s}, Opus {o} ({kind}). Claim: {claim} | Why: {why}")
out = SP / "opus_r2" / "opus_check_result.md"
out.write_text("\n".join(L) + "\n", encoding="utf-8")
print("\n".join(L[:34]))
print("...")
print("disagreements:", len(disagreements), "| file:", out)
