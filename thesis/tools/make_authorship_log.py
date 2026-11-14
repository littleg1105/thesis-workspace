"""Make thesis/authorship_log.md from the commit history of the thesis folder.

Each commit message in thesis/ starts with a tag that says who made the content:
  [AI-draft:model]  [AI-check:model]  [AI-fix:model]  [author]  [tool]
The log lists each commit that changed a chapter file, in time order, and gives a
count for each chapter. The AI-use statement of the thesis must agree with it.

Usage (from the workspace root):  python3 thesis/tools/make_authorship_log.py
"""

from __future__ import annotations

import re
import subprocess
from collections import defaultdict
from pathlib import Path

THESIS = Path(__file__).resolve().parents[1]
ROOT = THESIS.parent
TAG = re.compile(r"^\[(AI-draft|AI-check|AI-fix|author|tool)(?::([^\]]+))?\]\s*(.*)$")
WHO = {
    "AI-draft": "AI model, first draft",
    "AI-check": "AI model, check of a draft",
    "AI-fix": "AI model, correction of marked text",
    "author": "the author",
    "tool": "scripts and data",
}


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True, check=True).stdout


def main() -> None:
    raw = git("log", "--reverse", "--date=iso-strict", "--format=@@%h|%ad|%s", "--name-only", "--", "thesis/chapters")
    commits = []
    for block in raw.split("@@")[1:]:
        head, *files = [line for line in block.splitlines() if line.strip()]
        sha, date, subject = head.split("|", 2)
        m = TAG.match(subject)
        kind, model, text = (m.group(1), m.group(2) or "", m.group(3)) if m else ("no tag", "", subject)
        chapters = sorted(Path(f).name for f in files if f.startswith("thesis/chapters/"))
        commits.append({"sha": sha, "date": date[:16].replace("T", " "), "kind": kind, "model": model, "text": text, "files": chapters})

    out = [
        "# Authorship log\n",
        "*Made by `thesis/tools/make_authorship_log.py` from the commit history. Do not edit it by hand.*\n",
        "The log shows, for each chapter file, which commits changed it and who made the content of each commit.\n",
    ]
    if not commits:
        out.append("No commit has changed a chapter file yet.\n")
    else:
        per_file: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
        for c in commits:
            for f in c["files"]:
                per_file[f][c["kind"]] += 1
        kinds = ["AI-draft", "AI-check", "AI-fix", "author", "no tag"]
        out.append("## Commits for each chapter file\n")
        out.append("| File | " + " | ".join(kinds) + " |")
        out.append("|---|" + "---|" * len(kinds))
        for f in sorted(per_file):
            out.append(f"| {f} | " + " | ".join(str(per_file[f].get(k, 0)) for k in kinds) + " |")
        out.append("\n## All commits in time order\n")
        out.append("| Date | Commit | Content made by | Model | Files | Message |")
        out.append("|---|---|---|---|---|---|")
        for c in commits:
            out.append(
                f"| {c['date']} | {c['sha']} | {WHO.get(c['kind'], 'NOT TAGGED')} | {c['model'] or '-'} | "
                f"{', '.join(c['files'])} | {c['text'].replace('|', '/')} |"
            )
    (THESIS / "authorship_log.md").write_text("\n".join(out) + "\n")
    print(f"authorship log: {len(commits)} commits on chapter files")


if __name__ == "__main__":
    main()
