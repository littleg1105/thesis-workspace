"""Check the six prompt versions of round 1: generality, and the size of the change against v0_old."""
import difflib
from pathlib import Path

from tuning_lib import prompts as P

VDIR = Path("scripts/tuning_lib/prompt_versions")
NAMES = (
    "v1_no_pressure",
    "v1_grounding_rules",
    "v1_no_token_rules",
    "v1_no_examples",
    "v1_format_rules",
    "v1_quote_sources",
)
for name in NAMES:
    r = P.check_generality(name)
    added = removed = 0
    for f in ("system_prompt.txt", "rag_user_prompt.txt", "zero_shot_user_prompt.txt"):
        a = (VDIR / "v0_old" / f).read_text(encoding="utf-8").splitlines()
        b = (VDIR / name / f).read_text(encoding="utf-8").splitlines()
        for line in difflib.unified_diff(a, b, lineterm="", n=0):
            if line.startswith("+") and not line.startswith("+++"):
                added += 1
            elif line.startswith("-") and not line.startswith("---"):
                removed += 1
    print(f"{name}: generality ok {r.ok}; new hits {len(r.new_hits)}; lines added {added}, removed {removed}")
