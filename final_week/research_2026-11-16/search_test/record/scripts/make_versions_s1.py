"""Write the three prompt versions of the search test (run s1_search).

Each version is the best prompt version (v3_pn_render_fact_hits) with one more passage change in
front: the documentation passages come from a new search option. The prompt text does not change.
Run from coded_project/secreqgen with PYTHONPATH=src:scripts. It writes only new version folders.
"""
import json
from pathlib import Path

from tuning_lib import prompts as P

VDIR = Path("scripts/tuning_lib/prompt_versions")
BASE = "v3_pn_render_fact_hits"
VERSIONS = [
    ("s1_word_3000", "word_3000",
     "The best prompt with a new search: word search only, no reranker, page fill to 3,000 tokens."),
    ("s1_both_3000", "both_3000",
     "The best prompt with a new search: search by meaning and word search merged, reranker, page fill to 3,000 tokens."),
    ("s1_both_4500", "both_4500",
     "The best prompt with a new search: search by meaning and word search merged, reranker, page fill to 4,500 tokens."),
]
base = P.load_version(BASE)
for name, option, description in VERSIONS:
    d = VDIR / name
    if not d.exists():
        P.new_version(name, BASE, description)
    vj = json.loads((d / "version.json").read_text(encoding="utf-8"))
    vj["description"] = description
    vj["passage_changes"] = [f"search_{option}"] + list(base.passage_changes) + ["drop_empty"]
    (d / "version.json").write_text(json.dumps(vj, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
for name, _, _ in VERSIONS:
    info = P.load_version(name)
    same = all((VDIR / name / f).read_bytes() == (VDIR / BASE / f).read_bytes() for f in P.TEMPLATE_FILES)
    print(f"{name}: generality ok {P.check_generality(name).ok}; templates equal to {BASE}: {same}; passage changes {list(info.passage_changes)}")
