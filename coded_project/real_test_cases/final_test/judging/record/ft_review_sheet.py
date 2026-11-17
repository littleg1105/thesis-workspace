"""Final test, measure 2: the sheet for the review by the main session (arm and model hidden).

It lists (a) each drawn requirement where the two Sonnet judges gave different labels, with the row of the Opus judge,
and (b) each requirement where both Sonnet judges gave U. The key of a round is NOT read, so the sheet shows no arm.

Usage: python ft_review_sheet.py <project> <journal of the Opus judge of the product>
Writes ft_review/<project>.md and prints counts only.
"""
import collections
import json
import sys
from pathlib import Path

RT = Path("/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/tuning")
SP = Path("/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/build_lab")
project, j_opus = sys.argv[1], sys.argv[2]

opus = {}
for line in open(j_opus, encoding="utf-8"):
    try:
        d = json.loads(line)
    except Exception:
        continue
    if d.get("type") == "result":
        r = d.get("result")
        if isinstance(r, str):
            try:
                r = json.loads(r)
            except Exception:
                r = None
        for row in (r or {}).get("rows") or []:
            opus[row["qid"]] = row

lines, counts = [f"# Review sheet, {project} (arm and model hidden)", ""], collections.Counter()
for rnd in ("std", "oth"):
    two = json.load(open(SP / f"ft_{project}_{rnd}" / "two_judges.json", encoding="utf-8"))
    text, story_of = {}, {}
    for p in sorted((RT / f"ft_a_{project}" / "judging" / rnd / "batches").glob("*.json")):
        b = json.load(open(p, encoding="utf-8"))
        for it in b["items"]:
            text[it["qid"]] = it["text"]
            story_of[it["qid"]] = b["story_id"]
    for q in sorted(two):
        a, b = two[q]["judge1"], two[q]["judge2"]
        if a["label"] == b["label"] and a["label"] != "U":
            continue
        o = opus.get(q)
        if a["label"] != b["label"]:
            labels = [a["label"], b["label"], o["label"] if o else "?"]
            two_of_three = max(set(labels), key=labels.count) if labels.count(max(set(labels), key=labels.count)) >= 2 else "none"
            kind = f"DISPUTED {a['label']}/{b['label']}, Opus {o['label'] if o else '?'} -> two of three: {two_of_three}"
            counts["disputed"] += 1
            counts[f"disputed, two of three = {two_of_three}"] += 1
        else:
            kind = "TWO U"
            counts["two U"] += 1
        lines += [f"## {q} [{kind}]", "", text[q].strip(), ""]
        for name, row in (("J1", a), ("J2", b), ("Opus", o)):
            if row:
                lines.append(f"- {name}: {row['label']} ({row.get('kind') or 'none'}){' DOUBT' if row.get('doubt') else ''} | claim: {row.get('claim') or ''} | why: {row.get('why') or ''}")
        lines.append("")
out = SP / "ft_review"
out.mkdir(parents=True, exist_ok=True)
(out / f"{project}.md").write_text("\n".join(lines), encoding="utf-8")
print(f"{project}: {dict(counts)}; sheet: {out / (project + '.md')} ({sum(len(l) for l in lines)} characters)")
