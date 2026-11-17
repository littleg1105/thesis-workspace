"""The story differences between pairs of versions of one judged round.

Usage: python pairwise.py <run name> <round name> <registered baseline> <other baseline>[,<other baseline>...]
It calls the scoring function with each other baseline, prints the comparison rows, and then scores again with
the registered baseline, so that scores.md and scores.json hold the registered comparison.
Run from coded_project/secreqgen with PYTHONPATH=src:scripts.
"""
import hashlib
import json
import sys
from pathlib import Path

from tuning_lib import judging as J
from tuning_lib.paths import TUNING_ROOT

run_name, round_name, registered, others = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4].split(",")
SP = Path("/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/build_lab")
round_dir = TUNING_ROOT / run_name / "judging" / round_name
judg = SP / f"judgments_{run_name}_{round_name}.json"
key = round_dir / "private" / "key.json"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()[:16]


before = (sha(round_dir / "scores.md"), sha(round_dir / "scores.json"))
out = {}
for base in [registered] + others:
    s = J.score(judg, key, baseline=base)
    rows = s.get("comparisons") or []
    out[base] = rows
    for r in rows:
        mean = r.get("mean") if "mean" in r else r.get("mean_difference")
        se = r.get("se")
        ratio = (mean / se) if (mean is not None and se) else float("nan")
        print(f"{r['version']:>24} minus {base:<24} {r['metric']:<8} mean {100 * mean:+6.1f} SE {100 * se:5.1f} ratio {ratio:+.2f} | up {r.get('up')} equal {r.get('equal')} down {r.get('down')} | {r.get('sign_by_model') or r.get('model_signs') or ''}")
    print()
(SP / f"pairwise_{run_name}_{round_name}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
J.score(judg, key, baseline=registered)
after = (sha(round_dir / "scores.md"), sha(round_dir / "scores.json"))
print("scores files equal to the registered form again:", before == after)
