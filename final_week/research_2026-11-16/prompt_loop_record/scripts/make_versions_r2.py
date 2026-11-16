"""Make six complete prompt versions for round 2 of the prompt loop.

Each version is a different design, built on one idea from the research on prompt design
(final_week/research_2026-11-16/prompt_design_research.md). All six share a short frame:
the documentation stands before the task, the wording is plain, there is no fixed number of
requirements and no example from a near topic.

Run from coded_project/secreqgen with PYTHONPATH=src:scripts. It creates new folders only.
"""
import json
import sys
from pathlib import Path

from tuning_lib import prompts as P

VDIR = Path("scripts/tuning_lib/prompt_versions")
PASSAGE_CHANGES = sys.argv[1].split(",") if len(sys.argv) > 1 and sys.argv[1] else []

SYSTEM = (
    "You are a security requirements engineer. You write security requirements for one user story of a software product.\n"
    "\n"
    "The project documentation in the prompt is your only source of facts about this product. "
    "Do not use what you remember about the product: your memory can be wrong, or it can describe a different version. "
    "Where the documentation is silent, a general requirement is correct. "
    "A wrong statement about the product is worse than a general requirement, because developers lose time when they follow it.\n"
    "\n"
    "Always respond with valid JSON matching the specified schema.\n"
)

HEAD = (
    "## System Context\n"
    "$system_context\n"
    "\n"
    "## Project Documentation\n"
    "The passages below come from the documentation of the product. Some passages are single lines of source code.\n"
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
)

FORMAT_PLAIN = (
    "## Output Format\n"
    'Respond with a JSON object containing a "requirements" array. Each requirement must have:\n'
    "$json_schema\n"
    "\n"
    "Respond only with valid JSON. Do not include any text before or after the JSON.\n"
)

AS_MANY = "Write as many requirements as the story needs, and not more.\n"

# ---------------------------------------------------------------- 1. evidence first
TASK_EVIDENCE = (
    "## Task\n"
    "Write the security requirements that this user story needs. For each requirement, work in this order:\n"
    "\n"
    "1. First choose the evidence. Copy the sentences of the documentation that this requirement uses, word for word, with the number of their passage. If no passage fits, the evidence is an empty list.\n"
    "2. Then write the requirement from this evidence only. Name a setting, a command, an endpoint, a class or a file only if it is in your evidence, in the user story or in the system context. Say what such a thing does, or what its default is, only if your evidence says it.\n"
    "3. With an empty evidence list, write the requirement in general words. That is a correct answer.\n"
    "\n" + AS_MANY + "\n"
)
FORMAT_EVIDENCE = (
    "## Output Format\n"
    'Respond with a JSON object containing a "requirements" array. Write the keys of each requirement in this order: first "evidence", then the other keys.\n'
    '- evidence: array of objects, each with "passage" (the number of the passage) and "quote" (5 to 30 words copied exactly from that passage); an empty array if no passage fits\n'
    "$json_schema\n"
    "\n"
    "Respond only with valid JSON. Do not include any text before or after the JSON.\n"
)

# ---------------------------------------------------------------- 2. names first
TASK_NAMES = (
    "## Task\n"
    "Step 1. Before you write a requirement, list the names that you can use. Go through the documentation and take each setting, command, endpoint, class or file that matters for this user story. "
    "For each name give: the name as the text of the documentation writes it, the number of its passage, and what the passage says about it, copied word for word. "
    'If the passage only shows the name and does not describe it (a heading with no text, a list entry, a single line of source code), write "no description".\n'
    "\n"
    "Step 2. Write the security requirements that this user story needs.\n"
    "- Use only names from your list, from the user story or from the system context.\n"
    "- For a name with a description, you can state what the description says, and nothing more.\n"
    '- For a name with "no description", you can say that it must be set or checked. Do not say what it does or what its default is.\n'
    "- Where your list has no name for a point, write the requirement in general words. That is a correct answer.\n"
    "\n" + AS_MANY + "\n"
)
FORMAT_NAMES = (
    "## Output Format\n"
    'Respond with a JSON object with two keys, in this order: "names" and then "requirements".\n'
    '- names: array of objects, each with "name", "passage" (the number of the passage) and "says" (the exact words of the passage about this name, or "no description")\n'
    "- requirements: array of objects. Each requirement must have:\n"
    "$json_schema\n"
    "\n"
    "Respond only with valid JSON. Do not include any text before or after the JSON.\n"
)

