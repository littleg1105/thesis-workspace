"""Make two short prompt versions ("less is more") for round 1. New folders only; nothing is deleted."""
import json
from pathlib import Path

from tuning_lib import prompts as P

VDIR = Path("scripts/tuning_lib/prompt_versions")

SYSTEM_SHORT = (
    "You are a security requirements engineer. You write specific and testable security requirements "
    "for a user story of a software product. You use the product documentation that the prompt gives you.\n"
    "\n"
    "Always respond with valid JSON matching the specified schema.\n"
)

HEAD = (
    "## System Context\n"
    "$system_context\n"
    "\n"
    "## Project Documentation\n"
    "These passages come from the documentation and the source code of the product.\n"
    "\n"
    "$retrieved_context\n"
    "\n"
    "---\n"
    "\n"
    "## User Story\n"
    "**ID:** $story_id\n"
    "**Title:** $story_title\n"
    "\n"
    "**Story:** $story_text\n"
    "\n"
    "**Acceptance Criteria:**\n"
    "$acceptance_criteria\n"
    "\n"
    "## Task\n"
)

TAIL = (
    "\n"
    "## Output Format\n"
    'Respond with a JSON object containing a "requirements" array. Each requirement must have:\n'
    "$json_schema\n"
    "\n"
    "IMPORTANT: Respond ONLY with valid JSON. Do not include any text before or after the JSON.\n"
)

TASK_BARE = (
    "Write the security requirements that this user story needs. "
    "Use the project documentation above where it is relevant.\n"
)

TASK_RULES = (
    "Write the security requirements that this user story needs.\n"
    "\n"
    "Rules:\n"
    "1. Write one requirement for each security point of the story. Write as many as the story needs, and not more.\n"
    "2. Use the documentation where it is relevant. Name a setting, a command, an endpoint, a class or a file only if the documentation, the story or the system context gives that name.\n"
    "3. Say how the product works now only if the documentation says it. If it does not, say what MUST be true, and do not describe the present state.\n"
    "4. Each requirement must be testable.\n"
)


def make(name, description, user):
    d = VDIR / name
    if d.exists():
        raise SystemExit(f"{name} exists already")
    P.new_version(name, "v0_old", description)
    (d / "rag_user_prompt.txt").write_text(user, encoding="utf-8")
    (d / "system_prompt.txt").write_text(SYSTEM_SHORT, encoding="utf-8")
    vj = json.loads((d / "version.json").read_text(encoding="utf-8"))
    vj["description"] = description
    (d / "version.json").write_text(json.dumps(vj, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


make(
    "v1_minimal",
    "A short prompt: no examples, no rules, only the context, the documentation, the story and one task sentence.",
    HEAD + TASK_BARE + TAIL,
)
make(
    "v1_minimal_rules",
    "A short prompt with four rules: as many requirements as the story needs, names only from the given text, present-state statements only from the documentation, testable.",
    HEAD + TASK_RULES + TAIL,
)
for name in ("v1_minimal", "v1_minimal_rules"):
    r = P.check_generality(name)
    n = sum(len((VDIR / name / f).read_text(encoding="utf-8")) for f in ("system_prompt.txt", "rag_user_prompt.txt"))
    print(name, "| generality ok:", r.ok, "| new hits:", len(r.new_hits), "| characters of the two templates:", n)
n0 = sum(len((VDIR / "v0_old" / f).read_text(encoding="utf-8")) for f in ("system_prompt.txt", "rag_user_prompt.txt"))
print("v0_old | characters of the two templates:", n0)
