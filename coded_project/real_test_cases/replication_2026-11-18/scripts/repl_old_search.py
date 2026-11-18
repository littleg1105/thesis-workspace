"""Replication, method OLD: the old search for each new story (search by meaning, reranker, cut 0.4, code-search agent).

It runs the search code of the final test (scripts/final_test_retrieve.py -> xproject_retrieve._search_model): the
documentation goes into a NEW vector store below this experiment folder, SimpleRetriever with the reranker over 30
candidates, and the code-search agent on the local model of the other family through Ollama. Only the stories, the
products and the output folder differ. It never replaces a file. A story with no documentation above the cut keeps
the fallback text of the old tool and stays in the run.

Run from coded_project/secreqgen (Ollama must run; never together with another experiment script):
  PYTHONHASHSEED=0 TOKENIZERS_PARALLELISM=false PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts \
      <python> ../real_test_cases/replication_2026-11-18/scripts/repl_old_search.py --product grafana
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import repl_common as C  # noqa: E402

import run_tuning as rt  # noqa: E402
import xproject_retrieve as XR  # noqa: E402
from tuning_lib.guard import guarded_mkdir, guarded_write_text  # noqa: E402
from tuning_lib.xproject import check_persist_dir, check_product_folders, frozen_path  # noqa: E402


def _write_new(path: Path, text: str) -> None:
    if path.exists():
        raise SystemExit(f"[FAIL] {path} exists already; never replaced")
    guarded_mkdir(path.parent, guard=C.GUARD)
    guarded_write_text(path, text, guard=C.GUARD)


def run_product(product: str) -> int:
    import run_cross_family_winning_config as old
    from secreqgen.config import SecReqGenConfig
    from secreqgen.ingestion import DocumentEmbedder
    from secreqgen.retrieval import SecReqGenVectorStore, SimpleRetriever
    from secreqgen.retrieval.reranker import CrossEncoderReranker

    old.REPOS = C.P.REPOS_ROOT  # the old script holds an absolute path of the thesis folder; use this workspace
    cfg = SecReqGenConfig()
    if cfg.retrieval.similarity_threshold != XR.EXPECTED_THRESHOLD:
        print(f"[FAIL] similarity_threshold is {cfg.retrieval.similarity_threshold}, expected {XR.EXPECTED_THRESHOLD}")
        return 2
    item = check_product_folders(product)
    stories = C.load_stories(product)
    todo = [m for m in C.MODELS if not frozen_path(product, m, C.OLD_SEARCH).exists()]
    if not todo:
        print(f"{product}: the file of each model exists; nothing to do", flush=True)
        return 0
    persist = check_persist_dir(C.OLD_SEARCH / product / "vectordb", tuning_root=C.EXP)
    started = rt.utc_now()
    embedder = DocumentEmbedder(model_name=cfg.embedding.model_name, device=cfg.embedding.device)
    guarded_mkdir(persist, guard=C.GUARD)
    vectorstore = SecReqGenVectorStore(persist_directory=persist, collection_prefix=cfg.vectorstore.collection_prefix)
    n_chunks = old._ingest_project(item.docs_dir, embedder, vectorstore)
    print(f"{product}: {n_chunks} chunks ingested, {len(stories)} stories", flush=True)
    if n_chunks == 0:
        print("[FAIL] no chunk ingested")
        return 2
    doc_retriever = SimpleRetriever(
        vectorstore=vectorstore, embedder=embedder, top_k=cfg.retrieval.top_k,
        similarity_threshold=cfg.retrieval.similarity_threshold,
        reranker=CrossEncoderReranker(), rerank_candidates=XR.RERANK_CANDIDATES,
    )
    ollama = XR._ollama_version(cfg.llm.base_url)
    for model in todo:
        print(f"=== {product} x {model} (agent {XR.CROSS_FAMILY[model]}) ===", flush=True)
        entries = XR._search_model(product, model, stories, cfg, doc_retriever)
        per_story = {}
        for sid, e in entries.items():
            n_doc, n_code, fallback = XR.count_passages(e["context"])
            per_story[sid] = {"documentation_passages": n_doc, "code_hits": n_code, "fallback_text": fallback}
        manifest = {
            "product": product, "model": model, "agent_model": XR.CROSS_FAMILY[model],
            "config": {
                "top_k": cfg.retrieval.top_k, "similarity_threshold": cfg.retrieval.similarity_threshold,
                "rerank_candidates": XR.RERANK_CANDIDATES, "embedding_model": cfg.embedding.model_name,
                "reranker": "cross-encoder/ms-marco-MiniLM-L-6-v2",
                "agent": {"temperature": 0.1, "max_tokens": 400, "num_ctx": 16384, "grep_timeout_s": 20, "hits_per_pattern": 3},
            },
            "docs_dir": str(item.docs_dir.relative_to(C.RTC)), "repo_dir": str(item.repo_dir.relative_to(C.RTC)),
            "n_chunks_ingested": n_chunks, "stories": sorted(stories), "per_story": per_story,
            "PYTHONHASHSEED": os.environ.get("PYTHONHASHSEED"), "ollama_version": ollama,
            "python": platform.python_version(), "started_utc": started, "ended_utc": rt.utc_now(),
            "protocol_sha256": hashlib.sha256(C.PROTOCOL.read_bytes()).hexdigest(),
        }
        out = frozen_path(product, model, C.OLD_SEARCH)
        _write_new(out, json.dumps(entries, indent=1))
        _write_new(out.with_name("manifest.json"), json.dumps(manifest, indent=2) + "\n")
        print(f"  written: {out.relative_to(C.EXP)}", flush=True)
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--product", required=True, choices=sorted(C.PRODUCTS))
    args = parser.parse_args(argv)
    if not C.PROTOCOL.is_file():
        print("[FAIL] PROTOCOL.md does not exist; the protocol is saved before any search or generation")
        return 2
    XR.set_offline_env()
    if not XR.hashseed_ok():
        print("[FAIL] set PYTHONHASHSEED=0")
        return 2
    C.apply_patches()
    before = rt.check_all_hash_lists()  # the registered data of the earlier studies must not change
    bad = [n for n, r in before.items() if not r.ok]
    print("[PASS] hash lists (before)" if not bad else f"[FAIL] hash lists (before): {', '.join(bad)}", flush=True)
    if bad:
        return 3
    status = run_product(args.product)
    after = rt.check_all_hash_lists()
    bad = [n for n, r in after.items() if not r.ok]
    print("[PASS] hash lists (after)" if not bad else f"[FAIL] hash lists (after): {', '.join(bad)}", flush=True)
    return 3 if bad else status


if __name__ == "__main__":
    sys.exit(main())
