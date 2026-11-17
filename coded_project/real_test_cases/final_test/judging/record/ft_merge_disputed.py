"""Final test, measure 2: put the disputed items of the two rounds of one product into one file for the ONE Opus judge.

Usage: python ft_merge_disputed.py <project>
Reads ft_<project>_std/disputed_items.json and ft_<project>_oth/disputed_items.json (made by holdout_open_items.py),
writes ft_<project>_all/disputed_items.json. Prints counts only.
"""
import json
import sys
from pathlib import Path

SP = Path("/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/build_lab")
project = sys.argv[1]
stories = []
for rnd in ("std", "oth"):
    stories += json.load(open(SP / f"ft_{project}_{rnd}" / "disputed_items.json", encoding="utf-8"))["stories"]
out = SP / f"ft_{project}_all"
out.mkdir(parents=True, exist_ok=True)
n = sum(len(g["items"]) for g in stories)
(out / "disputed_items.json").write_text(json.dumps({"n_items": n, "stories": stories}, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{project}: {n} disputed items in {len(stories)} story texts")
