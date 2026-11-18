"""Replication, step 5: the blinded sheet for a human reviewer.

For each product it draws 10 requirements from the judged sample: one for each story and method (5 OLD, 5 NEW), at
random with the seed 20261118. It writes below review_sheet/:
  review_sheet.md              the items of each product, in a mixed order, with the story and the paths to the sources
  human_labels.csv             one row for each item; the columns label, kind, where and note are EMPTY
  sources/<story id>.md        the passages that the two methods received for the story, joined in one list
                               (documentation passages and code-search hits of both methods, each one time)
  README.md                    what to do
  key_do_not_open/key.json     item -> method, model, answer, label of the AI judges (not for the reviewer)
The sheet hides the method, the model and the AI label. A passage number in an item ("passage 3") is removed in this
sheet only, because it would show the method.

Run from coded_project/secreqgen with PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts:
  <python> ../real_test_cases/replication_2026-11-18/scripts/repl_review_sheet.py --products a,b,c
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import random
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import repl_common as C  # noqa: E402

from tuning_lib.guard import guarded_mkdir, guarded_write_text  # noqa: E402
from tuning_lib.passages import SEPARATOR, split_context  # noqa: E402
from tuning_lib.paths import model_slug  # noqa: E402
from tuning_lib.records import read_jsonl  # noqa: E402

SEED = 20261118
SHEET = C.EXP / "review_sheet"
# "(passage 3)", "(passages 2 and 5)", "passage 4" -> removed; the sentence stays.
_NUMS = r"\d+(?:\s*(?:,\s*and|,|and|&)\s*\d+)*"
_PAREN_RE = re.compile(r"\s*\(\s*(?:see\s+)?passages?\s+" + _NUMS + r"\s*\)", re.I)   # "(passage 3)" -> removed
_BARE_RE = re.compile(r"\bpassages?\s+" + _NUMS, re.I)                                # "passage 4" -> "the documentation"
_HEADER_RE = re.compile(r"^### \[\d+\] ")


def mask(text: str) -> str:
    def bare(m: re.Match[str]) -> str:
        return "The documentation" if m.group(0)[0].isupper() else "the documentation"
    return re.sub(r"[ \t]{2,}", " ", _BARE_RE.sub(bare, _PAREN_RE.sub("", text)))


def story_sources(product: str, story_id: str) -> str:
    """The passages that the models received for one story, of both methods and both models, each one time."""
    seen: dict[str, str] = {}
    for model in C.MODELS:
        for rec in read_jsonl(C.RUNS / f"rp_{product}" / product / model_slug(model) / "records.jsonl"):
            if rec["story_id"] != story_id or rec.get("error") is not None:
                continue
            user = rec["prompt_user_sent"]
            # the passage block is the part of the prompt that is not in the prompt without passages
            non_doc = rec["prompt_user_non_doc"]
            k = 0
            while k < len(non_doc) and k < len(user) and non_doc[k] == user[k]:
                k += 1
            tail = len(non_doc) - k
            block = user[k:len(user) - tail] if tail else user[k:]
            try:
                passages = split_context(block)
            except Exception:
                continue
            for p in passages:
                body = _HEADER_RE.sub("", p.text, count=1)
                head = body.split("\n", 1)[0]
                head = re.sub(r"\s*\(Relevance: [0-9.]+\)\s*$", "", head)
                rest = body.split("\n", 1)[1] if "\n" in body else ""
                key = head + "\n" + rest.strip()
                seen.setdefault(key, head)
    parts = [f"# Passages for story {story_id}\n\nThese are the passages that the tool read for this story, from both versions of the tool, "
             "in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.\n"]
    for n, key in enumerate(sorted(seen), start=1):
        head, _, rest = key.partition("\n")
        parts.append(f"## Source {n}: {head}\n\n{rest}\n")
    return "\n".join(parts)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--products", required=True)
    args = parser.parse_args(argv)
    C.apply_patches()
    products = args.products.split(",")
    key_out: dict[str, dict] = {}
    rows_csv: list[list[str]] = []
    md = ["# Blinded review sheet (replication of 18 November 2026)\n", "Read `README.md` first.\n"]
    guarded_mkdir(SHEET / "sources", guard=C.GUARD)
    guarded_mkdir(SHEET / "key_do_not_open", guard=C.GUARD)
    for product in products:
        p = C.PRODUCTS[product]
        stories = C.load_stories(product)
        key = json.loads((C.RUNS / f"rp_{product}" / "judging" / "main" / "private" / "key.json").read_text(encoding="utf-8"))
        final = json.loads((C.JUDGING / f"final_labels_{product}.json").read_text(encoding="utf-8"))
        batches = {sid: {i["qid"]: i["text"] for i in json.loads((C.RUNS / f"rp_{product}" / "judging" / "main" / "batches" / f"{sid}.json").read_text(encoding="utf-8"))["items"]}
                   for sid in stories}
        picked = []
        for sid in sorted(stories):
            for version in C.VERSIONS:
                pool = sorted(q for q, k in key.items() if k["story_id"] == sid and k["version"] == version)
                if not pool:
                    continue
                picked.append(random.Random(f"{SEED}|sheet|{sid}|{version}").choice(pool))
        random.Random(f"{SEED}|sheet|{product}|order").shuffle(picked)
        md.append(f"\n---\n\n# Product: {product}\n\n- System description: `inputs/{product}/system_context.yaml`\n"
                  f"- Documentation folder: `{p.docs_dir.relative_to(C.RTC)}` (below `coded_project/real_test_cases/`)\n"
                  f"- Source tree: `repos/{p.repo_folder}` (below `coded_project/real_test_cases/`)\n")
        for n, qid in enumerate(picked, start=1):
            k = key[qid]
            sid = k["story_id"]
            item_id = f"{p.prefix}-H{n:02d}"
            story = stories[sid]
            criteria = "\n".join(f"- {ac}" for ac in story.acceptance_criteria)
            md.append(f"\n## Item {item_id}\n\n**Story {sid}: {story.title}.** {story.story}\n\nAcceptance criteria of the story:\n\n{criteria}\n\n"
                      f"Passages for this story: `sources/{sid}.md`\n\n**The requirement:**\n\n{mask(batches[sid][qid])}\n")
            rows_csv.append([item_id, product, sid, "", "", "", ""])
            f = final.get(qid, {})
            key_out[item_id] = {"qid": qid, "product": product, "story_id": sid, "method": C.METHOD[k["version"]], "version": k["version"],
                                "model": k["model"], "answer": k["repeat"], "requirement_index": k["requirement_index"],
                                "ai_label": f.get("label"), "ai_kind": f.get("kind"), "ai_where": f.get("where")}
        for sid in sorted(stories):
            guarded_write_text(SHEET / "sources" / f"{sid}.md", story_sources(product, sid), guard=C.GUARD)
        print(f"{product}: {len(picked)} items")
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["item", "product", "story", "label (S, G or U)", "kind (for U)", "where (file and line, for S and U)", "note"])
    w.writerows(rows_csv)
    guarded_write_text(SHEET / "review_sheet.md", "\n".join(md) + "\n", guard=C.GUARD)
    guarded_write_text(SHEET / "human_labels.csv", buf.getvalue(), guard=C.GUARD)
    guarded_write_text(SHEET / "key_do_not_open" / "key.json", json.dumps(key_out, indent=1) + "\n", guard=C.GUARD)
    print(f"items in the sheet: {len(rows_csv)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
