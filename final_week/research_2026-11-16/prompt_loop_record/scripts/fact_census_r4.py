"""Round 4: what does the sentence about the documented fact change in the answers?

For each version and model, from the records of the run (each good answer):
- requirements for each answer;
- how many requirements cite a passage number in the rationale ("passage N");
- how many different passages one answer cites, and how many requirements repeat a statement
  that another requirement of the same answer already made (same text after "states that" / "shows that").
Read only. It prints a table and two example answers.
"""
import collections
import json
import re
from pathlib import Path

RUN = Path("/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/tuning/r4_screen")
CITE = re.compile(r"\(?passages?\s*\[?(\d+)\]?", re.I)
STATE = re.compile(r"(?:documentation|source code|code|passage\s*\[?\d+\]?)\s+(?:states|shows|says|specifies|indicates|notes|explains|describes)\s+that\s+(.+?)(?:\(passage|\.\s|$)", re.I | re.S)

last = {}
for f in sorted(RUN.glob("*/*/records.jsonl")):
    for line in open(f, encoding="utf-8"):
        d = json.loads(line)
        if d.get("error"):
            continue
        last[(d["config_id"], d["model"], d["story_id"], d["run"])] = d

agg = collections.defaultdict(lambda: collections.Counter())
examples = {}
for (v, m, s, r), d in sorted(last.items()):
    reqs = d.get("requirements") or []
    a = agg[(v, m)]
    a["answers"] += 1
    a["requirements"] += len(reqs)
    passages_cited = set()
    statements = []
    n_cite = 0
    for q in reqs:
        rat = q.get("rationale") or ""
        cites = CITE.findall(rat)
        if cites:
            n_cite += 1
            passages_cited.update(cites)
        st = STATE.search(rat)
        if st:
            statements.append(re.sub(r"\W+", " ", st.group(1).lower()).strip()[:160])
    a["requirements with a passage number in the rationale"] += n_cite
    a["different passages cited (sum over answers)"] += len(passages_cited)
    a["statements found"] += len(statements)
    a["statements that repeat one of the same answer"] += len(statements) - len(set(statements))
    # near repeats: the first 60 characters equal
    heads = [x[:60] for x in statements]
    a["statements with the same first 60 characters as another one"] += len(heads) - len(set(heads))
    if v in ("v3_pn_render_fact", "v2_passage_notes") and s == "BW-S2-005" and r == 1:
        examples[(v, m)] = reqs

rows = ["answers", "requirements", "requirements with a passage number in the rationale", "different passages cited (sum over answers)",
        "statements found", "statements that repeat one of the same answer", "statements with the same first 60 characters as another one"]
versions = ["v2_passage_notes", "v3_pn_render", "v3_pn_render_fact", "v3_pn_render_hits", "v3_pn_render_fact_hits"]
for m in ("qwen3.8:27b", "gemma4:26b"):
    print(f"\n## {m}")
    print("| measure | " + " | ".join(versions) + " |")
    print("|---|" + "---|" * len(versions))
    for row in rows:
        print(f"| {row} | " + " | ".join(str(agg[(v, m)][row]) for v in versions) + " |")
    print("| requirements for each answer | " + " | ".join(f"{agg[(v, m)]['requirements'] / max(1, agg[(v, m)]['answers']):.2f}" for v in versions) + " |")
    print("| share of requirements with a passage number | " + " | ".join(f"{100 * agg[(v, m)]['requirements with a passage number in the rationale'] / max(1, agg[(v, m)]['requirements']):.0f}%" for v in versions) + " |")
    print("| different passages cited for each answer | " + " | ".join(f"{agg[(v, m)]['different passages cited (sum over answers)'] / max(1, agg[(v, m)]['answers']):.2f}" for v in versions) + " |")

for (v, m), reqs in sorted(examples.items()):
    print(f"\n===== EXAMPLE: {v} | {m} | BW-S2-005 | repeat 1 | {len(reqs)} requirements =====")
    for q in reqs:
        print("- TITLE:", q.get("title"))
        print("  DESCRIPTION:", (q.get("description") or "")[:400])
        print("  RATIONALE:", (q.get("rationale") or "")[:500])
        print("  NOTES:", (q.get("implementation_notes") or "")[:300] if q.get("implementation_notes") else "  NOTES: null")
