"""Check the answers of a judging workflow: does each agent give the rows of its part?

Usage: python check_journal.py <workflow journal.jsonl> <run name> <round name>
Read only.
"""
import json
import sys
from pathlib import Path

journal, run_name, round_name = sys.argv[1], sys.argv[2], sys.argv[3]
RT = Path("/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/tuning")
labels = {}
answers = []
for line in open(journal, encoding="utf-8"):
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
        answers.append((labels.get(d.get("agentId"), "?"), r))

batches = {}
for p in (RT / run_name / "judging" / round_name / "batches").glob("*.json"):
    b = json.load(open(p, encoding="utf-8"))
    batches[b["story_id"]] = [it["qid"] for it in b["items"]]

bad = 0
for label, r in sorted(answers, key=lambda x: x[0]):
    seat, story, span = label.split(":")
    a, b = (int(x) for x in span.split("-"))
    want = batches[story][a - 1:b]
    rows = (r or {}).get("rows") or []
    got = [row.get("qid") for row in rows]
    missing = [q for q in want if q not in got]
    extra = [q for q in got if q not in want]
    dup = len(got) - len(set(got))
    if missing or extra or dup:
        bad += 1
        print(f"{label}: wanted {len(want)}, got {len(got)}, missing {len(missing)} {missing[:4]}, extra {len(extra)} {extra[:4]}, duplicates {dup}")
        print("   notes:", ((r or {}).get("notes") or "")[:300])
print("agents:", len(answers), "| agents with a wrong set of rows:", bad)
