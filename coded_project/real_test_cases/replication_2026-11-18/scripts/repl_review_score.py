"""Replication, after the human review: compare the human labels of the blinded sheet with the key.

It reads review_sheet/human_labels.csv and review_sheet/key_do_not_open/key.json. It stops when a label is
missing or is not S, G or U: run it only after each of the 60 labels is given. It prints, for each method, the
counts of S, G and U by the human labels, and how many human labels equal the label of the AI judges.
It writes review_sheet/human_review_result.json. It changes no label.

Run: python3 scripts/repl_review_score.py
"""

from __future__ import annotations

import collections
import csv
import json
import sys
from pathlib import Path

SHEET = Path(__file__).resolve().parents[1] / "review_sheet"


def main() -> int:
    rows = list(csv.reader((SHEET / "human_labels.csv").open(encoding="utf-8")))[1:]
    labels = {r[0]: r[3].strip().upper() for r in rows}
    missing = [i for i, l in labels.items() if l not in ("S", "G", "U")]
    if missing:
        print(f"[STOP] {len(missing)} of {len(labels)} items have no label S, G or U (first: {missing[0]}). The key stays closed.")
        return 2
    key = json.loads((SHEET / "key_do_not_open" / "key.json").read_text(encoding="utf-8"))
    by_method = {"OLD": collections.Counter(), "NEW": collections.Counter()}
    equal = collections.Counter()
    table = collections.Counter()
    for item, label in labels.items():
        k = key[item]
        by_method[k["method"]][label] += 1
        equal[k["method"]] += label == k["ai_label"]
        table[(k["ai_label"], label)] += 1
    out = {"n_items": len(labels), "human_labels_by_method": {m: dict(c) for m, c in by_method.items()},
           "equal_to_ai_label": {m: [equal[m], sum(by_method[m].values())] for m in by_method},
           "ai_label_against_human_label": {f"{a}->{h}": n for (a, h), n in sorted(table.items())}}
    for m, c in by_method.items():
        n = sum(c.values())
        print(f"{m}: human labels S {c['S']}, G {c['G']}, U {c['U']} of {n}; equal to the AI label: {equal[m]} of {n}")
    (SHEET / "human_review_result.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print("written: review_sheet/human_review_result.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
