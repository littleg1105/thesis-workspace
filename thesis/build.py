"""Build the thesis document from the chapter sources.

Steps
  1. Read numbers/numbers.json.
  2. In each chapter source, replace {{n:KEY}} with the "display" text of that key.
     {{lit:TEXT}} marks a constant that is not a result (for example a threshold); it becomes TEXT.
     {{tbl:ID}} and {{fig:ID}} become "Table 6.3" and "Figure 6.2". A table gets its number where
     its caption line (a line that starts with ":") holds {{tbl:ID}}. A figure gets its number where
     its marker [[FIGURE: ID | caption | what it shows]] stands. The number is the chapter number
     (the first two digits of the file name) and the position in the chapter.
  3. Check the text: unknown keys, banned claims, em-dashes, headings of level 4, open markers,
     and numbers that look like typed results.
  4. Write the resolved Markdown to build/resolved/ and a report to build/build_report.md.
  5. Run pandoc to make build/body.docx (IEEE citations; the Word reference file when it exists).

Usage (from the workspace root)
  coded_project/secreqgen/.venv/bin/python thesis/build.py            check and build
  coded_project/secreqgen/.venv/bin/python thesis/build.py --check    check only, no pandoc
  coded_project/secreqgen/.venv/bin/python thesis/build.py --draft    an unknown key or an open marker
                                                                      does not stop the build

Exit code: 0 when there is no error, 1 when a check fails or pandoc fails.
The script prints counts only. It never prints a value of the numbers file.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
NUM_KEY = re.compile(r"\{\{n:([^}]+)\}\}")
LIT = re.compile(r"\{\{lit:([^}]+)\}\}")
TBL = re.compile(r"\{\{tbl:([A-Za-z0-9_-]+)\}\}")
FIG = re.compile(r"\{\{fig:([A-Za-z0-9_-]+)\}\}")
FIG_DEF = re.compile(r"\[\[FIGURE:\s*([A-Za-z0-9_-]+)\s*\|")
EM_DASH = "\u2014"
OPEN_MARKERS = re.compile(r"TODO|TBD|XXX|\[\[|\{\{n:\?\}\}")
# Text that looks like a typed result. Section numbers such as "6.5" do not match.
TYPED_RESULT = re.compile(
    r"\d+(?:\.\d+)?\s?%"                      # 12.5 % or 12%
    r"|\bp\s*[=<>]\s*0?\.\d+"                 # p = 0.03
    r"|\b0\.\d{2,}\b(?!\.\d)"                 # 0.62 (but not a version such as 0.40.11)
    r"|\d+(?:\.\d+)?\s+percentage points?"    # 12.5 percentage points
)
CODE_SPAN = re.compile(r"`[^`\n]*`")
FENCE = re.compile(r"^(```|~~~)")


def load_patterns(path: Path) -> list[dict]:
    if not path.exists():
        return []
    items = json.loads(path.read_text())
    out = []
    for it in items:
        flags = re.IGNORECASE if "i" in (it.get("flags") or "") else 0
        out.append({"id": it.get("id", "?"), "rx": re.compile(it["regex"], flags), "reason": it.get("reason", "")})
    return out


def prose_lines(text: str):
    """Yield (line number, line without code spans) for each line that is not inside a code block."""
    fenced = False
    for n, line in enumerate(text.splitlines(), start=1):
        if FENCE.match(line.strip()):
            fenced = not fenced
            continue
        if not fenced:
            yield n, CODE_SPAN.sub(" ", line)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="check only, do not run pandoc")
    ap.add_argument("--draft", action="store_true", help="unknown keys and open markers are warnings")
    ap.add_argument("--chapters", type=Path, default=HERE / "chapters")
    ap.add_argument("--numbers", type=Path, default=HERE / "numbers" / "numbers.json")
    ap.add_argument("--out", type=Path, default=HERE / "build")
    args = ap.parse_args()

    sources = sorted(args.chapters.glob("*.md"))
    if not sources:
        sys.exit(f"No chapter source in {args.chapters}")
    numbers = json.loads(args.numbers.read_text()) if args.numbers.exists() else {}
    patterns = load_patterns(HERE / "wording" / "banned_patterns.json")

    errors: list[str] = []
    warnings: list[str] = []
    rows = []

    # Numbers of tables and figures: by chapter, in the order of their definitions.
    labels: dict[str, str] = {}
    counters: dict[tuple[str, int], int] = {}
    for src in sources:
        chapter = int(src.name[:2]) if src.name[:2].isdigit() else 0
        for line in src.read_text().splitlines():
            found = []
            if line.lstrip().startswith(":"):
                found += [("tbl", m.group(1)) for m in TBL.finditer(line)]
            found += [("fig", m.group(1)) for m in FIG_DEF.finditer(line)]
            for kind, ident in found:
                if (kind, ident) in labels:
                    errors.append(f"{src.name}: the {'table' if kind == 'tbl' else 'figure'} id '{ident}' is defined two times")
                    continue
                counters[(kind, chapter)] = counters.get((kind, chapter), 0) + 1
                labels[(kind, ident)] = f"{'Table' if kind == 'tbl' else 'Figure'} {chapter}.{counters[(kind, chapter)]}"

    def label(kind: str, src_name: str):
        def inner(m: re.Match) -> str:
            got = labels.get((kind, m.group(1)))
            if got is None:
                (warnings if args.draft else errors).append(f"{src_name}: reference to an unknown {'table' if kind == 'tbl' else 'figure'} id '{m.group(1)}'")
                return f"[[MISSING:{kind}:{m.group(1)}]]"
            return got
        return inner
    resolved_dir = args.out / "resolved"
    if resolved_dir.exists():
        shutil.rmtree(resolved_dir)
    resolved_dir.mkdir(parents=True)

    for src in sources:
        text = src.read_text()
        used, missing = 0, 0

        def number(m: re.Match) -> str:
            nonlocal used, missing
            key = m.group(1).strip()
            entry = numbers.get(key)
            if entry is None or "display" not in entry:
                missing += 1
                (warnings if args.draft else errors).append(f"{src.name}: unknown number key {{{{n:{key}}}}}")
                return f"[[MISSING:{key}]]"
            used += 1
            return str(entry["display"])

        # Checks on the source text (before the keys are replaced).
        for n, line in prose_lines(text):
            bare = FIG.sub(" ", TBL.sub(" ", LIT.sub(" ", NUM_KEY.sub(" ", line))))
            if EM_DASH in line:
                errors.append(f"{src.name}:{n}: em-dash")
            if re.match(r"\s*#{4,}\s", line):
                errors.append(f"{src.name}:{n}: heading of level 4 or deeper")
            if OPEN_MARKERS.search(bare):
                (warnings if args.draft else errors).append(f"{src.name}:{n}: open marker")
            for m in TYPED_RESULT.finditer(bare):
                warnings.append(f"{src.name}:{n}: typed number '{m.group(0)}' (use a key, or {{{{lit:...}}}} for a constant)")
            for p in patterns:
                if p["rx"].search(bare):
                    errors.append(f"{src.name}:{n}: banned claim {p['id']}: {p['reason']}")

        resolved = LIT.sub(lambda m: m.group(1), NUM_KEY.sub(number, text))
        resolved = FIG.sub(label("fig", src.name), TBL.sub(label("tbl", src.name), resolved))
        (resolved_dir / src.name).write_text(resolved)
        words = sum(len(line.split()) for _, line in prose_lines(resolved))
        rows.append((src.name, words, used, missing))

    report = ["# Build report\n", "| Source | Words | Number keys | Unknown keys |", "|---|---|---|---|"]
    report += [f"| {name} | {w} | {u} | {m} |" for name, w, u, m in rows]
    report.append(f"\nTotal words: {sum(r[1] for r in rows)}\n")
    report.append(f"## Errors ({len(errors)})\n")
    report += [f"- {e}" for e in errors] or ["- none"]
    report.append(f"\n## Warnings ({len(warnings)})\n")
    report += [f"- {w}" for w in warnings] or ["- none"]
    (args.out / "build_report.md").write_text("\n".join(report) + "\n")

    print(f"sources: {len(sources)}, words: {sum(r[1] for r in rows)}, number keys: {sum(r[2] for r in rows)}")
    print(f"errors: {len(errors)}, warnings: {len(warnings)}  (details: {args.out / 'build_report.md'})")
    if errors:
        sys.exit(1)
    if args.check:
        return

    if not shutil.which("pandoc"):
        sys.exit("pandoc is not installed")
    cmd = [
        "pandoc", *[str(resolved_dir / s.name) for s in sources],
        "--from", "markdown+pipe_tables+implicit_figures+link_attributes",
        "--number-sections", "--resource-path", f"{HERE}:{HERE / 'figures'}",
        "--metadata", "lang=en", "--metadata", "link-citations=true",
        "-o", str(args.out / "body.docx"),
    ]
    if (HERE / "refs.bib").exists():
        cmd += ["--citeproc", "--bibliography", str(HERE / "refs.bib"), "--csl", str(HERE / "templates" / "ieee.csl")]
    if (HERE / "templates" / "reference.docx").exists():
        cmd += ["--reference-doc", str(HERE / "templates" / "reference.docx")]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        sys.exit("pandoc failed:\n" + res.stderr)
    if res.stderr.strip():
        print("pandoc warnings: " + str(len(res.stderr.strip().splitlines())) + " (see build/pandoc_warnings.txt)")
        (args.out / "pandoc_warnings.txt").write_text(res.stderr)
    print(f"written: {args.out / 'body.docx'}")


if __name__ == "__main__":
    main()
