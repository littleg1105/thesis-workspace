"""Replication, method NEW: the passages of the word search for each new story (option word_3000 of the lab).

Same selection code as scripts/xproject_search_freeze.py of the lab (scripts/tuning_lib/search.py): word search
(BM25) over the sections of the documentation, no reranker, whole pages up to 3,000 tokens. It writes
word_search/word_3000/retrieval_frozen_<product>.json below this experiment folder and never replaces a file
with different content. It calls no text-generation model.

Run from coded_project/secreqgen:
  TOKENIZERS_PARALLELISM=false PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts \
      <python> ../real_test_cases/replication_2026-11-18/scripts/repl_word_search.py --product grafana
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

os.environ.setdefault("HF_HUB_OFFLINE", "1")
os.environ.setdefault("TRANSFORMERS_OFFLINE", "1")
os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")

sys.path.insert(0, str(Path(__file__).resolve().parent))
import repl_common as C  # noqa: E402

from tuning_lib import search as S  # noqa: E402
from tuning_lib.guard import assert_no_private_text, guarded_mkdir, guarded_write_text  # noqa: E402
from tuning_lib.passages import split_context  # noqa: E402
from tuning_lib.xproject import check_product_folders  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--product", required=True, choices=sorted(C.PRODUCTS))
    args = parser.parse_args(argv)
    if not C.PROTOCOL.is_file():
        print("[FAIL] PROTOCOL.md does not exist; the protocol is saved before any search or generation")
        return 2
    C.apply_patches()
    from sentence_transformers import CrossEncoder, SentenceTransformer

    item = check_product_folders(args.product)
    chunks = S.load_chunks(item.docs_dir)
    for chunk in chunks:
        assert_no_private_text(chunk.text, what=f"a section of {args.product}")
    # The index of the lab also holds the embeddings (the option word_3000 does not use them).
    index = S.SearchIndex(chunks, SentenceTransformer(S.EMBEDDER_NAME), CrossEncoder(S.RERANKER_NAME))
    option = S.OPTIONS[C.SEARCH_OPTION]
    entries: dict[str, dict] = {}
    for story in C.load_stories(args.product).values():
        query = S.clean_query(story.title, story.story, story.acceptance_criteria)
        shown = index.run(option, query)
        block = S.format_block(chunks, shown)
        passages = split_context(block)
        tokens = sum(chunks[i].tokens for i in shown)
        if tokens > option.budget:
            print(f"[FAIL] {story.story_id}: {tokens} tokens are above the budget")
            return 1
        entries[story.story_id] = {
            "project": args.product, "story_text_sha256": S.sha_text(story.prompt_text()), "query_sha256": S.sha_text(query),
            "n_passages": len(passages), "tokens": tokens, "files": list(dict.fromkeys(chunks[i].file for i in shown)),
            "doc_block_sha256": S.sha_text(block), "doc_block": block,
        }
    n = len(entries)
    text = S.frozen_text(option, entries)
    path = S.frozen_path(C.SEARCH_OPTION, project=args.product)
    line = (f"{args.product}: {len(chunks)} sections, {len({c.file for c in chunks})} files; {n} stories; "
            f"mean tokens {sum(e['tokens'] for e in entries.values()) / n:.0f}; "
            f"mean passages {sum(e['n_passages'] for e in entries.values()) / n:.1f}; "
            f"mean pages {sum(len(e['files']) for e in entries.values()) / n:.1f}")
    if path.is_file() and path.read_text(encoding="utf-8") == text:
        print(line + " | already stored with the same content")
        return 0
    if path.exists():
        print(f"[FAIL] {path.name} exists with different content; it is not replaced")
        return 1
    guarded_mkdir(path.parent, guard=C.GUARD)
    guarded_write_text(path, text, guard=C.GUARD)
    print(line + f" | written {path.relative_to(C.EXP)} (sha256 {S.sha_text(text)[:16]})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
