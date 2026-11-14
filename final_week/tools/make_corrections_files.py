"""Make the corrections files of the Study 2 fact sheets from the cross-check result.

Input:  coded_project/real_test_cases/study2/story_check/crosscheck_2026-11-14.json
        (the merged result of the cross-check workflow: for each story the accepted and the
        rejected corrections, each with its code E1 to E6, a plain line, a quote and a place)
Output, in the same folder:
  corrections.json          the lines that the review sheet shows below each fact sheet
  key_changes_v4.json       the changes of the scoring key for the sensitivity row "corrected key"
  corrections_summary.md    the list in simple words, for the approval of the author

Two uses, two lists
  The scoring key (key_changes_v4.json) uses each accepted E1, E2 and E3 item: the question there is
  "can a model write this name with no documents?".
  The review sheet (corrections.json) asks a different question: "is this a name that a standard or a
  third-party library defines?". A name that the project itself defines stays a project name in the
  sheet, also when a model can guess it. So the names in SHEET_KEEPS_PROJECT_NAME are not shown as
  standard names in the sheet. A second adversarial review of the sheet (14 November 2026) asked for
  this split, and for the changed wording in SHEET_LINE.

The stories and fact sheets themselves do not change. This script reads no result of the study.
Usage (from the workspace root):  python3 final_week/tools/make_corrections_files.py
"""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SC = ROOT / "coded_project" / "real_test_cases" / "study2" / "story_check"
SRC = SC / "crosscheck_2026-11-14.json"

CODE_TEXT = {
    "E1": "A name on the fact sheet is not in the documents, or it is not a name of the project.",
    "E2": "A name on the fact sheet is a standard name. A model can write it with no documents.",
    "E3": "A name that was listed as standard is a name of the project.",
    "E4": "A fact, or a part of the story, says more than the documents, or says something different.",
    "E5": "The story text contains a name of the fact sheet, so the model gets it for free.",
    "E6": "A good answer to the story is possible with no documents.",
}

# E2 names that the project itself defines (its own class, option value, team or placeholder).
# The scoring key removes them (key_changes_v4.json). The review sheet does not call them standard.
SHEET_KEEPS_PROJECT_NAME = {
    "strict": "a value of the Keycloak option fips-mode",
    "pbkdf2-sha256": "the name of a Keycloak password-hashing provider",
    "pbkdf2-sha512": "the name of a Keycloak password-hashing provider",
    "ResourceOwnerPasswordValidator": "a Bitwarden class",
    "NotFoundException": "a Bitwarden exception class",
    "_authorizationService": "a field name in the Bitwarden code examples",
    "MasterKey": "a struct of the Bitwarden SDK",
    "key-management team": "a Bitwarden team",
    "ClientStore": "a Bitwarden class",
    "CustomTokenRequestValidator": "a Bitwarden class",
    "@uid@": "a placeholder in the Mastodon documentation",
}

# Wording for the sheet where the line of the cross-check does not fit a rater (story, target) -> text.
SHEET_LINE = {
    ("KC-S2-003", "ldapBc"): "`ldapBc` is a sample name in one documentation example. It is not a name of the product. Do not judge a requirement on it when the requirement uses it as an example.",
    ("BW-S2-002", "NotFoundError"): "`NotFoundError` is a slip in the documentation. The code in the same section throws `NotFoundException`. A requirement that names `NotFoundError` uses a wrong name.",
    ("MT-ADV-004", "criterion 3"): "The documentation describes no user action for re-attachment. A requirement that only repeats criterion 3 makes no claim. A requirement that names or describes the action as a step that Mastodon has now makes an unsupported claim.",
    ("KC-S2-003", "fact 3"): "Fact 3 says that vault files are named ${vault.<realmname>_<secretname>}. The file name has no ${vault.} wrapper: it is <realmname>_<secretname>, for example secrettest_ldapBc (server-vault.md, line 135). Line 59 of that file shows the file name inside the placeholder form. The ${vault.<alias>} form is the placeholder that the admin console uses.",
    ("BW-S2-003", "criterion 2"): "The documentation says that the master key used for unlock is also used for authentication. The hash sent to the server is derived from that key (PBKDF2, 1 iteration). The hash and the key are different values, but they are not derived separately.",
    ("BW-S2-002", "criterion 3"): "The story says that controllers do the authorization check. The documentation permits the check in the controller endpoint or in the query or command class.",
}


