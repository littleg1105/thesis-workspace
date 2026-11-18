"""Replication: the generations of both methods on the hosted models. A thin entry point for scripts/xproject_run.py
of the lab (same client, same model pins, same request, same retries, same parser, same record fields).

For each new story, each model (qwen3.8:27b, gemma4:26b) and each method it asks for 3 answers:
  v0_old        method OLD: the prompt of May with the block of the old search (documentation by meaning + code hits)
  s1_word_3000  method NEW: the prompt of the prompt loop with the passages of the word search (whole pages)
Records (prompt sent, raw answer, parsed requirements, attempts, errors, cost) go to runs/rp_<product>/.

Run from coded_project/secreqgen:
  PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts <python> \
      ../real_test_cases/replication_2026-11-18/scripts/repl_run.py --product grafana [--dry-run] [--resume]
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import repl_common as C  # noqa: E402

import xproject_run  # noqa: E402
from tuning_lib.guard import guarded_mkdir, guarded_write_text  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--product", required=True, choices=sorted(C.PRODUCTS))
    parser.add_argument("--max-cost-usd", default="0.60")
    args, rest = parser.parse_known_args(argv)
    if not C.PROTOCOL.is_file():
        print("[FAIL] PROTOCOL.md does not exist; the protocol is saved before any search or generation")
        return 2
    C.apply_patches()
    builder = C.ReplBuilder((args.product,))
    run_name = f"rp_{args.product}"
    if "--dry-run" not in rest:
        note = {"run": run_name, "protocol_sha256": hashlib.sha256(C.PROTOCOL.read_bytes()).hexdigest(),
                "started_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "argv": rest}
        guarded_mkdir(C.RUNS / "_starts", guard=C.GUARD)
        guarded_write_text(C.RUNS / "_starts" / f"{run_name}_{note['started_utc'].replace(':', '')}.json",
                           json.dumps(note, indent=1) + "\n", guard=C.GUARD)
    argv_run = ["--project", args.product, "--run-name", run_name, "--versions", ",".join(C.VERSIONS),
                "--repeats", str(C.REPEATS), "--max-cost-usd", args.max_cost_usd, *rest]
    return xproject_run.main(argv_run, builder=builder, xroot=C.OLD_SEARCH, runs_root=C.RUNS, guard=C.GUARD)


if __name__ == "__main__":
    sys.exit(main())
