"""Build the blind judging batches of one run for ALL 15 stories with an answer key (search test).

Usage: python make_batches_all.py <run name> <round name> <per_cell> <versions, comma separated> [allow_short]
The same call as make_batches.py, but the story list is the development stories and then the hold-out
stories of the prompt loop (in the search work all 15 are development stories).
Run from coded_project/secreqgen with PYTHONPATH=src:scripts.
"""
import json
import sys

from tuning_lib import judging as J
from tuning_lib.paths import TUNING_ROOT

run_name, round_name, per_cell, versions = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4].split(",")
flags = set(sys.argv[5:])
if flags - {"allow_short"}:
    raise SystemExit(f"unknown word(s): {sorted(flags - {'allow_short'})}")
splits = json.load(open("scripts/tuning_lib/splits.json", encoding="utf-8"))
stories = splits["dev"] + splits["holdout"]
root = TUNING_ROOT / run_name
d = J.build_batches(root, versions=versions, stories=stories, per_cell=per_cell, seed=20261116, round_name=round_name,
                    allow_short="allow_short" in flags)
print("story set: all 15 | stories:", len(stories))
print("items:", d.n_items)
print("deviations:", d.deviations)
out = []
for p in d.batch_paths:
    b = json.load(open(p, encoding="utf-8"))
    print(p.name, b["n_items"])
    out.append({"story_id": p.stem, "n_items": b["n_items"]})
print("ARGS:", json.dumps(out))