# ---------------------------------------------------------------- 3. passage notes first
TASK_NOTES = (
    "## Task\n"
    "Step 1. Read each passage and write one short note about it: which feature or part of the product it is about, whether it fits this user story (yes or no), and its kind. "
    'The kind is "text" (the passage describes something), "name only" (a heading or a list entry with no description) or "code line" (a single line of source code).\n'
    "\n"
    "Step 2. Write the security requirements that this user story needs.\n"
    "- Use only the passages that fit the story.\n"
    '- A passage of the kind "text" can support a statement about the product. State only what it says.\n'
    '- A passage of the kind "name only" or "code line" shows that a name exists. Do not say what that thing does or what its default is.\n'
    "- Where no passage fits a point, write the requirement in general words. That is a correct answer.\n"
    "\n" + AS_MANY + "\n"
)
FORMAT_NOTES = (
    "## Output Format\n"
    'Respond with a JSON object with two keys, in this order: "passage_notes" and then "requirements".\n'
    '- passage_notes: array of objects, one for each passage, each with "passage" (its number), "about" (12 words at most), "fits_story" ("yes" or "no") and "kind" ("text", "name only" or "code line")\n'
    "- requirements: array of objects. Each requirement must have:\n"
    "$json_schema\n"
    "\n"
    "Respond only with valid JSON. Do not include any text before or after the JSON.\n"
)

# ---------------------------------------------------------------- 4. obligations and facts apart
TASK_OBLIGATIONS = (
    "## Task\n"
    "Write the security requirements that this user story needs.\n"
    "\n"
    "A requirement says what the system shall do. It does not describe how the product works today. Keep the two apart:\n"
    "\n"
    '1. Write each sentence of the description, of the acceptance criteria and of the implementation notes as an obligation. Use the form "The <part of the system> shall <response>" or "When <trigger>, the <part of the system> shall <response>".\n'
    "2. Do not write there how the product works now: no present default, and no statement about what a setting, a file or a class does or holds now. In the rationale, explain the threat, and do not describe the product.\n"
    "3. If a fact about the product is necessary, give it only in source_references, as the number of the passage and the exact words of that passage.\n"
    "4. Name a setting, a command, an endpoint, a class or a file only if the documentation, the user story or the system context gives that name. Where they give none, write the requirement in general words. That is a correct answer.\n"
    "\n" + AS_MANY + "\n"
)

# ---------------------------------------------------------------- 5. criterion by criterion
TASK_CRITERION = (
    "## Task\n"
    "Write one security requirement for each acceptance criterion of the user story, in the order of the criteria. Do not write other requirements.\n"
    "\n"
    "For each criterion:\n"
    "1. Find the passage of the documentation that is about this criterion.\n"
    "2. If a passage is about it, write the requirement with the names and the values of that passage, and state only what the passage says.\n"
    "3. If no passage is about it, write the requirement in general words, with no name of a setting, a command, an endpoint, a class or a file. That is a correct answer.\n"
    "\n"
    "In the rationale, say which criterion the requirement serves.\n"
    "\n"
)

