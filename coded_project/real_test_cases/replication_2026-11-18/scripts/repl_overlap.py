"""Replication, step 2: overlap of the new stories with the stories of earlier experiments.

For each new story it gives the nearest earlier story of the same product: cosine similarity of the embeddings
(all-mpnet-base-v2, the embedder of the tool) of title + story sentence + acceptance criteria.
  open sets    <product>/user_stories.json, study2/<product>/stories.json, bitwarden-test-data/user_stories.json
  sealed set   final_test/sealed/<product>/stories.json (final test). For this set the script prints and stores the
               story id and the score only. No text of a sealed story is printed or stored.
It reads the accepted stories from stories/screening/<product>.json and writes stories/overlap_check.json.

Run from coded_project/secreqgen:
  TOKENIZERS_PARALLELISM=false PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts <python> \
      ../real_test_cases/replication_2026-11-18/scripts/repl_overlap.py
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

os.environ.setdefault("HF_HUB_OFFLINE", "1")
os.environ.setdefault("TRANSFORMERS_OFFLINE", "1")
os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")

sys.path.insert(0, str(Path(__file__).resolve().parent))
import repl_common as C  # noqa: E402

LIMIT = 0.75  # addendum 1 of the protocol


def text_of(item: dict) -> str:
    return "\n".join([item.get("title") or "", item.get("story") or "", "; ".join(item.get("acceptance_criteria") or [])])


def earlier(product: str) -> list[tuple[str, str, str, bool]]:
    """(set name, story id, text, sealed) of each earlier story of the product."""
    out = []
    sources = [(C.RTC / product / "user_stories.json", "user_stories", False), (C.RTC / "study2" / product / "stories.json", "stories", False),
               (C.RTC / "final_test" / "sealed" / product / "stories.json", "stories", True)]
    if product == "bitwarden":
        sources.append((C.RTC / "bitwarden-test-data" / "user_stories.json", "user_stories", False))
    for path, key, sealed in sources:
        if not path.is_file():
            continue
        for item in json.loads(path.read_text(encoding="utf-8"))[key]:
            out.append((str(path.relative_to(C.RTC)), item["id"], text_of(item), sealed))
    return out


def main() -> int:
    from sentence_transformers import SentenceTransformer

    model = SentenceTransformer("sentence-transformers/all-mpnet-base-v2")
    report: dict[str, list] = {}
    flagged = 0
    for product in C.PRODUCTS:
        path = C.EXP / "stories" / "screening" / f"{product}.json"
        if not path.is_file():
            print(f"{product}: no screening file yet")
            continue
        new = json.loads(path.read_text(encoding="utf-8"))["stories"]
        old = earlier(product)
        a = model.encode([text_of(s) for s in new], normalize_embeddings=True, show_progress_bar=False)
        b = model.encode([t for _, _, t, _ in old], normalize_embeddings=True, show_progress_bar=False)
        sims = a @ b.T
        rows = []
        for i, story in enumerate(new):
            best_open = max(((float(sims[i, j]), old[j][1], old[j][0]) for j in range(len(old)) if not old[j][3]), default=(0.0, None, None))
            best_sealed = max(((float(sims[i, j]), old[j][1], old[j][0]) for j in range(len(old)) if old[j][3]), default=(0.0, None, None))
            # the same pair inside the new set (two new stories of one product)
            others = [(float(a[i] @ a[k]), new[k]["id"]) for k in range(len(new)) if k != i]
            best_new = max(others, default=(0.0, None))
            row = {"id": story["id"], "nearest_open": {"score": round(best_open[0], 3), "id": best_open[1], "set": best_open[2]},
                   "nearest_sealed": {"score": round(best_sealed[0], 3), "id": best_sealed[1]},
                   "nearest_new": {"score": round(best_new[0], 3), "id": best_new[1]},
                   "flag": best_open[0] >= LIMIT or best_sealed[0] >= LIMIT}
            flagged += row["flag"]
            rows.append(row)
            print(f"{story['id']}: open {best_open[0]:.2f} ({best_open[1]}), sealed {best_sealed[0]:.2f} ({best_sealed[1]}), "
                  f"new {best_new[0]:.2f} ({best_new[1]}){'  << FLAG' if row['flag'] else ''}")
        report[product] = rows
    out = C.EXP / "stories" / "overlap_check.json"
    out.write_text(json.dumps({"limit": LIMIT, "embedder": "all-mpnet-base-v2", "n_earlier_sets": "open and sealed, see the script",
                               "products": report}, indent=1) + "\n", encoding="utf-8")
    print(f"flagged: {flagged}; written {out.relative_to(C.EXP)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
