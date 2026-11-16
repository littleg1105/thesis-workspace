"""Build the blind judging batches of one run. Usage:
python make_batches.py <run name> <round name> <per_cell> <versions, comma separated> [allow_short] [holdout]
- allow_short: a cell that holds fewer requirements than per_cell gives each one that it has;
  the script prints these cells as deviations.
- holdout: the batches are built for the hold-out stories (only for the one hold-out check at the end of the loop).
  Without this word the batches are built for the development stories.
Run from coded_project/secreqgen with PYTHONPATH=src:scripts.
"""
import json
import sys

from tuning_lib import judging as J
from tuning_lib.paths import TUNING_ROOT

run_name, round_name, per_cell, versions = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4].split(",")
flags = set(sys.argv[5:])
unknown = flags - {"allow_short", "holdout"}
if unknown:
    raise SystemExit(f"unknown word(s): {sorted(unknown)}")
splits = json.load(open("scripts/tuning_lib/splits.json", encoding="utf-8"))
stories = splits["holdout"] if "holdout" in flags else splits["dev"]
root = TUNING_ROOT / run_name
d = J.build_batches(root, versions=versions, stories=stories, per_cell=per_cell, seed=20261116, round_name=round_name,
                    allow_short="allow_short" in flags)
print("story set:", "hold-out" if "holdout" in flags else "development", "| stories:", len(stories))
print("items:", d.n_items)
print("deviations:", d.deviations)
for p in d.batch_paths:
    b = json.load(open(p, encoding="utf-8"))
    print(p.name, b["n_items"])