# ---------------------------------------------------------------- 6. one contrast example from a far domain
EXAMPLE = (
    "## Example\n"
    "This example is invented. It is about a greenhouse controller, and it shows only how to handle the documentation. Do not copy its content.\n"
    "\n"
    "Documentation of the example:\n"
    "[1] Vent control. The setting vent.max_open_percent limits how far the roof vents open. The default is 40.\n"
    "[2] Heater settings: heater.safety_cutoff (a heading with no text)\n"
    "[3] A single line of source code: PUMP_LOCK_TIMEOUT = 30\n"
    "\n"
    "Three requirements of the example, in short form:\n"
    '- Supported by passage [1]: "The controller shall reject a remote command that opens a vent beyond the value of vent.max_open_percent. The documentation gives 40 as its default." The passage says both things, so the requirement can say them.\n'
    '- A name with no description, passage [2]: "The operator shall set heater.safety_cutoff, and the controller shall refuse to start when it is not set." The passage only names the setting. So the requirement does not say what the setting does and gives no default.\n'
    '- No passage: "The controller shall authenticate each remote command." No passage is about authentication, so the requirement is general and names no setting.\n'
    "- PUMP_LOCK_TIMEOUT is only in a line of source code. The line does not say what it does, so no requirement uses it.\n"
    "\n"
)
TASK_CONTRAST = (
    "## Task\n"
    "Write the security requirements that this user story needs. Handle the project documentation as the example shows:\n"
    "\n"
    "1. State about the product only what a passage says.\n"
    "2. A name with no description can be named as a thing to set or to check. Do not say what it does or what its default is.\n"
    "3. Where no passage fits a point, write the requirement in general words. That is a correct answer.\n"
    "4. Use the full output format below for each requirement, not the short form of the example.\n"
    "\n" + AS_MANY + "\n"
)

DESIGNS = [
    (
        "v2_evidence_first",
        "Complete short prompt, design 'evidence first': each requirement starts with exact quotes and their passage numbers, and is written from these quotes only.",
        HEAD + TASK_EVIDENCE + FORMAT_EVIDENCE,
    ),
    (
        "v2_names_first",
        "Complete short prompt, design 'names first': the answer starts with a list of the usable names with the exact words of their passage or 'no description'; requirements use only these names.",
        HEAD + TASK_NAMES + FORMAT_NAMES,
    ),
    (
        "v2_passage_notes",
        "Complete short prompt, design 'passage notes first': one note for each passage (what it is about, fits the story or not, text or name only or code line); requirements use only passages that fit.",
        HEAD + TASK_NOTES + FORMAT_NOTES,
    ),
    (
        "v2_obligations",
        "Complete short prompt, design 'obligations and facts apart': each sentence is an obligation in a shall form; facts about the product stand only in source_references as exact quotes.",
        HEAD + TASK_OBLIGATIONS + FORMAT_PLAIN,
    ),
    (
        "v2_by_criterion",
        "Complete short prompt, design 'criterion by criterion': one requirement for each acceptance criterion, from the passage that is about it, or in general words when no passage is.",
        HEAD + TASK_CRITERION + FORMAT_PLAIN,
    ),
    (
        "v2_contrast_example",
        "Complete short prompt, design 'one contrast example': a short invented example from a far domain shows a supported statement, a name with no description, a point with no passage, and a code line that is not used.",
        HEAD + EXAMPLE + TASK_CONTRAST + FORMAT_PLAIN,
    ),
]

for name, description, user in DESIGNS:
    d = VDIR / name
    if d.exists():
        raise SystemExit(f"{name} exists already")
    P.new_version(name, "v0_old", description)
    (d / "rag_user_prompt.txt").write_text(user, encoding="utf-8")
    (d / "system_prompt.txt").write_text(SYSTEM, encoding="utf-8")
    vj = json.loads((d / "version.json").read_text(encoding="utf-8"))
    vj["description"] = description
    vj["passage_changes"] = PASSAGE_CHANGES
    (d / "version.json").write_text(json.dumps(vj, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

for name, _, user in DESIGNS:
    r = P.check_generality(name)
    print(f"{name}: generality ok {r.ok}; new hits {[str(h)[:80] for h in r.new_hits][:3]}; characters {len(user) + len(SYSTEM)}")
