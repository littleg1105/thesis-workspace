"""Make the story-check file for the 10 Keycloak and Bitwarden stories of Study 2.

It reads only inputs (stories, fact sheets, documentation). It reads no result.
For each story it lists each identifier and each fact next to the documentation
lines that mention it, so that a person can check the fact sheet quickly.

Usage (from the thesis root):
    python3 final_week/tools/make_story_checklist.py
Output:
    coded_project/real_test_cases/study2/story_check/checklist_george.md
The script never overwrites an existing checklist (it would delete notes).
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RTC = ROOT / "coded_project" / "real_test_cases"
STUDY2 = RTC / "study2"
OUT = STUDY2 / "story_check" / "checklist_george.md"
PROJECTS = ["keycloak", "bitwarden"]
STOP = set(
    "that this with from have must into only when then than they them their there which "
    "will would should could also does done been being each other such more most over under "
    "about after before where while were what your ours used uses using make made need needs "
    "instead default defaults value values either never always".split()
)


def load_docs(docs_dir: Path) -> dict[str, list[str]]:
    docs = {}
    for p in sorted(docs_dir.rglob("*.md")):
        docs[str(p.relative_to(docs_dir))] = p.read_text(errors="replace").splitlines()
    return docs


def hits(term: str, lines: list[str]) -> list[int]:
    return [i for i, line in enumerate(lines, start=1) if term in line]


def link(docs_rel: str, fname: str, line: int | None = None, short: bool = False) -> str:
    target = f"../../{docs_rel}/{fname}".replace(" ", "%20")
    if line and short:
        return f"[{line}]({target}#L{line})"
    if line:
        return f"[{Path(fname).name}:{line}]({target}#L{line})"
    return f"[{fname}]({target})"


def line_list(docs_rel: str, per_file: list, limit: int) -> str:
    parts = []
    for fname, found in per_file:
        if found:
            more = f" +{len(found) - limit}" if len(found) > limit else ""
            parts.append(f"{Path(fname).name}: " + ", ".join(link(docs_rel, fname, n, short=True) for n in found[:limit]) + more)
    return "; ".join(parts)


def cell(text: str, limit: int = 360) -> str:
    text = " ".join(text.split()).replace("|", "\\|")
    return text if len(text) <= limit else text[: limit - 1] + "…"


def best_lines(fact: str, story: dict, src: dict[str, list[str]], k: int = 3, width: int = 3):
    """Return the k best windows of `width` lines. The documentation is hard-wrapped,
    so one sentence is often on two or three lines."""
    fs = story["fact_sheet"]
    strong = [t for t in fs["identifiers"] if t in fact]
    medium = [t for t in fs["generic_terms"] if t in fact]
    words = {w for w in re.findall(r"[A-Za-z0-9][A-Za-z0-9-]{2,}", fact.lower()) if w not in STOP}
    scored = []
    for fname, lines in src.items():
        for n in range(1, len(lines) + 1):
            if not lines[n - 1].strip():
                continue
            window = " ".join(lines[n - 1 : n - 1 + width])
            low = window.lower()
            score = 5 * sum(t in window for t in strong) + 3 * sum(t in window for t in medium)
            score += sum(1 for w in words if w in low)
            if score >= 3:
                scored.append((score, fname, n, window))
    scored.sort(key=lambda x: (-x[0], x[1], x[2]))
    chosen = []
    for item in scored:
        if all(not (item[1] == c[1] and abs(item[2] - c[2]) < width) for c in chosen):
            chosen.append(item)
        if len(chosen) == k:
            break
    return sorted(chosen, key=lambda x: (x[1], x[2]))


def main() -> None:
    if OUT.exists():
        sys.exit(f"{OUT} exists. Delete or rename it first: this script does not overwrite your notes.")
    out: list[str] = []
    flags: list[str] = []
    out.append("# Story check: Keycloak and Bitwarden (Study 2)\n")
    out.append(
        "*Made by `final_week/tools/make_story_checklist.py` on 14 November 2026. "
        "It shows only inputs: the stories, the fact sheets and the documentation. It shows no result.*\n"
    )
    out.append("## What to do\n")
    out.append(
        "For each of the 10 stories:\n\n"
        "1. Read the story and its acceptance criteria.\n"
        "2. Look at the identifier table. An identifier must be a name that the documentation uses for this story. "
        "The table shows the lines where a script found it. Open a line if you have a doubt.\n"
        "3. Read each fact. The table shows the best matching documentation lines. "
        "Decide if the documentation says what the fact says.\n"
        "4. Write each error as one line in the block **Your corrections**. If the story is correct, leave the word `none`.\n"
        "5. Change `Checked: no` to `Checked: yes`.\n\n"
        "Rules:\n\n"
        "- Do not edit the two `stories.json` files. They are the scoring key of a study that is complete.\n"
        "- Do not open the `results` folders or the old `review` folder.\n"
        "- The script only matches text. It does not understand the text. The decision is yours.\n"
        "- Stop after 15 minutes for one story. Write what is open and continue.\n\n"
        "The types of error to look for:\n\n"
        "| Code | Error | Example of a correction line |\n|---|---|---|\n"
        "| E1 | An identifier is not in the documentation, or it is not a name of this project. | `E1 identifier foo-bar: not in the documents` |\n"
        "| E2 | An identifier is a standard name that a model knows without the documents (it must be a generic term). | `E2 identifier TOTP: generic, not specific to the project` |\n"
        "| E3 | A generic term is a name of this project (it must be an identifier). | `E3 generic term kc.sh: specific to Keycloak` |\n"
        "| E4 | A fact says something that the documentation does not say, or says the opposite. | `E4 fact 6: the documents say port 8080 only for HTTP` |\n"
        "| E5 | The story text or a criterion contains an identifier, so the model gets the answer for free. | `E5 criterion 2 contains hostname-strict` |\n"
        "| E6 | The story does not need the documentation: a good answer is possible without it. | `E6 story is generic` |\n"
    )
    summary_at = len(out)
    out.append("")  # placeholder for the summary of script flags

    for project in PROJECTS:
        data = json.loads((STUDY2 / project / "stories.json").read_text())
        docs_rel = data["docs_dir"]
        docs = load_docs(RTC / docs_rel)
        out.append(f"\n---\n\n# Project: {project} ({len(docs)} documentation files in `{docs_rel}`)\n")
        for story in data["stories"]:
            fs = story["fact_sheet"]
            sid = story["id"]
            src = {f: docs[f] for f in fs["source_files"]}
            text = story["story"] + "\n" + "\n".join(story["acceptance_criteria"])
            out.append(f"\n---\n\n## {sid}: {story['title']}\n")
            out.append("Source files: " + ", ".join(f"{link(docs_rel, f)} ({len(src[f])} lines)" for f in src) + "\n")
            out.append(f"**Story.** {story['story']}\n")
            out.append("**Acceptance criteria.**\n")
            out.extend(f"{i}. {c}" for i, c in enumerate(story["acceptance_criteria"], start=1))

            out.append(f"\n### Identifiers ({len(fs['identifiers'])})\n")
            out.append("| # | Identifier | Lines in the source files | Other documentation files with it | In the story text |")
            out.append("|---|---|---|---|---|")
            for i, ident in enumerate(fs["identifiers"], start=1):
                per_file = [(f, hits(ident, lines)) for f, lines in src.items()]
                n_src = sum(len(h) for _, h in per_file)
                shown = line_list(docs_rel, per_file, 5)
                others = [f for f, lines in docs.items() if f not in src and hits(ident, lines)]
                in_story = ident in text
                if n_src == 0:
                    where = "**0 lines**"
                    flags.append(
                        f"{sid}: identifier `{ident}` has 0 lines in the source files"
                        + (f" (but it is in {len(others)} other files)" if others else " and 0 lines in all other files")
                    )
                else:
                    where = shown
                if in_story:
                    flags.append(f"{sid}: identifier `{ident}` is in the story text or in a criterion")
                out.append(
                    f"| {i} | `{ident}` | {where} | {len(others)} | {'**YES**' if in_story else 'no'} |"
                )

            out.append(f"\n### Generic terms ({len(fs['generic_terms'])})\n")
            out.append("These are standard names. They do not count in the automated score.\n")
            out.append("| # | Term | Lines in the source files |")
            out.append("|---|---|---|")
            for i, term in enumerate(fs["generic_terms"], start=1):
                per_file = [(f, hits(term, lines)) for f, lines in src.items()]
                shown = line_list(docs_rel, per_file, 3)
                out.append(f"| {i} | `{term}` | {shown or '0 lines'} |")

            out.append(f"\n### Facts ({len(fs['facts'])})\n")
            for i, fact in enumerate(fs["facts"], start=1):
                out.append(f"**Fact {i}.** {fact}\n")
                found = best_lines(fact, story, src)
                if not found:
                    out.append("- *The script found no matching line. Search the source files yourself.*")
                    flags.append(f"{sid}: fact {i} has no matching line in the source files")
                for _, fname, n, line in found:
                    out.append(f"- {link(docs_rel, fname, n)}: \"{cell(line)}\"")
                out.append("")

            out.append(f"### Your corrections for {sid}\n")
            out.append("- none\n")
            out.append("Checked: no\n")

    summary = ["## What the script flagged\n"]
    if flags:
        summary.append("Look at these lines first. A flag is not always an error.\n")
        summary.extend(f"- {f}" for f in flags)
    else:
        summary.append("The script found no flag: each identifier is in its source files, and no identifier is in a story text.")
    out[summary_at] = "\n".join(summary) + "\n"

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(out) + "\n")
    print(f"written: {OUT.relative_to(ROOT)}  ({len(out)} blocks, {len(flags)} script flags)")
    for f in flags:
        print("  flag:", f)


if __name__ == "__main__":
    main()
