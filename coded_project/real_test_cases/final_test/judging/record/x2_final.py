"""Mattermost search check (run x2), last step: the final label of each item, and the scores.

Same as holdout_final.py with one difference (lock line of commit b12f5af, point 4): the main session reads
each disputed item and each item with a U label and makes the final label. So a decision of the main session
in <folder>/main_session_decisions.json wins over the labels of the judges for that item.

Usage: python holdout_final.py <run name> <round name> <journal of the Opus judge, or the word none> <baseline> [folder name]
Final label of an item:
- the common label of the two Sonnet judges; or
- for an item with two different Sonnet labels: the label that two of the three judges gave (the third is
  the Opus judge); or
- if the three labels differ: the decision of the main session, read from holdout_final/main_session_decisions.json
  (a JSON object: qid -> {"label": "S"|"G"|"U", "kind": "...", "why": "..."}).
It writes a judgments file with the one seat "final" and scores it with the scoring function of the lab
(scores.md and scores.json of the round then hold the final labels).
Run from coded_project/secreqgen with PYTHONPATH=src:scripts.
"""
import collections
import json
import sys
from pathlib import Path

from tuning_lib import judging as J
from tuning_lib.paths import TUNING_ROOT

run_name, round_name, j_opus, baseline = sys.argv[1:5]
OUT_NAME = sys.argv[5] if len(sys.argv) > 5 else "holdout_final"
SP = Path("/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/build_lab")
OUT = SP / OUT_NAME
two = json.load(open(OUT / "two_judges.json", encoding="utf-8"))
disputed = {it["qid"] for g in json.load(open(OUT / "disputed_items.json", encoding="utf-8"))["stories"] for it in g["items"]}

opus = {}
if j_opus != "none":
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
lacking = sorted(disputed - set(opus))
if lacking:
    raise SystemExit(f"the Opus judge gave no label for {len(lacking)} disputed item(s): {lacking[:8]}")
main_path = OUT / "main_session_decisions.json"
main = json.load(open(main_path, encoding="utf-8")) if main_path.is_file() else {}

round_dir = TUNING_ROOT / run_name / "judging" / round_name
story_of = {}
for p in sorted((round_dir / "batches").glob("*.json")):
    b = json.load(open(p, encoding="utf-8"))
    for it in b["items"]:
        story_of[it["qid"]] = b["story_id"]

judgments = collections.defaultdict(lambda: collections.defaultdict(list))
how = collections.Counter()
open_three = []
for q, rows in sorted(two.items()):
    r1, r2 = rows["judge1"], rows["judge2"]
    if q in main:
        src, how_key = main[q], "main session"
    elif q not in disputed:
        src, how_key = r1, "two Sonnet judges equal"
    else:
        o = opus[q]
        if o["label"] == r1["label"]:
            src, how_key = r1, "Opus with Sonnet judge 1"
        elif o["label"] == r2["label"]:
            src, how_key = r2, "Opus with Sonnet judge 2"
        elif q in main:
            src, how_key = main[q], "main session (three different labels)"
        else:
            open_three.append(q)
            continue
    how[how_key] += 1
    judgments[story_of[q]]["final"].append({"qid": q, "label": src["label"], "kind": src.get("kind") or "none",
                                            "claim": src.get("claim") or "", "why": src.get("why") or "", "doubt": bool(src.get("doubt"))})
print("items:", len(two), "| how the final label was made:", dict(how))
if open_three:
    print("STOP: three different labels and no decision of the main session for:", open_three)
    raise SystemExit(1)
out = SP / f"judgments_{run_name}_{round_name}.json"
out.write_text(json.dumps(judgments, ensure_ascii=False, indent=1), encoding="utf-8")
s = J.score(out, round_dir / "private" / "key.json", baseline=baseline)
print("warnings:", s.get("warnings"))
print("scores written to:", round_dir / "scores.md")
