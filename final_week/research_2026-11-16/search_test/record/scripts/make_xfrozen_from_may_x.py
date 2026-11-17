"""Outside product (project name as argument): take the passage blocks that the May runs stored, and write them as frozen files of the lab. Usage: python make_xfrozen_from_may_x.py <project>

No new search is made. Source rule (fixed before the run):
- generator gemma4:26b  <- the May run of gemma4:26b, raw run 001;
- generator qwen3.8:27b <- the May run of qwen3.6:latest (the nearest Qwen model of May), raw run 001.
Each block is per_story_results[i].rag_result.retrieval_context of that file (the text that the May prompt held).
The script writes tuning/_xproject/mattermost/<model folder>/retrieval_frozen.json through the write guard of the lab,
and a manifest beside it. It never overwrites. Run from coded_project/secreqgen with PYTHONPATH=src:scripts.
"""
import hashlib
import json
from pathlib import Path

from tuning_lib import xproject as X
from tuning_lib.guard import DEFAULT_GUARD, guarded_mkdir, guarded_write_text
from tuning_lib.passages import code_passages, doc_passages, split_context
from tuning_lib.paths import RTC

import sys

PROJECT = sys.argv[1]
SKIP = set(sys.argv[2].split(",")) if len(sys.argv) > 2 else set()  # stories for which the old search gave no documentation


def _only_run(folder: Path) -> Path:
    runs = sorted(p for p in folder.glob("run_comparison_*") if p.is_dir())
    if len(runs) != 1:
        raise SystemExit(f"{folder.name}: {len(runs)} run folders; exactly one is needed")
    return runs[0] / "raw_runs" / "run_001.json"


SOURCES = {
    "gemma4:26b": _only_run(RTC / PROJECT / "results_compare_runs_winning_gemma4_26b_n10"),
    "qwen3.8:27b": _only_run(RTC / PROJECT / "results_compare_runs_winning_qwen3_6_latest_n10"),
}


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


stories = X.load_xstories(PROJECT)
for model, src in SOURCES.items():
    out = X.frozen_path(PROJECT, model)
    if out.exists():
        raise SystemExit(f"refused: {out} exists already")
    data = json.loads(src.read_text(encoding="utf-8"))
    by_story = {s["story_id"]: s for s in data["per_story_results"]}
    frozen = {}
    print(f"== {model} <- {src.relative_to(RTC)}")
    for sid in sorted(stories):
        if sid not in by_story:
            raise SystemExit(f"story {sid} is not in {src.name}")
        ctx = by_story[sid]["rag_result"]["retrieval_context"]
        passages = split_context(ctx)  # raises on an odd shape
        n_doc, n_code = len(doc_passages(passages)), len(code_passages(passages))
        if sid in SKIP:
            if n_doc != 0:
                raise SystemExit(f"story {sid} is on the skip list but holds {n_doc} documentation passages")
            print(f"   {sid}: SKIPPED, the old search gave no documentation passage ({n_code} code hits)")
            continue
        if n_doc == 0:
            raise SystemExit(f"story {sid}: no documentation passage")
        frozen[sid] = {
            "query_text": "", "n_chunks": len(passages), "n_code_chunks_guess": n_code,
            "context_chars": len(ctx), "context_sha256": sha(ctx), "context": ctx,
            "source": "May 2026 run, stored retrieval_context",
        }
        print(f"   {sid}: {n_doc} documentation passages, {n_code} code hits, {len(ctx)} characters")
    guarded_mkdir(out.parent, guard=DEFAULT_GUARD)
    guarded_write_text(out, json.dumps(frozen, ensure_ascii=False, indent=1), guard=DEFAULT_GUARD)
    manifest = {
        "project": PROJECT, "model": model, "made_by": "make_xfrozen_from_may.py (no new search)",
        "source_file": str(src.relative_to(RTC)), "source_sha256": hashlib.sha256(src.read_bytes()).hexdigest(),
        "rule": "raw run 001 of the May run of the same model family; the block is rag_result.retrieval_context",
        "stories": sorted(frozen),
        "skipped_no_documentation_passage": sorted(SKIP),
    }
    guarded_write_text(out.parent / "manifest.json", json.dumps(manifest, ensure_ascii=False, indent=1), guard=DEFAULT_GUARD)
    print("   written:", out.relative_to(RTC))
for model in SOURCES:
    for sid in sorted(stories):
        if sid not in SKIP:
            X.read_xfrozen(PROJECT, model, sid)
print("each block reads back with its hash and holds a documentation passage")
