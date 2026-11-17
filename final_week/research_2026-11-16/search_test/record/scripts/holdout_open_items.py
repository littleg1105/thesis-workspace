"""Hold-out check, step after the two Sonnet judges: find the items where their labels differ.

Usage: python holdout_open_items.py <run name> <round name> <journal of the Sonnet judges[,second journal]> [output folder name]
It writes, into the scratch folder holdout_final/:
- two_judges.json: for each item the two rows (label, kind, claim, why, doubt);
- disputed_items.json: the items with two different labels, grouped by story, with the item text only
  (no label, no version, no model), for ONE Opus judge that labels them blind.
It prints counts only. It does not read the key of the round.
"""
import collections
import json
import sys
from pathlib import Path

run_name, round_name, journals = sys.argv[1], sys.argv[2], sys.argv[3].split(",")
OUT_NAME = sys.argv[4] if len(sys.argv) > 4 else "holdout_final"
RT = Path("/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/tuning")
SP = Path("/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/build_lab")
OUT = SP / OUT_NAME
OUT.mkdir(parents=True, exist_ok=True)

seats = collections.defaultdict(dict)
for path in journals:
    labels = {}
    for line in open(path, encoding="utf-8"):
        try:
            d = json.loads(line)
        except Exception:
            continue
        if d.get("type") == "started":
            labels[d["agentId"]] = d.get("label")
        elif d.get("type") == "result":
            r = d.get("result")
            if isinstance(r, str):
                try:
                    r = json.loads(r)
                except Exception:
                    r = None
            seat = (labels.get(d.get("agentId"), "?")).split(":")[0]
            for row in (r or {}).get("rows") or []:
                seats[seat][row["qid"]] = row
print("seats found:", {s: len(r) for s, r in sorted(seats.items())})

items, story_of, project_of = {}, {}, {}
for p in sorted((RT / run_name / "judging" / round_name / "batches").glob("*.json")):
    b = json.load(open(p, encoding="utf-8"))
    for it in b["items"]:
        items[it["qid"]] = it["text"]
        story_of[it["qid"]] = b["story_id"]
        project_of[it["qid"]] = b["project"]
for s in ("judge1", "judge2"):
    lacking = [q for q in items if q not in seats.get(s, {})]
    if lacking:
        raise SystemExit(f"seat {s}: {len(lacking)} labels are missing, for example {lacking[:5]}")

two = {}
pattern = collections.Counter()
groups = collections.defaultdict(list)
for q in sorted(items):
    rows = {s: {k: seats[s][q].get(k) for k in ("label", "kind", "claim", "why", "doubt")} for s in ("judge1", "judge2")}
    two[q] = rows
    a, b = rows["judge1"]["label"], rows["judge2"]["label"]
    if a == b:
        pattern["equal"] += 1
    else:
        pattern["different: " + "/".join(sorted((a, b)))] += 1
        groups[story_of[q]].append({"qid": q, "text": items[q]})
(OUT / "two_judges.json").write_text(json.dumps(two, ensure_ascii=False, indent=1), encoding="utf-8")
disputed = [{"story_id": s, "project": project_of[g[0]["qid"]], "n_items": len(g), "items": g} for s, g in sorted(groups.items())]
(OUT / "disputed_items.json").write_text(json.dumps({"n_items": sum(len(g["items"]) for g in disputed), "stories": disputed}, ensure_ascii=False, indent=1), encoding="utf-8")
print("items:", len(items), "| equal labels:", pattern["equal"], "| different labels:", len(items) - pattern["equal"])
for k, v in sorted(pattern.items(), key=lambda x: -x[1]):
    print(f"  {k}: {v}")
print("disputed items by story:", {g["story_id"]: g["n_items"] for g in disputed})