def target_number(target: str) -> int | None:
    m = re.search(r"(\d+)", target)
    return int(m.group(1)) if m else None


def names(items: list[dict]) -> str:
    return ", ".join(f"`{x['target']}`" for x in sorted(items, key=lambda x: x["target"].lower()))


def main() -> None:
    data = json.loads(SRC.read_text(encoding="utf-8"))
    stories = data["stories"]
    approval_file = SC / "approval.json"
    approval = json.loads(approval_file.read_text(encoding="utf-8")) if approval_file.exists() else None
    sheet: dict[str, object] = {
        "_status": (f"Approved by the author as a list on {approval['approved_at']}. He did not verify the technical content. "
                    if approval else "Pending the approval of the author. ")
                   + "Proposed by GPT-6 Astra (Codex) and Gemini 4 Argon at the request of the author, then checked by two Claude "
                     "verifiers and an arbiter against the documentation (14 November 2026).",
        "_source": "crosscheck_2026-11-14.json",
        "_format": "For each story a list of entries. kind: not_documented, standard, project, fact, criterion or story. "
                   "n: the number of the fact or criterion. names: the names of the entry. text: the line that the sheet shows.",
    }
    v4: dict[str, dict] = {}
    totals = Counter()
    md: list[str] = []

    for s in stories:
        sid = s["story_id"]
        acc = s["accepted"]
        by = {c: [x for x in acc if x["code"] == c] for c in CODE_TEXT}
        for c, v in by.items():
            totals[c] += len(v)

        entries = []
        for x in sorted(by["E1"], key=lambda x: x["target"].lower()):
            text = SHEET_LINE.get((sid, x["target"])) or f"`{x['target']}` is not in the documentation. A claim that uses this name has no support."
            entries.append({"kind": "not_documented", "n": None, "names": [x["target"]], "text": text})
        std = [x for x in by["E2"] if x["target"] not in SHEET_KEEPS_PROJECT_NAME]
        if std:
            entries.append({"kind": "standard", "n": None, "names": sorted(x["target"] for x in std),
                            "text": "Standard names (a standard or a third-party library defines them, not this project): " + names(std) + "."})
        if by["E3"]:
            entries.append({"kind": "project", "n": None, "names": sorted(x["target"] for x in by["E3"]),
                            "text": "Names of this project (the fact sheet lists them as standard names): " + names(by["E3"]) + "."})
        for x in sorted(by["E4"], key=lambda x: (x["target_kind"] != "fact", target_number(x["target"]) or 0)):
            low = x["target"].lower()
            kind = "fact" if x["target_kind"] == "fact" else ("criterion" if "criterion" in low else "story")
            n = target_number(x["target"]) if kind != "story" else None
            body = SHEET_LINE.get((sid, low)) or x["plain_line"]
            label = f"Fact {n}" if kind == "fact" else (f"Criterion {n} of the story" if kind == "criterion" else "The story")
            entries.append({"kind": kind, "n": n, "names": [], "text": f"{label}: {body}"})
        if entries:
            sheet[sid] = entries

        v4[sid] = {
            "remove_identifiers": sorted(x["target"] for x in by["E1"] + by["E2"] if x["target_kind"] == "identifier"),
            "add_identifiers": sorted(x["target"] for x in by["E3"]),
            "no_credit_already": sorted(x["target"] for x in by["E5"] if x["target_kind"] == "identifier"),
        }

        md.append(f"\n### {sid} ({s['project']}): {len(acc)} corrections\n")
        if not acc:
            md.append("No correction.\n")
        for c in CODE_TEXT:
            if not by[c]:
                continue
            if c == "E2":
                md.append(f"- **Standard names ({len(by[c])}):** " + "; ".join(f"`{x['target']}` ({x.get('owner') or 'standard'})" for x in by[c]) + ".")
            else:
                for x in by[c]:
                    who = "both verifiers" if x.get("decided_by") == "both verifiers" else "the arbiter"
                    first = "found by GPT and Gemini" if x.get("origin") == "proposed" else "found by the Claude check"
                    md.append(f"- **{c}, {x['target']}** ({first}, confirmed by {who}): {x['plain_line']}")
        if s["rejected"]:
            md.append(f"\nNot accepted ({len(s['rejected'])}): " + "; ".join(f"{x['code']} {x['target']}" for x in s["rejected"]) + ".")

    (SC / "corrections.json").write_text(json.dumps(sheet, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    (SC / "key_changes_v4.json").write_text(json.dumps(v4, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

    n_acc = sum(len(s["accepted"]) for s in stories)
    n_rej = sum(len(s["rejected"]) for s in stories)
    n_prop_acc = sum(x.get("origin") == "proposed" for s in stories for x in s["accepted"])
    n_prop_rej = sum(x.get("origin") == "proposed" for s in stories for x in s["rejected"])
    head = [
        "# Corrections to the fact sheets of Study 2: the list for your approval\n",
        "*Made on 14 November 2026 by `final_week/tools/make_corrections_files.py`. It contains inputs only (stories, fact sheets, documentation). It contains no result of the study.*\n",
        "**Read only this first page. Do not read the full list below before your labels are locked:** it says which names a model can write with no documents, and that can influence a label.\n",
        "## How the list was made\n",
        "1. An AI wrote the 15 fact sheets on 2 November, before the study ran.",
        "2. You gave the 10 Keycloak and Bitwarden stories to Codex (GPT) and Gemini 4 Argon. They wrote corrections.",
        "3. Two Claude agents (Opus and Sonnet) checked each story against the documents, independently. They judged each correction of GPT and Gemini, and they looked for more errors in all 15 stories. An Opus arbiter decided each point on which the two did not agree.",
        f"4. Result: {n_acc} corrections accepted, {n_rej} not accepted. Of the corrections of GPT and Gemini, {n_prop_acc} were accepted and {n_prop_rej} were not.\n",
        "## What the corrections are\n",
        "| Code | Meaning | Accepted |",
        "|---|---|---|",
    ]
    head += [f"| {c} | {t} | {totals[c]} |" for c, t in CODE_TEXT.items()]
    head += [
        "",
        "## What changes, and what does not\n",
        "- The stories and the fact sheets do not change. They are the scoring key of a study that is complete.",
        "- The review sheet shows the corrections of the codes E1 to E4 below each fact sheet, so that the raters use correct facts.",
        "- The automated score is calculated a second time with a corrected key: the names with code E1 and E2 give no credit, and the names with code E3 give credit. The thesis reports both scores.",
        f"- In the review sheet, {len(SHEET_KEEPS_PROJECT_NAME)} of the E2 names stay names of the project, because the project itself defines them (for example a Bitwarden class).",
        "- The thesis says who wrote the fact sheets, who checked them, and how many corrections there were.\n",
        "## Your approval\n",
        (f"You approved this list as a whole on {approval['approved_at']} (your words: \"{approval['his_words']}\"). You did not check the technical content, and the thesis says so.\n"
         if approval else
         "You do not have to check the technical content. Read the three points below. Then answer \"corrections approved\", or name a point that you want to discuss.\n"),
        "## The three points that matter most\n",
        f"1. **Many names on the fact sheets are standard names ({totals['E2']}).** Examples: names from ASP.NET Core, WebAuthn and Bouncy Castle. A model can write them with no documents, so they make the automated score less strict.",
        f"2. **Some names are not in the documents, or are not real names of the project ({totals['E1']}).** A requirement that uses such a name did not get it from the documents.",
        "3. **The Mastodon fact sheets have the most serious faults.** Several of their facts are not in the Mastodon documents. An AI wrote these fact sheets from an earlier answer key, and nobody checked them against the documents before today.\n",
        "---\n",
        "## The full list (do not read before your labels are locked)\n",
    ]
    (SC / "corrections_summary.md").write_text("\n".join(head + md) + "\n", encoding="utf-8")
    print(f"corrections: {n_acc} accepted, {n_rej} not accepted, in {len(stories)} stories")
    print("  by code:", dict(sorted(totals.items())))
    n_entries = sum(len(v) for k, v in sheet.items() if not k.startswith("_"))
    print(f"  written: corrections.json ({n_entries} sheet entries in {len(sheet) - 3} stories), key_changes_v4.json, corrections_summary.md")


if __name__ == "__main__":
    main()
