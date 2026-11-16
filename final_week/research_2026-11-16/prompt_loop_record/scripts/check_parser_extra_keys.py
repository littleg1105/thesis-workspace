"""Check that the answer reader accepts extra keys: a top-level list before "requirements",
and an "evidence" key at the start of a requirement."""
import json

from tuning_lib import parse

req = {
    "evidence": [{"passage": 2, "quote": "the exact words of the passage"}],
    "id": "SR-001",
    "user_story_id": "X-1",
    "title": "A title",
    "description": "The system shall do a thing.",
    "rationale": "Because of a threat.",
    "acceptance_criteria": ["It does the thing."],
    "asvs_category": "V2: Authentication",
    "priority": "high",
    "implementation_notes": None,
    "source_references": ["[2] \"the exact words of the passage\""],
}
answer = {
    "names": [{"name": "a.b", "passage": 1, "says": "no description"}],
    "passage_notes": [{"passage": 1, "about": "x", "fits_story": "yes", "kind": "text"}],
    "requirements": [req],
}
for label, text in (
    ("plain JSON", json.dumps(answer)),
    ("inside a code fence", "```json\n" + json.dumps(answer, indent=1) + "\n```"),
):
    r = parse.parse_answer(text, "X-1")
    print(label, "| requirements:", len(r.requirements), "| failed validation:", r.n_requirements_failed_validation, "| method:", r.method)
    d = parse.requirement_dicts(r.requirements)[0]
    print("   kept keys:", sorted(d.keys()))
