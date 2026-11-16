"""Write two shorter prompt versions for round 6 (screening against the best version of round 5).

Question of the round ("less is perhaps more"): with the sentence about the documented fact, is the step
"passage notes" still necessary, and are the rules of the short frame still necessary?
  v4_core_fact[_hits]  the frame alone (v2_core) + the sentence about the documented fact
  v4_min_fact[_hits]   the shortest prompt (the templates of v1_minimal) + the same sentence
Usage: python make_versions_r6.py hits|nohits     (the same passage block as the best version)
Run from coded_project/secreqgen with PYTHONPATH=src:scripts.
It writes only inside scripts/tuning_lib/prompt_versions/v4_*. It deletes nothing.
"""
import json
import sys
from pathlib import Path

from tuning_lib import prompts as P

mode = sys.argv[1]
if mode not in ("hits", "nohits"):
    raise SystemExit("usage: make_versions_r6.py hits|nohits")
HITS = mode == "hits"
VDIR = Path("scripts/tuning_lib/prompt_versions")


def read(version: str, name: str) -> str:
    return (VDIR / version / name).read_text(encoding="utf-8")


def swap(text: str, old: str, new: str) -> str:
    if text.count(old) != 1:
        raise SystemExit(f"expected one match, found {text.count(old)}: {old[:60]!r}")
    return text.replace(old, new)


FACT_PARA = (
    'When a requirement uses a passage, write in its rationale what that passage says about the product, as a fact, '
    'with the number of the passage, for example: "The documentation states that ... (passage 3)." '
    "Use the names and the values of the passage. Do not write this for something that comes from the user story or from your memory.\n"
)
HEAD_OLD = "The passages below come from the documentation of the product.\n"
HEAD_HITS = (
    "The passages below come from the documentation of the product. "
    "A passage that is marked as a code search hit shows lines of its source code.\n"
)
SYS_RULES_OLD = (
    "Two rules for the documentation:\n"
    "- A name that a passage shows with no description (a heading, a list entry, a line of source code) proves only that the name exists. "
    "Do not say what it does or what its default is.\n"
)
SYS_RULES_HITS = (
    "Rules for the passages:\n"
    "- A name that a passage shows with no description (a heading or a list entry) proves only that the name exists. "
    "Do not say what it does or what its default is.\n"
    "- A passage with source code shows what the shown lines do now. You can state that, with the name of the file, and nothing more.\n"
)
CHANGES = ["story_name_hits", "render_markup"] if HITS else ["drop_code_hits", "render_markup"]
suffix = "_hits" if HITS else ""

# --- the frame alone + the sentence
core_sys = read("v2_core", "system_prompt.txt")
core_user = read("v2_core", "rag_user_prompt.txt")
core_user = swap(core_user, "Use the project documentation above where it fits the story.\n\n",
                 "Use the project documentation above where it fits the story.\n\n" + FACT_PARA + "\n")
if HITS:
    core_sys = swap(core_sys, SYS_RULES_OLD, SYS_RULES_HITS)
    core_user = swap(core_user, HEAD_OLD, HEAD_HITS)

# --- the shortest prompt + the sentence
min_sys = read("v1_minimal", "system_prompt.txt")
min_user = read("v1_minimal", "rag_user_prompt.txt")
min_user = swap(min_user, "Use the project documentation above where it is relevant.\n\n",
                "Use the project documentation above where it is relevant.\n\n" + FACT_PARA + "\n")

VERSIONS = [
    (f"v4_core_fact{suffix}", "v2_core",
     "The short frame alone (no passage notes) plus the sentence about the documented fact in the rationale; the passage block of the best version of round 5.",
     core_sys, core_user),
    (f"v4_min_fact{suffix}", "t_minimal_nohits",
     "The shortest prompt (the templates of v1_minimal) plus the sentence about the documented fact in the rationale; the passage block of the best version of round 5.",
     min_sys, min_user),
]
for name, parent, description, system, user in VERSIONS:
    d = VDIR / name
    if not d.exists():
        P.new_version(name, parent, description)
    (d / "system_prompt.txt").write_text(system, encoding="utf-8")
    (d / "rag_user_prompt.txt").write_text(user, encoding="utf-8")
    vj = json.loads((d / "version.json").read_text(encoding="utf-8"))
    vj["description"] = description
    vj["passage_changes"] = CHANGES
    (d / "version.json").write_text(json.dumps(vj, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
for name, _, _, system, user in VERSIONS:
    r = P.check_generality(name)
    info = P.load_version(name)
    print(f"{name}: generality ok {r.ok}; new hits {[str(h)[:80] for h in r.new_hits][:3]}; characters {len(system) + len(user)}; passage changes {list(info.passage_changes)}")
