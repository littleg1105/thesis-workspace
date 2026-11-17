"""Added judge round "nd": the sheet that the main session reads, with the origin hidden.

Usage: python nd_review_sheet.py <session folder with two_judges.json> <tuning root> <journal of the Opus judges|none> <out file>
It lists each item with two different Sonnet labels (with the row of the Opus judge) and each item with two U labels.
It shows the item text and the rows of the judges. It does not read the key of the round: no version and no model.
"""
import json
import sys
from pathlib import Path

session, tuning, opus_journal, out = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], Path(sys.argv[4])
two = json.loads((session / "two_judges.json").read_text(encoding="utf-8"))
opus = {}
if opus_journal != "none":
    labels = {}
    for line in open(opus_journal, encoding="utf-8"):
        try:
            d = json.loads(line)
        except ValueError:
            continue
        if d.get("type") == "started":
            labels[d["agentId"]] = d.get("label")
        elif d.get("type") == "result":
            r = d.get("result")
            if isinstance(r, str):
                try:
                    r = json.loads(r)
                except ValueError:
                    r = None
            if (labels.get(d.get("agentId")) or "").startswith("judge3"):
                for row in (r or {}).get("rows") or []:
                    opus[row["qid"]] = row
texts = {}
for p in sorted(tuning.glob("ft_b_*/judging/nd/batches/*.json")):
    b = json.loads(p.read_text(encoding="utf-8"))
    for it in b["items"]:
        texts[it["qid"]] = (b["project"], b["story_id"], it["text"])
parts = []
n_disputed = n_two_u = 0
for q in sorted(two):
    a, b = two[q]["judge1"], two[q]["judge2"]
    disputed = a["label"] != b["label"]
    two_u = a["label"] == b["label"] == "U"
    if not (disputed or two_u):
        continue
    n_disputed += disputed
    n_two_u += two_u
    project, story, text = texts[q]
    rows = [("Sonnet judge 1", a), ("Sonnet judge 2", b)]
    if q in opus:
        rows.append(("Opus judge", opus[q]))
    elif disputed:
        rows.append(("Opus judge", {"label": "MISSING", "kind": "", "claim": "", "why": "", "doubt": False}))
    labels3 = [r["label"] for _, r in rows]
    majority = max(set(labels3), key=labels3.count) if len(rows) == 3 and max(labels3.count(x) for x in set(labels3)) >= 2 else ("three different" if len(rows) == 3 else a["label"])
    parts.append(f"## {q} ({project}, story {story}) : {'two different labels' if disputed else 'two U labels'}; label by the rule: {majority}\n\n{text}\n\n"
                 + "\n".join(f"- **{name}: {r['label']}** ({r.get('kind') or 'none'}{', doubt' if r.get('doubt') else ''}). Claim: {r.get('claim') or '-'} Why: {r.get('why') or '-'}" for name, r in rows) + "\n")
out.write_text(f"# Added round: items for the main session ({n_disputed} with two different labels, {n_two_u} with two U labels)\n\n" + "\n".join(parts), encoding="utf-8")
print(f"written: {n_disputed} items with two different labels, {n_two_u} with two U labels; Opus rows found: {len(opus)}")
