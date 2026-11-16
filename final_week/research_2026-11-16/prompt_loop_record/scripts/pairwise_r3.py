"""Round 3: the story differences between each pair of versions (for the rule that prefers a shorter version).

It calls the scoring function with a second and a third baseline, prints the comparison rows, and then scores
again with the default baseline, so that scores.md and scores.json hold the registered comparison against v0_old.
Run from coded_project/secreqgen with PYTHONPATH=src:scripts.
"""
import hashlib
import json
from pathlib import Path

from tuning_lib import judging as J
from tuning_lib.paths import TUNING_ROOT

SP = Path("/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/build_lab")
round_dir = TUNING_ROOT / "r3_confirm" / "judging" / "j1"
judg = SP / "judgments_r3_confirm_j1.json"
key = round_dir / "private" / "key.json"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()[:16]


before = (sha(round_dir / "scores.md"), sha(round_dir / "scores.json"))
out = {}
for base in ("v2_core", "t_minimal_nohits", "v2_passage_notes"):
    s = J.score(judg, key, baseline=base)
    if base == "v2_core":
        print("keys of the result:", sorted(s.keys()))
    rows = s.get("comparisons") or s.get("against_baseline") or []
    if not rows:
        for k, v in s.items():
            if isinstance(v, list) and v and isinstance(v[0], dict) and "baseline" in v[0]:
                rows = v
                print("comparison rows are under the key:", k)
                break
    out[base] = rows
    for r in rows:
        if r.get("metric") in ("net", "s_share", "u_share", "g_share"):
            mean = r.get("mean") if "mean" in r else r.get("mean_difference")
            se = r.get("se")
            ratio = (mean / se) if (mean is not None and se) else None
            print(f"{r['version']:>18} minus {base:<18} {r['metric']:<8} mean {mean:+.3f} SE {se:.3f} ratio {ratio:+.2f} | up {r.get('up')} equal {r.get('equal')} down {r.get('down')} | by model {r.get('sign_by_model') or r.get('model_sign') or ''}")
(SP / "pairwise_r3.json").write_text(json.dumps(out, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
s = J.score(judg, key)
after = (sha(round_dir / "scores.md"), sha(round_dir / "scores.json"))
print("scores files equal to the registered form again:", before == after, before, after)
