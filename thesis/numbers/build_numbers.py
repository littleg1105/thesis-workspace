"""Build thesis/numbers/numbers.json and numbers.md from the section modules.

Steps
  1. Find each module in sections/ (each *.py file whose name does not start
     with "_") at run time, import it by its path, and call its build().
  2. Merge the entries of all sections. A key that two sections give is an
     error: nothing is written and the exit code is 2.
  3. Write numbers.json (sorted keys, indent 1) and numbers.md (one table for
     each section). These two files have no time stamp, so two builds from the
     same data are byte-identical.
  4. Write build_info.json: build time, git commits of both repositories, the
     sections and their entry counts, and the SHA-256 of the two output files.

On screen the build prints only the number of entries for each section, never a value.

Exit code: 0 when each expected section built; 1 when a section is missing or
failed (the sections that work are still written); 2 for a duplicate key.

Usage (from the workspace root)
  coded_project/secreqgen/.venv/bin/python thesis/numbers/build_numbers.py
"""

from __future__ import annotations

import datetime as _dt
import hashlib
import importlib.util
import json
import platform
import subprocess
import sys
import traceback
from pathlib import Path

HERE = Path(__file__).resolve().parent
SECTIONS = HERE / "sections"
THESIS = HERE.parents[1]
REPOS = {"thesis_root": THESIS, "secreqgen": THESIS / "coded_project" / "secreqgen"}
EXPECTED = ["facts", "may_matrix", "study2", "story_check", "extras", "sensitivity"]  # sections the thesis needs
FIELDS = ("value", "unit", "display", "definition", "source", "status")
STATUSES = {"registered", "exploratory", "post_hoc", "sensitivity", "descriptive", "corrected", "fact"}
UNITS = {"fraction", "percentage points", "p", "count", "seconds", "tokens", "text", "d_z", "characters"}
SEAL = ("SEALED: do not open this file before the 60 review labels are locked "
        "(rule 1 of MASTER_PLAN_2026-11-14.md). It holds Study 2 results.")


def load_section(path: Path):
    spec = importlib.util.spec_from_file_location(f"thesis_numbers_section_{path.stem}", path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def git_info(repo: Path) -> dict:
    def run(*args):
        r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
        return r.stdout.strip() if r.returncode == 0 else None

    head = run("rev-parse", "HEAD")
    status = run("status", "--porcelain")
    return {
        "path": str(repo),
        "head": head,
        "uncommitted_paths": None if status is None else len([x for x in status.splitlines() if x.strip()]),
    }


def md_cell(x) -> str:
    return str(x).replace("|", "\\|").replace("\n", " ")


def main() -> int:
    problems: list[str] = []
    built: dict[str, dict] = {}
    found = sorted(p for p in SECTIONS.glob("*.py") if not p.name.startswith("_"))
    names = [p.stem for p in found]
    for exp in EXPECTED:
        if exp not in names:
            problems.append(f"section {exp}: file sections/{exp}.py is not there")

    for path in found:
        name = path.stem
        try:
            mod = load_section(path)
        except Exception as e:  # noqa: BLE001
            problems.append(f"section {name}: import failed ({type(e).__name__}: {str(e)[:200]})")
            continue
        if not callable(getattr(mod, "build", None)):
            if name in EXPECTED:
                problems.append(f"section {name}: no build() function")
            continue
        try:
            entries = mod.build()
        except Exception as e:  # noqa: BLE001
            tb = traceback.extract_tb(e.__traceback__)[-1]
            problems.append(f"section {name}: build() failed ({type(e).__name__}: {str(e)[:200]}; "
                            f"{Path(tb.filename).name} line {tb.lineno})")
            continue
        bad = [k for k, v in entries.items() if not isinstance(v, dict) or any(f not in v for f in FIELDS)]
        if bad:
            problems.append(f"section {name}: {len(bad)} entries lack a required field (first key: {bad[0]})")
            continue
        odd_status = sorted({v["status"] for v in entries.values()} - STATUSES)
        odd_unit = sorted({v["unit"] for v in entries.values()} - UNITS)
        if odd_status:
            problems.append(f"section {name}: unknown status {odd_status}")
        if odd_unit:
            print(f"note: section {name} uses units outside the README list: {odd_unit}")
        built[name] = entries

    merged: dict[str, dict] = {}
    owner: dict[str, str] = {}
    dups = []
    for name, entries in built.items():
        for k, v in entries.items():
            if k in merged:
                dups.append(f"{k} (sections {owner[k]} and {name})")
                continue
            merged[k] = v
            owner[k] = name
    for name in sorted(built):
        print(f"{name}: {len(built[name])} entries")
    if dups:
        print(f"ERROR: {len(dups)} duplicate keys; nothing written. First: {dups[0]}")
        return 2

    js = json.dumps(merged, sort_keys=True, indent=1, ensure_ascii=False, allow_nan=False) + "\n"
    (HERE / "numbers.json").write_text(js)

    md = [SEAL, "", "# Thesis numbers", "",
          "Made by `thesis/numbers/build_numbers.py` from the raw records. Do not edit by hand. "
          "In a chapter source write `{{n:KEY}}`; the build replaces it with the Display column.", ""]
    for exp in EXPECTED:
        if exp not in built:
            md += [f"Section `{exp}`: not built in this run (see the build output).", ""]
    for name in sorted(built):
        entries = built[name]
        md += [f"## Section {name} ({len(entries)} entries)", "",
               "| Key | Display | Unit | Status | Definition |", "|---|---|---|---|---|"]
        for k, v in entries.items():  # the order the section gives
            md.append(f"| `{k}` | {md_cell(v['display'])} | {v['unit']} | {v['status']} | {md_cell(v['definition'])} |")
        md.append("")
    md_text = "\n".join(md)
    (HERE / "numbers.md").write_text(md_text)

    info = {
        "built_at_utc": _dt.datetime.now(_dt.timezone.utc).replace(microsecond=0).isoformat(),
        "python": platform.python_version(),
        "git": {k: git_info(p) for k, p in REPOS.items()},
        "sections": {n: len(e) for n, e in sorted(built.items())},
        "problems": problems,
        "sha256": {
            "numbers.json": hashlib.sha256(js.encode()).hexdigest(),
            "numbers.md": hashlib.sha256(md_text.encode()).hexdigest(),
        },
    }
    (HERE / "build_info.json").write_text(json.dumps(info, indent=1, sort_keys=True) + "\n")

    print(f"total: {len(merged)} entries")
    if problems:
        for p in problems:
            print("PROBLEM: " + p)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
