"""Section module: the cross-check of the Study 2 fact sheets on 14 November 2026 (keys fact.storycheck.*).

build() returns dict KEY -> entry. It reads three files of
coded_project/real_test_cases/study2/story_check/ and prints nothing:
  crosscheck_2026-11-14.json   the accepted and the rejected corrections of each story
  key_changes_v4.json          the changes of the scoring key for the row "corrected key"
  approval.json                the approval of the list by the author
These are facts about the inputs of Study 2. They are not results of the study.
Status of each entry: "fact".
"""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

SC = Path("/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/study2/story_check")
REL = "coded_project/real_test_cases/study2/story_check/"
CODES = {
    "e1": "an identifier that is not in the documentation or is not a name of the project",
    "e2": "an identifier that is a standard name, which a model can write with no documents",
    "e3": "a generic term that is a name of the project",
    "e4": "a fact, or a part of the story, that differs from the documentation",
    "e5": "an identifier that is in the story text",
    "e6": "a story that needs the documentation only in part",
}


def build() -> dict:
    cc = json.loads((SC / "crosscheck_2026-11-14.json").read_text(encoding="utf-8"))
    v4 = json.loads((SC / "key_changes_v4.json").read_text(encoding="utf-8"))
    stories = cc["stories"]
    accepted = [(s, x) for s in stories for x in s["accepted"]]
    rejected = [(s, x) for s in stories for x in s["rejected"]]
    out: dict = {}

    def add(key: str, value, definition: str, source: str = "crosscheck_2026-11-14.json", unit: str = "count") -> None:
        out["fact.storycheck." + key] = {
            "value": value, "unit": unit, "display": str(value), "definition": definition,
            "source": REL + source + " (counted by thesis/numbers/sections/story_check.py)", "status": "fact",
        }

    add("stories", len(stories), "Number of Study 2 stories whose fact sheet the cross-check of 14 November 2026 covered.")
    add("accepted", len(accepted), "Number of corrections to the Study 2 fact sheets that the cross-check accepted.")
    add("rejected", len(rejected), "Number of proposed or new corrections that the cross-check did not accept.")
    by_code = Counter(x["code"].lower() for _, x in accepted)
    for code, text in CODES.items():
        add(code, by_code.get(code, 0), f"Number of accepted corrections with code {code.upper()}: {text}.")
    add("proposed_accepted", sum(x.get("origin") == "proposed" for _, x in accepted),
        "Number of corrections that GPT (Codex) and Gemini 4 Argon proposed and that the Claude cross-check accepted.")
    add("proposed_rejected", sum(x.get("origin") == "proposed" for _, x in rejected),
        "Number of corrections that GPT (Codex) and Gemini 4 Argon proposed and that the Claude cross-check did not accept.")
    add("new_accepted", sum(x.get("origin") != "proposed" for _, x in accepted),
        "Number of accepted corrections that the Claude cross-check found and that GPT and Gemini had not proposed.")
    for project in ("mastodon", "keycloak", "bitwarden"):
        add(f"accepted.{project}", sum(s["project"] == project for s, _ in accepted),
            f"Number of accepted corrections in the five {project.capitalize()} stories.")
    add("key.identifiers_removed", sum(len(v["remove_identifiers"]) for v in v4.values()),
        "Number of identifiers that the corrected scoring key removes (codes E1 and E2).", "key_changes_v4.json")
    add("key.identifiers_added", sum(len(v["add_identifiers"]) for v in v4.values()),
        "Number of names that the corrected scoring key adds to the identifiers (code E3).", "key_changes_v4.json")
    add("key.stories_changed", sum(bool(v["remove_identifiers"] or v["add_identifiers"]) for v in v4.values()),
        "Number of stories whose identifier list changes in the corrected scoring key.", "key_changes_v4.json")
    approval = SC / "approval.json"
    if approval.exists():
        a = json.loads(approval.read_text(encoding="utf-8"))
        out["fact.storycheck.approved_at"] = {
            "value": a["approved_at"], "unit": "text", "display": a["approved_at"][:10],
            "definition": "Date on which the author approved the list of corrections as a whole. He did not verify its technical content.",
            "source": REL + "approval.json", "status": "fact",
        }
    return out
