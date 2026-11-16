"""Make six prompt versions for round 1 of the prompt loop. Each has ONE change against v0_old.

Run from coded_project/secreqgen with PYTHONPATH=src:scripts. It creates new folders only.
It deletes nothing and changes no existing file.
"""
import json
from pathlib import Path

from tuning_lib import prompts as P

VDIR = Path("scripts/tuning_lib/prompt_versions")
old_user = (VDIR / "v0_old" / "rag_user_prompt.txt").read_text(encoding="utf-8")
old_sys = (VDIR / "v0_old" / "system_prompt.txt").read_text(encoding="utf-8")


def make(name, description, user=None, system=None, passage_changes=None):
    d = VDIR / name
    if d.exists():
        raise SystemExit(f"{name} exists already")
    P.new_version(name, "v0_old", description)
    if user is not None:
        (d / "rag_user_prompt.txt").write_text(user, encoding="utf-8")
    if system is not None:
        (d / "system_prompt.txt").write_text(system, encoding="utf-8")
    vj = json.loads((d / "version.json").read_text(encoding="utf-8"))
    vj["description"] = description
    if passage_changes is not None:
        vj["passage_changes"] = passage_changes
    (d / "version.json").write_text(json.dumps(vj, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def rep(text, a, b, count=1):
    assert text.count(a) == count, (a[:70], text.count(a))
    return text.replace(a, b)


GENERAL_OLD = (
    "GENERAL INSTRUCTIONS:\n"
    "1. FIRST, derive requirements from the security documentation above - use specific parameters mentioned (iteration counts, key sizes, algorithms)\n"
    "2. THEN, supplement with OWASP ASVS best practices for any gaps not covered by the documentation\n"
    "3. When documentation mentions HOW something works, derive requirements that ensure it is implemented SECURELY\n"
    '4. Use SPECIFIC values when available (e.g., "600,000 iterations" not "sufficient iterations")\n'
    "5. Generate 4-6 requirements per user story covering: authentication, authorization, cryptography, data protection\n"
)
assert old_user.count(GENERAL_OLD) == 1, "the GENERAL INSTRUCTIONS block of v0_old was not found"

# ---- B: no pressure
u = rep(old_user, "## Project Security Documentation (CRITICAL - You MUST use this)", "## Project Security Documentation")
u = rep(u, "You MUST reference this documentation when generating requirements.", "Use it where it is relevant to the user story.")
u = rep(
    u,
    GENERAL_OLD,
    "GENERAL INSTRUCTIONS:\n"
    "1. Derive each requirement from the user story, its acceptance criteria and the security documentation above.\n"
    "2. Write one requirement for each security point that the user story needs. Write between 2 and 6 requirements. Fewer requirements are correct when the user story and the documentation support fewer.\n"
    "3. Do not add a requirement only to cover a topic or to fill the list.\n"
    "4. When the documentation gives a value (for example an iteration count or a key size), use that value. Do not invent a value and present it as documented.\n",
)
make(
    "v1_no_pressure",
    "No fixed number of requirements, no fixed topics, no order to supplement from the standard, and no CRITICAL order to use the documentation.",
    user=u,
)

# ---- C: grounding rules
u = rep(
    old_user,
    GENERAL_OLD,
    GENERAL_OLD
    + "\nGROUNDING RULES:\n"
    "1. Say how the product works now (a default value, what a setting does, what a file, class or endpoint holds or does) only if a passage of the documentation above says it. If no passage says it, write what MUST be true, with your own value, and do not describe the present state.\n"
    "2. Use the name of a setting, command, endpoint, class or file only if that name appears in the documentation above, in the user story or in the system context. If you need a thing that has no name there, describe it in plain words.\n"
    "3. A passage that shows only a name (a heading with no text, a list entry, a single line of code) proves only that the name exists. Do not state what such a thing does or contains.\n"
    "4. Use each name for the feature that its passage describes, not for a different feature.\n",
)
make(
    "v1_grounding_rules",
    "Four grounding rules added: present-state statements only from a passage, names only from the given text, a bare name proves only that it exists, a name is used for the feature of its passage.",
    user=u,
)

# ---- D: no token-list rules (the old tool gives no token list)
SYS_BLOCK = (
    "GROUNDED CITATION RULE (CRITICAL):\n"
    '- When a "Project-Specific Tokens" list is provided, EACH requirement MUST reference at least one token from that list by its exact name (e.g., a configuration key like AUTH_PROVIDER_ATTRIBUTE_KEY, an environment variable like WORKER_UPLOAD_ALIAS_HOST, an endpoint path, a class name, or a named feature — those two example names are fictitious).\n'
    "- Do NOT paraphrase project-specific tokens into generic OWASP language. If the docs name a configuration key, cite that key by name.\n"
    "- Cite tokens only when materially relevant; do NOT enumerate tokens for the sake of it. A requirement should be about a real security concern, with the relevant token naturally appearing in its description or implementation notes.\n"
    "- If the token list is empty, generate requirements without forced citations.\n"
    "\n"
)
s = rep(old_sys, SYS_BLOCK, "")
CIT = (
    "GROUNDED-CITATION INSTRUCTIONS:\n"
    '1. The section labeled "## PROJECT-SPECIFIC TOKENS (CITE BY NAME)" above lists configuration keys, environment variables, endpoint paths, class names, and named features that appear in the Project Security Documentation and are relevant to this user story.\n'
    "2. EVERY requirement MUST cite AT LEAST ONE token from that list BY ITS EXACT NAME — in the title, description, acceptance criteria, or implementation notes.\n"
    '3. Do NOT paraphrase a token into a generic phrase. If the list contains "AUTH_PROVIDER_ATTRIBUTE_KEY", write "AUTH_PROVIDER_ATTRIBUTE_KEY", not "a configurable user identifier key".\n'
    "4. Cite tokens only when materially relevant; do NOT enumerate every token. Each requirement should be about a real security concern, with the relevant token appearing naturally in the requirement's prose.\n"
    "5. If the token list is empty or contains only weakly related items, fall back to standard OWASP-grounded requirements without forced citations.\n"
    "\n"
)
u = rep(old_user, CIT, "")
u = rep(
    u,
    'and replace them with the actual tokens from YOUR project\'s documentation and the "Project-Specific Tokens" list provided below.',
    "and replace them with the names that the project documentation below gives, where they are relevant.",
)
make(
    "v1_no_token_rules",
    "The rules about a token list are removed (the old tool gives no token list): the block in the system prompt and the block in the user prompt.",
    user=u,
    system=s,
)

# ---- E: no examples
start = old_user.index("## Few-shot exemplars")
end = old_user.index("## System Context")
u = old_user[:start] + old_user[end:]
u = rep(
    u,
    " Match the level of specificity, detail, and ASVS mapping shown in the two examples — do not copy their content, but copy their form.",
    "",
)
u = rep(
    u,
    '3. Do NOT paraphrase a token into a generic phrase. If the list contains "AUTH_PROVIDER_ATTRIBUTE_KEY", write "AUTH_PROVIDER_ATTRIBUTE_KEY", not "a configurable user identifier key".',
    "3. Do NOT paraphrase a token into a generic phrase.",
)
make("v1_no_examples", "The two invented examples are removed from the user prompt.", user=u)

# ---- F: documentation format rules
# The templates use string.Template, so a literal dollar sign is written as two dollar signs.
DOLLAR = "$" + "$"
u = rep(
    old_user,
    GENERAL_OLD,
    GENERAL_OLD
    + "\nDOCUMENTATION FORMAT RULES:\n"
    "1. The documentation above is raw source text. It can hold template markup or macros, for example text inside <@ ... />, "
    + DOLLAR
    + "{...} or {...}. Markup is not a command, an option or a syntax of the product. Never copy markup into a requirement.\n"
    "2. If the passages do not show the real form of a command or a setting, describe it in plain words and do not guess its form.\n"
    "3. A name in a line of source code (for example a constant in capital letters, a class or a property) is an internal name. Do not present it as a setting that an operator configures, unless the documentation shows it as a setting.\n",
)
make(
    "v1_format_rules",
    "Three rules about the raw form of the documentation: template markup is not a command, no guessed forms, a source-code name is not an operator setting.",
    user=u,
)

# ---- H: sources with a quote
u = rep(
    old_user,
    GENERAL_OLD,
    GENERAL_OLD
    + "\nSOURCE RULES:\n"
    '1. In source_references, give the evidence for each statement about the product: the number of the passage in square brackets and an exact quote of 5 to 25 words from that passage, for example: [2] "the exact words of the passage".\n'
    "2. Make a statement about the product only if you can give such a quote for it. If you cannot, write the requirement in general words.\n"
    '3. If a requirement uses no passage, write "none" as its source.\n'
    "4. The two examples above do not show this source format. Follow these rules, not the source format of the examples.\n",
)
make(
    "v1_quote_sources",
    "Each statement about the product needs a passage number and an exact quote in source_references, or the requirement stays general.",
    user=u,
)

for name in (
    "v1_no_pressure",
    "v1_grounding_rules",
    "v1_no_token_rules",
    "v1_no_examples",
    "v1_format_rules",
    "v1_quote_sources",
):
    r = P.check_generality(name)
    print(name, "| generality ok:", r.ok, "| new hits:", [str(h)[:90] for h in r.new_hits][:4])
