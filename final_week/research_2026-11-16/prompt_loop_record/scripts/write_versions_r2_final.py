"""Write the final texts of the round 2 prompt designs (after the Opus review of 16 November 2026).

Seven versions: one shared frame alone (v2_core) and six designs on top of it.
All seven use the passage change drop_code_hits (decision of the main session after round 0).
Run from coded_project/secreqgen with PYTHONPATH=src:scripts.
It writes only inside scripts/tuning_lib/prompt_versions/v2_*. It deletes nothing.
"""
import json
from pathlib import Path

from tuning_lib import prompts as P

VDIR = Path("scripts/tuning_lib/prompt_versions")
PASSAGE_CHANGES = ["drop_code_hits"]

SYSTEM = (
    "You are a security requirements engineer. You write security requirements for one user story of a software product.\n"
    "\n"
    "The documentation, the system context and the user story in the prompt are your only sources of facts about this product. "
    "Do not use what you remember about the product: your memory can be wrong, or it can describe a different version. "
    "Where the documentation is silent, a general requirement is correct. "
    "A wrong statement about the product is worse than a general requirement, because developers lose time when they follow it.\n"
    "\n"
    "Two rules for the documentation:\n"
    "- A name that a passage shows with no description (a heading, a list entry, a line of source code) proves only that the name exists. Do not say what it does or what its default is.\n"
    "- Template markup (for example text in braces or in tags) is not a command and not a setting for the operator. Do not copy it into a requirement.\n"
    "\n"
    "Always respond with valid JSON matching the specified schema.\n"
)

