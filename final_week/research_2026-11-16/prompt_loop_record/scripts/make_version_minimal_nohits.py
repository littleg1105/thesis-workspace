"""Make the version t_minimal_nohits: the templates of v1_minimal, with the passage change drop_code_hits.
New folder only. Run from coded_project/secreqgen with PYTHONPATH=src:scripts."""
import json
from pathlib import Path

from tuning_lib import prompts as P

VDIR = Path("scripts/tuning_lib/prompt_versions")
name = "t_minimal_nohits"
desc = "The short prompt of v1_minimal with no code-search hits in the passage block (the raw template markup stays)."
d = VDIR / name
if d.exists():
    raise SystemExit(f"{name} exists already")
P.new_version(name, "v1_minimal", desc)
for f in ("system_prompt.txt", "rag_user_prompt.txt", "zero_shot_user_prompt.txt"):
    src = (VDIR / "v1_minimal" / f).read_text(encoding="utf-8")
    if (d / f).read_text(encoding="utf-8") != src:
        (d / f).write_text(src, encoding="utf-8")
vj = json.loads((d / "version.json").read_text(encoding="utf-8"))
vj["description"] = desc
vj["passage_changes"] = ["drop_code_hits"]
(d / "version.json").write_text(json.dumps(vj, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
r = P.check_generality(name)
print(name, "| generality ok:", r.ok, "| new hits:", len(r.new_hits), "|", json.dumps(vj))
