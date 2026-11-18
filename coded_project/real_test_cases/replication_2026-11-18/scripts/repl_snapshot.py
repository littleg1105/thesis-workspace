"""Replication: the fixed facts of the protocol (source commits, documentation snapshots, code and prompt hashes,
model settings, software versions, hashes of the thesis Word and PDF files). Writes protocol_facts.json one time.

Run from coded_project/secreqgen:
  PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts <python> ../real_test_cases/replication_2026-11-18/scripts/repl_snapshot.py \
      [--thesis-dir "<folder with the Word and PDF files>"] [--check]
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.metadata as md
import json
import platform
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import repl_common as C  # noqa: E402

import run_tuning as rt  # noqa: E402

OUT = C.EXP / "protocol_facts.json"
THESIS_FILES = ("Georgopoulos_SecReqGen.docx", "Georgopoulos_SecReqGen.pdf")


def sha_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def tree_hash(folder: Path, pattern: str = "**/*.md") -> dict:
    """One hash for a documentation folder: SHA-256 over the lines '<sha256 of file>  <relative path>' in path order."""
    lines, size = [], 0
    for path in sorted(p for p in folder.glob(pattern) if p.is_file()):
        lines.append(f"{sha_file(path)}  {path.relative_to(folder).as_posix()}")
        size += path.stat().st_size
    return {"n_markdown_files": len(lines), "bytes": size, "tree_sha256": hashlib.sha256("\n".join(lines).encode()).hexdigest()}


def git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True).stdout.strip()


def facts(thesis_dir: Path | None) -> dict:
    C.apply_patches()
    repos = {}
    for p in C.PRODUCTS.values():
        repo = C.P.REPOS_ROOT / p.repo_folder
        repos[p.name] = {"folder": f"repos/{p.repo_folder}", "commit": git(repo, "rev-parse", "HEAD"),
                         "commit_date": git(repo, "log", "-1", "--format=%cI"), "remote": git(repo, "remote", "get-url", "origin"),
                         "files_changed_against_commit": len([l for l in git(repo, "status", "--porcelain").splitlines() if l.strip()])}
    docs = {p.name: {"folder": str(p.docs_dir.relative_to(C.RTC)), **tree_hash(p.docs_dir)} for p in C.PRODUCTS.values() if p.phase == 1}
    lab = C.SECREQGEN
    code_files = sorted([*(lab / "scripts" / "tuning_lib").glob("*.py"), lab / "scripts" / "run_tuning.py", lab / "scripts" / "xproject_run.py",
                         lab / "scripts" / "xproject_retrieve.py", lab / "scripts" / "run_cross_family_winning_config.py",
                         *(lab / "src" / "secreqgen" / "generation").glob("*.py"), *(lab / "src" / "secreqgen" / "retrieval").glob("*.py"),
                         *(lab / "src" / "secreqgen" / "ingestion").glob("*.py"), lab / "src" / "secreqgen" / "config.py"])
    code = {str(f.relative_to(lab)): sha_file(f) for f in code_files}
    prompts = {f"{v}/{f.name}": sha_file(f) for v in C.VERSIONS for f in sorted((lab / "scripts" / "tuning_lib" / "prompt_versions" / v).iterdir()) if f.is_file()}
    pins = {m: {"model_id": pin.model_id, "provider_tag": pin.provider_tag, "top_p": pin.top_p, "top_k": pin.top_k,
                "extra_sampling": dict(pin.extra_sampling), "reasoning_off": pin.reasoning_off} for m, pin in rt.HOSTED_MODELS.items() if m in C.MODELS}
    packages = {}
    for name in ("torch", "sentence-transformers", "transformers", "chromadb", "rank-bm25", "httpx", "pydantic", "tiktoken", "numpy", "scipy", "matplotlib"):
        try:
            packages[name] = md.version(name)
        except md.PackageNotFoundError:
            packages[name] = None
    try:
        import httpx
        ollama = httpx.get("http://localhost:11434/api/version", timeout=5).json().get("version")
        tags = {m["name"]: m["digest"][:12] for m in httpx.get("http://localhost:11434/api/tags", timeout=5).json().get("models", [])}
    except Exception:
        ollama, tags = "unreachable", {}
    thesis = {}
    if thesis_dir is not None:
        for name in THESIS_FILES:
            path = thesis_dir / name
            thesis[name] = {"sha256": sha_file(path), "bytes": path.stat().st_size} if path.is_file() else None
    return {
        "made_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "lab_code": {"repository": "secreqgen", "commit": "6742916", "file_sha256": code},
        "prompt_versions": prompts, "source_trees": repos, "documentation_snapshots_phase1": docs,
        "generators": {"sampling_common": dict(rt.SAMPLING_COMMON), "pins": pins, "repeats": C.REPEATS, "max_attempts": 3},
        "software": {"python": platform.python_version(), "platform": platform.platform(), "packages": packages,
                     "ollama_version": ollama, "local_models": {k: v for k, v in tags.items() if k in ("qwen3.8:27b", "gemma4:26b")}},
        "thesis_files": thesis,
    }


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--thesis-dir", type=Path, default=None)
    p.add_argument("--check", action="store_true", help="compare the present state with protocol_facts.json; write nothing")
    args = p.parse_args()
    now = facts(args.thesis_dir)
    if args.check:
        old = json.loads(OUT.read_text(encoding="utf-8"))
        bad = [k for k in ("lab_code", "prompt_versions", "source_trees", "documentation_snapshots_phase1", "generators", "thesis_files") if old.get(k) != now.get(k)]
        print("no difference from protocol_facts.json" if not bad else f"DIFFERENT: {', '.join(bad)}")
        return 1 if bad else 0
    if OUT.exists():
        print("protocol_facts.json exists; it is not replaced (use --check)")
        return 1
    OUT.write_text(json.dumps(now, indent=1) + "\n", encoding="utf-8")
    print(f"written: {OUT.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