HEAD = (
    "## System Context\n"
    "$system_context\n"
    "\n"
    "## Project Documentation\n"
    "The passages below come from the documentation of the product.\n"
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

ALSO = "The rules above also hold for implementation_notes and source_references.\n"
ONLY_JSON = "Respond only with valid JSON. Do not include any text before or after the JSON.\n"
AS_MANY = "Write as many requirements as the story needs, and not more.\n"

FORMAT_PLAIN = (
    "## Output Format\n"
    'Respond with a JSON object containing a "requirements" array. Each requirement must have:\n'
    "$json_schema\n"
    "\n" + ALSO + "\n" + ONLY_JSON
)

# ---------------------------------------------------------------- 0. the shared frame alone
TASK_CORE = (
    "## Task\n"
    "Write the security requirements that this user story needs. Use the project documentation above where it fits the story.\n"
    "\n" + AS_MANY + "\n"
)

# ---------------------------------------------------------------- 1. evidence first
TASK_EVIDENCE = (
    "## Task\n"
    "Write the security requirements that this user story needs. For each requirement, work in this order:\n"
    "\n"
    "1. First choose the evidence. Copy at most two short parts of the passages that this requirement uses, word for word, with the number of their passage. "
    "A heading, a line of source code or a passage about a different feature is not evidence. If no passage fits, the evidence is an empty list.\n"
    "2. Then write the requirement from this evidence only. Name a setting, a command, an endpoint, a class or a file only if it is in your evidence, in the user story or in the system context. "
    "Say what such a thing does, or what its default is, only if your evidence says it.\n"
    "3. With an empty evidence list, write the requirement in general words. That is a correct answer.\n"
    "\n" + AS_MANY + "\n"
)
FORMAT_EVIDENCE = (
    "## Output Format\n"
    'Respond with a JSON object containing a "requirements" array. Write the keys of each requirement in this order: first "evidence", then the other keys.\n'
    '- evidence: array of objects, each with "passage" (the number of the passage) and "quote" (5 to 30 words copied exactly from that passage, without backslashes); an empty array if no passage fits\n'
    "$json_schema\n"
    "\n" + ALSO + "\n" + ONLY_JSON
)

# ---------------------------------------------------------------- 2. names first
TASK_NAMES = (
    "## Task\n"
    "Step 1. Before you write a requirement, list the names that you can use: at most 10. Go through the documentation and take each setting, command, endpoint, class or file that matters for this user story. "
    "For each name give: the name as the text of the documentation writes it, the number of its passage, and what the passage says about it, copied word for word (at most 25 words). "
    'If the passage only shows the name and does not describe it, write "no description".\n'
    "\n"
    "Step 2. Write the security requirements that this user story needs.\n"
    "- Use only names from your list, from the user story or from the system context.\n"
    "- For a name with a description, you can state what the description says, and nothing more.\n"
    '- For a name with "no description", you can say that it must be checked. Do not say what it does or what its default is.\n'
    "- Where your list has no name for a point, write the requirement in general words. That is a correct answer.\n"
    "\n" + AS_MANY + "\n"
)
FORMAT_NAMES = (
    "## Output Format\n"
    'Respond with a JSON object with two keys, in this order: "names" and then "requirements".\n'
    '- names: array of objects (at most 10), each with "name", "passage" (the number of the passage) and "says" (at most 25 words of the passage about this name, without backslashes, or "no description")\n'
    "- requirements: array of objects. Each requirement must have:\n"
    "$json_schema\n"
    "\n" + ALSO + "\n" + ONLY_JSON
)

# ---------------------------------------------------------------- 3. passage notes first (a relevance filter)
TASK_NOTES = (
    "## Task\n"
    "Step 1. Read each passage and write one short note about it: which feature or part of the product it is about, and whether it fits this user story: \"yes\", \"partly\" or \"no\".\n"
    "\n"
    "Step 2. Write the security requirements that this user story needs.\n"
    '- Use only the passages with "yes" or "partly". From a passage with "partly", use only the part that is about this user story.\n'
    "- State only what a passage says, and only about the names that it describes.\n"
    "- Where no passage fits a point, write the requirement in general words. That is a correct answer.\n"
    "\n" + AS_MANY + "\n"
)
FORMAT_NOTES = (
    "## Output Format\n"
    'Respond with a JSON object with two keys, in this order: "passage_notes" and then "requirements".\n'
    '- passage_notes: array of objects, one for each passage, each with "passage" (its number), "about" (12 words at most) and "fits_story" ("yes", "partly" or "no")\n'
    "- requirements: array of objects. Each requirement must have:\n"
    "$json_schema\n"
    "\n" + ALSO + "\n" + ONLY_JSON
)

# ---------------------------------------------------------------- 4. obligations and facts apart
TASK_OBLIGATIONS = (
    "## Task\n"
    "Write the security requirements that this user story needs.\n"
    "\n"
    "A requirement says what the system shall do. It does not describe how the product works today. Keep the two apart:\n"
    "\n"
    '1. Write each sentence of the description as an obligation: "The system shall <response>". Use "When <trigger>, the system shall <response>" only for a trigger that the user story states.\n'
    "2. Do not write in any field how the product works now: no present default, and no statement about what a setting, a file or a class does or holds now. In the rationale, explain the threat.\n"
    "3. If a fact about the product is necessary, give it only in source_references, as one string for each fact: the number of the passage in square brackets, then the exact words of the passage, without backslashes.\n"
    "4. Name a setting, a command, an endpoint, a class or a file only if the documentation, the user story or the system context gives that name. Where they give none, write the requirement in general words. That is a correct answer.\n"
    "\n" + AS_MANY + "\n"
)

# ---------------------------------------------------------------- 5. criterion by criterion
TASK_CRITERION = (
    "## Task\n"
    "Write one security requirement for each acceptance criterion of the user story, in the order of the criteria. Do not write other requirements.\n"
    "\n"
    "For each criterion:\n"
    "1. Check if a passage of the documentation is about this criterion. A passage about a different feature does not count.\n"
    "2. If a passage is about it, write the requirement with the names and the values of that passage, and state only what the passage says.\n"
    "3. If no passage is about it, write the requirement in general words, with no name that is not in the user story or the system context. That is a correct answer.\n"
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
    "Three requirements and one unused line, in short form:\n"
    '- Supported by passage [1]: "The controller shall reject a remote command that opens a vent beyond the value of vent.max_open_percent. The documentation gives 40 as its default." The passage says both things, so the requirement can say them.\n'
    '- A name with no description, passage [2]: "The operator shall set heater.safety_cutoff, and the start-up check shall confirm that it is set." The passage only names the setting. So the requirement does not say what the setting does and gives no default.\n'
    '- No passage: "The controller shall authenticate each remote command." No passage is about authentication, so the requirement is general and names no setting.\n'
    "- PUMP_LOCK_TIMEOUT is only in a line of source code. The line does not say what it does, so no requirement uses it.\n"
    "\n"
)
TASK_CONTRAST = (
    "## Task\n"
    "Write the security requirements that this user story needs. Handle the project documentation as the example shows:\n"
    "\n"
    "1. State about the product only what a passage says.\n"
    "2. A name from a heading or a list entry can be named as a thing to check. Do not say what it does or what its default is.\n"
    "3. Where no passage fits a point, write the requirement in general words. That is a correct answer.\n"
    "4. Use the full output format below for each requirement, not the short form of the example.\n"
    "\n" + AS_MANY + "\n"
)

DESIGNS = [
    ("v2_core", "The shared short frame alone: documents first, plain wording, the documentation as the only source of facts, two rules for the documentation, as many requirements as the story needs.", HEAD + TASK_CORE + FORMAT_PLAIN),
    ("v2_evidence_first", "The short frame plus the design 'evidence first': each requirement starts with at most two exact quotes and their passage numbers, and is written from these quotes only.", HEAD + TASK_EVIDENCE + FORMAT_EVIDENCE),
    ("v2_names_first", "The short frame plus the design 'names first': the answer starts with a list of at most 10 usable names with the exact words of their passage or 'no description'; requirements use only these names.", HEAD + TASK_NAMES + FORMAT_NAMES),
    ("v2_passage_notes", "The short frame plus the design 'passage notes first': one note for each passage (what it is about; fits the story yes, partly or no); requirements use only passages that fit.", HEAD + TASK_NOTES + FORMAT_NOTES),
    ("v2_obligations", "The short frame plus the design 'obligations and facts apart': each sentence of the description is an obligation in a shall form; facts about the product stand only in source_references as exact quotes.", HEAD + TASK_OBLIGATIONS + FORMAT_PLAIN),
    ("v2_by_criterion", "The short frame plus the design 'criterion by criterion': one requirement for each acceptance criterion, from a passage that is about it, or in general words when no passage is.", HEAD + TASK_CRITERION + FORMAT_PLAIN),
    ("v2_contrast_example", "The short frame plus the design 'one contrast example': a short invented example from a far domain shows a supported statement, a name with no description, a point with no passage, and a code line that is not used.", HEAD + EXAMPLE + TASK_CONTRAST + FORMAT_PLAIN),
]

for name, description, user in DESIGNS:
    d = VDIR / name
    if not d.exists():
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
