"""Write the four new prompt versions of round 4 (screening against v2_passage_notes).

A 2 by 2 design on the base "v2_passage_notes with rendered template markup":
  v3_pn_render            base
  v3_pn_render_fact       base + one sentence: state the documented fact in the rationale
  v3_pn_render_hits       base + code-search hits kept only for a name of the story, with neighbour lines
  v3_pn_render_fact_hits  base + both
Each change comes from the report of the Opus agent of rule (3) (file opus_r2/opus_proposals.md).
Run from coded_project/secreqgen with PYTHONPATH=src:scripts.
It writes only inside scripts/tuning_lib/prompt_versions/v3_*. It deletes nothing.
"""
import json
from pathlib import Path

from tuning_lib import prompts as P

VDIR = Path("scripts/tuning_lib/prompt_versions")
BASE = "v2_passage_notes"
SYS = (VDIR / BASE / "system_prompt.txt").read_text(encoding="utf-8")
USER = (VDIR / BASE / "rag_user_prompt.txt").read_text(encoding="utf-8")


def swap(text: str, old: str, new: str) -> str:
    """Replace one exact part. Stop if it is not there exactly one time."""
    if text.count(old) != 1:
        raise SystemExit(f"expected one match, found {text.count(old)}: {old[:60]!r}")
    return text.replace(old, new)


# --- change "fact": one more bullet in step 2 of the task (proposal 2 of the Opus report)
FACT_AFTER = "- State only what a passage says, and only about the names that it describes.\n"
FACT_LINE = (
    '- When a requirement uses a passage that you marked "yes" or "partly", write in its rationale what that passage says '
    'about the product, as a fact, with the number of the passage, for example: "The documentation states that ... (passage 3)." '
    "Use the names and the values of the passage. Do not write this for something that comes from the user story or from your memory.\n"
)

# --- change "hits": the passage block keeps a code hit for a name of the story (proposal 3 of the Opus report)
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

user_fact = swap(USER, FACT_AFTER, FACT_AFTER + FACT_LINE)
user_hits = swap(USER, HEAD_OLD, HEAD_HITS)
user_fact_hits = swap(user_fact, HEAD_OLD, HEAD_HITS)
sys_hits = swap(SYS, SYS_RULES_OLD, SYS_RULES_HITS)

VERSIONS = [
    ("v3_pn_render",
     "The version v2_passage_notes with one change of the passage block: template markup of the documentation is written as the plain text of the published page.",
     SYS, USER, ["drop_code_hits", "render_markup"]),
    ("v3_pn_render_fact",
     "v3_pn_render plus one sentence in the task: when a requirement uses a passage that fits, its rationale states what the passage says, as a fact, with the passage number.",
     SYS, user_fact, ["drop_code_hits", "render_markup"]),
    ("v3_pn_render_hits",
     "v3_pn_render, but a code-search hit stays when its search name is a literal name of the user story and its file is not a test file; it is shown with three lines before and after. One rule about source code in the system prompt.",
     sys_hits, user_hits, ["story_name_hits", "render_markup"]),
    ("v3_pn_render_fact_hits",
     "v3_pn_render with both changes: the sentence about the documented fact in the rationale, and the code-search hits for a name of the user story with their neighbour lines.",
     sys_hits, user_fact_hits, ["story_name_hits", "render_markup"]),
]

for name, description, system, user, changes in VERSIONS:
    d = VDIR / name
    if not d.exists():
        P.new_version(name, BASE, description)
    (d / "system_prompt.txt").write_text(system, encoding="utf-8")
    (d / "rag_user_prompt.txt").write_text(user, encoding="utf-8")
    vj = json.loads((d / "version.json").read_text(encoding="utf-8"))
    vj["description"] = description
    vj["passage_changes"] = changes
    (d / "version.json").write_text(json.dumps(vj, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

for name, _, system, user, changes in VERSIONS:
    r = P.check_generality(name)
    info = P.load_version(name)
    print(f"{name}: generality ok {r.ok}; new hits {[str(h)[:80] for h in r.new_hits][:3]}; characters {len(system) + len(user)}; passage changes {list(info.passage_changes)}")
print("base", BASE, "characters", len(SYS) + len(USER))
