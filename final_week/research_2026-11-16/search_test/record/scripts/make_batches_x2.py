"""Build the blind judging batches of a run on an outside product. Usage:
python make_batches_x.py <run name> <round name> <per_cell> <versions, comma separated> <project> [stories to leave out, comma separated]
A cell that holds fewer requirements than per_cell gives each one that it has (printed as a deviation).
Run from coded_project/secreqgen with PYTHONPATH=src:scripts.
"""
import json
import sys

from tuning_lib import judging as J
from tuning_lib import xproject as X
from tuning_lib.paths import TUNING_ROOT

run_name, round_name, per_cell, versions, project = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4].split(","), sys.argv[5]
leave_out = set(sys.argv[6].split(',')) if len(sys.argv) > 6 else set()
stories = sorted(i for i in X.load_xstories(project) if i not in leave_out)
root = TUNING_ROOT / run_name
d = J.build_batches(root, versions=versions, stories=stories, per_cell=per_cell, seed=20261116, round_name=round_name, allow_short=True)
print("product:", project, "| stories:", len(stories))
print("items:", d.n_items)
print("deviations:", d.deviations)
for p in d.batch_paths:
    b = json.load(open(p, encoding="utf-8"))
    print(p.name, b["n_items"], b.get("project"))
