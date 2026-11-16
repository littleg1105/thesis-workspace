#!/usr/bin/python3
"""Build the blind batches for the exploratory error check of Study 2b (16 November 2026).

Standard library only. Python 3.9 or later. The result is the same on each run (seed 20261116).

What the script does
    It reads the 330 generations of Study 2b and the review sheet of Study 2 (read only).
    For each of the 15 stories it takes 30 requirements of Study 2b at random and adds all
    review items of that story (the calibration items). It writes one batch for each story
    with neutral item ids, one evidence file for each story, and a private key.

What the script never does
    It writes nothing below the thesis folder. It calls no model. It runs no project script.
    It does not open the key folder of the review, the first review folder, the threat study
    or the threat prompts.

The sample for each story (sampling unit: one requirement, never two times)
    N1  12   6 for each model, 2 from each of the runs 1, 2 and 3
    N0   6   3 for each model, 1 from each run
    B2   6   3 for each model
    A2   3   story at an even position: 2 gemma + 1 qwen; at an odd position: 1 gemma + 2 qwen
    I0   3   story at an even position: 1 gemma + 2 qwen; at an odd position: 2 gemma + 1 qwen;
             the 3 requirements come from 3 different runs
    Position = index of the story in the sorted list of the 15 story ids, counted from 0.
    If a cell has too few requirements: first the other runs of the same arm and model, then
    the other model. Each such case goes into "deviations".
    Totals: N1 180, N0 90, B2 90, A2 45, I0 45, review items 60, all 510.

The text of an item
    A requirement of Study 2b gets the text form of a review item: fmt_requirement(req, md=False),
    copied without change from scripts/build_study2_review_sheet_v2.py. It shows only the title,
    the description, the rationale, the acceptance criteria and the implementation notes.
    A review item keeps its "text" from sheet.json as it is.

Outputs (all below OUT)
    batches/<story_id>.json   {"story_id", "project", "n_items", "items": [{"qid", "text"}]}
    evidence/<story_id>.md    two folder paths, the story block, the evidence, the source files
    private/key.json          qid -> source, story, project, arm, model, run, index, review item
    private/design.json       seed, counts for each story, arm and model, hashes, checks

Usage: /usr/bin/python3 build_batches.py
"""

from __future__ import annotations

import hashlib
import inspect
import json
import random
import re
import sys
from collections import Counter
from pathlib import Path

SEED = 20261116

THESIS = Path("/Users/georgeg/Documents/Uni Docs/Thesis")
RTC = THESIS / "coded_project" / "real_test_cases"
S2B = RTC / "study2b"
STUDY2 = RTC / "study2"
SHEET = STUDY2 / "review_v2" / "sheet.json"
REPOS = RTC / "repos"
SCRIPTS = THESIS / "coded_project" / "secreqgen" / "scripts"
RUN_STUDY2 = SCRIPTS / "run_study2.py"
SHEET_BUILDER = SCRIPTS / "build_study2_review_sheet_v2.py"
OUT = Path(
    "/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/"
    "27344948-045a-4aa9-b434-27da2b8542da/scratchpad/research/s2b_check"
)

# Folders that this script must never open.
FORBIDDEN = (
    STUDY2 / "review_v2" / "key_do_not_open",
    STUDY2 / "review",
    RTC / "study2_threat",
    THESIS / "coded_project" / "secreqgen" / "data" / "threat_prompts",
)

ARMS = ("N1", "N0", "B2", "A2", "I0")
RUNS = (1, 2, 3)
TOTALS = {"N1": 180, "N0": 90, "B2": 90, "A2": 45, "I0": 45, "review": 60, "all": 510}
N_STORIES = 15
N_S2B_PER_STORY = 30
PER_STORY_ARM = {"N1": 12, "N0": 6, "B2": 6, "A2": 3, "I0": 3}

# Strings that must not be in a batch as a field or as metadata. The search ignores case.
NEEDLES = ("source_references", "asvs_category", 'priority"', '"arm"', '"model"', "gemma", "qwen")
ARM_WORD = re.compile(r"\b(?:N1|N0|B2|A2|I0)\b")
ITEM_FORM = re.compile(
    r"\A\*\*Title\.\*\* [^\n]*\n\n\*\*Description\.\*\* [^\n]*\n\n\*\*Rationale\.\*\* [^\n]*\n\n"
    r"\*\*Acceptance criteria\.\*\*\n(?:- [^\n]*\n)+\n\*\*Implementation notes\.\*\* [^\n]*\n\Z"
)
BEGIN = "===== BEGIN SOURCE FILE:"
END = "===== END SOURCE FILE:"


# ---------------------------------------------------------------------------------------------
# Copied without change from scripts/build_study2_review_sheet_v2.py (clean, md_safe,
# fmt_requirement). The script checks at run time that the three functions are still equal to
# the text of that file. The sheet builder calls fmt_requirement(requirement, md=False) for
# sheet.json, and this script does the same.
# ---------------------------------------------------------------------------------------------
def clean(value) -> str:
    return " ".join(str(value or "").split())


def md_safe(text: str) -> str:
    """Escape "<", "*", "$", "![" and a free "_" outside code spans, so that a Markdown viewer shows
    them. An underscore inside a word (CAS_UID_KEY) needs no escape."""
    out = []
    for part in re.split(r"(`[^`\n]*`)", text):
        if len(part) > 1 and part.startswith("`") and part.endswith("`"):
            out.append(part)
        else:
            part = part.replace("<", "\\<").replace("*", "\\*").replace("$", "\\$").replace("![", "!\\[")
            out.append(re.sub(r"(?<![A-Za-z0-9])_|_(?![A-Za-z0-9])", r"\\_", part))
    return "".join(out)


def fmt_requirement(req: dict, md: bool) -> str:
    """Only the fields in SHOWN_FIELDS. No source references, no category, no priority, no id."""
    safe = md_safe if md else (lambda s: s)
    crit = [safe(clean(a)) for a in (req.get("acceptance_criteria") or []) if clean(a)]
    ac = "\n".join(f"- {a}" for a in crit) or "- (none)"
    return (
        f"**Title.** {safe(clean(req.get('title')))}\n\n"
        f"**Description.** {safe(clean(req.get('description')))}\n\n"
        f"**Rationale.** {safe(clean(req.get('rationale')))}\n\n"
        f"**Acceptance criteria.**\n{ac}\n\n"
        f"**Implementation notes.** {safe(clean(req.get('implementation_notes'))) or '(none)'}\n"
    )


# ---------------------------------------------------------------------------------------------
# File access: read only inside the thesis folder, write only below OUT
# ---------------------------------------------------------------------------------------------
def guard_in(path: Path) -> Path:
    s = str(path)
    for f in FORBIDDEN:
        if s == str(f) or s.startswith(str(f) + "/"):
            raise SystemExit(f"refused: this script must not open {s}")
    return path


def guard_out(path: Path) -> Path:
    if not str(path).startswith(str(OUT) + "/"):
        raise SystemExit(f"refused: {path} is outside the output folder")
    return path


def read_text(path: Path) -> str:
    with open(guard_in(path), "r", encoding="utf-8", newline="") as fh:
        return fh.read()


def write_text(path: Path, text: str) -> None:
    guard_out(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)


def dump_json(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, indent=1) + "\n"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(guard_in(path), "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


# ---------------------------------------------------------------------------------------------
# Inputs
# ---------------------------------------------------------------------------------------------
def load_records():
    """The records of Study 2b. Rule of the project analyzers: keep the last line for each
    (story_id, arm, run, model), then leave out a record that has an error."""
    files = sorted(S2B.glob("*/*/records.jsonl"))
    latest = {}
    n_lines = 0
    for path in files:
        project = path.parent.parent.name
        with open(guard_in(path), "r", encoding="utf-8") as fh:
            for line in fh:
                if not line.strip():
                    continue
                n_lines += 1
                rec = json.loads(line)
                if rec["project"] != project:
                    raise SystemExit(f"{path}: a record of another project ({rec['project']})")
                latest[(rec["story_id"], rec["arm"], rec["run"], rec["model"])] = {
                    "story_id": rec["story_id"], "project": rec["project"], "model": rec["model"],
                    "arm": rec["arm"], "run": rec["run"], "error": rec.get("error"),
                    "requirements": rec.get("requirements") or [],
                }
    kept = {k: r for k, r in latest.items() if not r["error"]}
    return files, n_lines, latest, kept


def load_sheet():
    sheet = json.loads(read_text(SHEET))
    return {s["story_id"]: s for s in sheet["stories"]}, len(sheet["stories"])


def load_folders(projects):
    """The documentation folder and the repository folder of each product.

    run_study2.py reads the dataset of a project from study2/<project>/stories.json and uses
    REAL_TEST_CASES / dataset["docs_dir"] as the documentation folder. The same dataset names the
    repository folder ("repo_dir", below real_test_cases/repos/)."""
    src = read_text(RUN_STUDY2)
    anchors = ('STUDY2 / project / "stories.json"', 'REAL_TEST_CASES / dataset["docs_dir"]')
    anchors_ok = all(a in src for a in anchors)
    folders = {}
    for project in projects:
        dataset_path = STUDY2 / project / "stories.json"
        dataset = json.loads(read_text(dataset_path))
        folders[project] = {
            "documentation": RTC / dataset["docs_dir"],
            "repository": REPOS / dataset["repo_dir"],
            "dataset": dataset_path,
            "dataset_sha256": sha256_file(dataset_path),
        }
    return folders, anchors_ok


# ---------------------------------------------------------------------------------------------
# The sample
# ---------------------------------------------------------------------------------------------
def plan_for(pos: int, gem: str, qwe: str, rng: random.Random):
    """The cells of one story in a fixed order: (arm, model, run, quota).
    run None means: each run that this arm and model have for the story (A2 and B2 have one run)."""
    plan = []
    for m in (gem, qwe):
        for run in RUNS:
            plan.append(("N1", m, run, 2))
    for m in (gem, qwe):
        for run in RUNS:
            plan.append(("N0", m, run, 1))
    for m in (gem, qwe):
        plan.append(("B2", m, None, 3))
    even = pos % 2 == 0
    a2 = {gem: 2, qwe: 1} if even else {gem: 1, qwe: 2}
    i0 = {gem: 1, qwe: 2} if even else {gem: 2, qwe: 1}
    for m in (gem, qwe):
        plan.append(("A2", m, None, a2[m]))
    runs = list(RUNS)
    rng.shuffle(runs)  # the 3 requirements of I0 come from 3 different runs
    slots = [gem] * i0[gem] + [qwe] * i0[qwe]
    for m, run in zip(slots, runs):
        plan.append(("I0", m, run, 1))
    return plan


def draw(rng: random.Random, pools: dict, taken: set, arm: str, model: str, run, k: int, sid: str, deviations: list):
    """Take k requirements of one cell at random, none of them two times.

    pools: {(arm, model, run): number of requirements} of one story.
    A unit is (arm, model, run, index of the requirement in its record).
    If the cell is short: the other runs of the same arm and model, then the other model."""

    def runs_of(m):
        return sorted(r for (a, mm, r) in pools if a == arm and mm == m)

    def free(m, runs):
        return [(arm, m, r, i) for r in runs for i in range(pools.get((arm, m, r), 0)) if (arm, m, r, i) not in taken]

    own_runs = runs_of(model) if run is None else [run]
    cand = free(model, own_runs)
    picked = rng.sample(cand, min(k, len(cand)))
    missing = k - len(picked)
    if missing:
        have = len(picked)
        cand2 = free(model, [r for r in runs_of(model) if r not in own_runs])
        got2 = rng.sample(cand2, min(missing, len(cand2)))
        missing -= len(got2)
        got3 = []
        if missing:
            cand3 = []
            for m in sorted({mm for (a, mm, r) in pools if a == arm and mm != model}):
                cand3.extend(free(m, runs_of(m)))
            got3 = rng.sample(cand3, min(missing, len(cand3)))
            missing -= len(got3)
        picked = picked + got2 + got3
        where = "each run" if run is None else f"run {run}"
        deviations.append(
            f"{sid} {arm} {model} {where}: the cell had {have} free requirements for a quota of {k}; "
            f"{len(got2)} came from the other runs of the same arm and model and {len(got3)} from the other model"
            + (f"; {missing} are still missing" if missing else "")
        )
    taken.update(picked)
    return picked


# ---------------------------------------------------------------------------------------------
# The evidence file of one story
# ---------------------------------------------------------------------------------------------
def evidence_md(story: dict, docs_dir: Path, repo_dir: Path) -> str:
    """Header with the two folders, then story_block, evidence and the source files from sheet.json.
    No review item and no table of the names of an item."""
    out = [
        f"# Evidence for story {story['story_id']}\n\n",
        f"- Product: {story['project']}\n",
        f"- Documentation folder of the product: `{docs_dir}`\n",
        f"- Repository folder of the product: `{repo_dir}`\n\n",
        "## 1. Story block\n\n",
        story["story_block"],
        "\n## 2. Evidence\n\n",
        story["evidence"],
        "\n## 3. Source files (name and full text)\n\n",
    ]
    for f in story["source_files"]:
        out.append(f"### Source file: {f['name']}\n\n")
        out.append(f"{BEGIN} {f['name']} =====\n")
        out.append(f["text"])
        if not f["text"].endswith("\n"):
            out.append("\n")
        out.append(f"{END} {f['name']} =====\n\n")
    return "".join(out)


# ---------------------------------------------------------------------------------------------
# Checks on the files on disk
# ---------------------------------------------------------------------------------------------
def scan_batch(path: Path, sid: str, project: str):
    """Fields, ids, text form and leak words of one batch file.
    Returns (data, problems, hits in an item text, arm labels in an item text)."""
    raw = read_text(path)
    data = json.loads(raw)
    problems, text_hits, arm_hits = [], [], []
    if list(data) != ["story_id", "project", "n_items", "items"]:
        problems.append(f"{path.name}: the fields are {list(data)}")
    if data.get("story_id") != sid or data.get("project") != project:
        problems.append(f"{path.name}: wrong story_id or project")
    items = data.get("items") or []
    if data.get("n_items") != len(items):
        problems.append(f"{path.name}: n_items is not the number of items")
    for n, it in enumerate(items, start=1):
        if list(it) != ["qid", "text"]:
            problems.append(f"{path.name}: item {n} has the fields {list(it)}")
        if it.get("qid") != f"{sid}-q{n:02d}":
            problems.append(f"{path.name}: item {n} has the id {it.get('qid')!r}")
        if not isinstance(it.get("text"), str) or not ITEM_FORM.match(it["text"]):
            problems.append(f"{path.name}: item {n} does not have the text form of a review item")
    texts = [it["text"] for it in items if isinstance(it.get("text"), str)]
    # The skeleton is the batch without the item texts: field names, ids, story, project.
    skeleton = json.dumps(
        {k: ([{kk: ("" if kk == "text" else vv) for kk, vv in it.items()} for it in v] if k == "items" else v)
         for k, v in data.items()},
        ensure_ascii=False,
    ).lower()
    raw_low = raw.lower()
    for needle in NEEDLES:
        in_skeleton = skeleton.count(needle)
        in_text = sum(t.lower().count(needle) for t in texts)
        in_raw = raw_low.count(needle)
        if in_skeleton:
            problems.append(f"{path.name}: {needle!r} is a field or metadata ({in_skeleton} times)")
        if in_raw > in_skeleton + in_text:
            problems.append(f"{path.name}: {needle!r} is in the file outside an item text")
        if in_text:
            qids = [it["qid"] for it in items if needle in str(it.get("text", "")).lower()]
            text_hits.append(f"{needle!r} in the text of {', '.join(qids)}")
    for it in items:
        found = sorted(set(ARM_WORD.findall(str(it.get("text", "")))))
        if found:
            arm_hits.append(f"{it.get('qid')}: {', '.join(found)}")
    for needle in NEEDLES:
        if needle in path.name.lower():
            problems.append(f"{path.name}: {needle!r} is in the file name")
    return data, problems, text_hits, arm_hits


def scan_evidence(path: Path, story: dict, docs_dir: Path, repo_dir: Path, batch_items: list):
    text = read_text(path)
    problems = []
    head = text.split("## 1. Story block", 1)[0]
    if f"`{docs_dir}`" not in head or f"`{repo_dir}`" not in head:
        problems.append(f"{path.name}: the header does not have the two folder paths")
    if story["story_block"] not in text:
        problems.append(f"{path.name}: story_block is missing or changed")
    if story["evidence"] not in text:
        problems.append(f"{path.name}: evidence is missing or changed")
    if not (text.find("## 1. Story block") < text.find("## 2. Evidence") < text.find("## 3. Source files")):
        problems.append(f"{path.name}: the order of the parts is wrong")
    for f in story["source_files"]:
        begin = f"{BEGIN} {f['name']} =====\n"
        end = f"{END} {f['name']} =====\n"
        a, b = text.find(begin), text.find(end)
        body = text[a + len(begin):b] if a >= 0 and b >= 0 else None
        if body is None or body.rstrip("\n") != f["text"].rstrip("\n") or f["text"] not in text:
            problems.append(f"{path.name}: the source file {f['name']} is missing or changed")
    for it in story["items"]:
        if it["text"] in text:
            problems.append(f"{path.name}: holds the text of a review item")
        if it.get("names_table") and it["names_table"] in text:
            problems.append(f"{path.name}: holds the names table of a review item")
    for it in batch_items:
        if it["text"].split("\n", 1)[0] in text:
            problems.append(f"{path.name}: holds the title line of a batch item")
        if it["qid"] in text:
            problems.append(f"{path.name}: holds an item id")
    for marker in ("**Title.**", "**Implementation notes.**", "| Name | Kind |"):
        if marker in text:
            problems.append(f"{path.name}: holds {marker!r}")
    low = text.lower()
    words = {w: low.count(w) for w in ("gemma", "qwen") if w in low}
    arm_words = sorted(set(ARM_WORD.findall(text)))
    return problems, words, arm_words


def nested_count(rows, *fields):
    """Counts as nested dicts with text keys in a sorted order (for design.json)."""
    out = {}
    for row in rows:
        node = out
        for f in fields[:-1]:
            node = node.setdefault(str(row[f]), {})
        last = str(row[fields[-1]])
        node[last] = node.get(last, 0) + 1

    def order(node):
        return {k: order(v) if isinstance(v, dict) else v for k, v in sorted(node.items())}

    return order(out)


# ---------------------------------------------------------------------------------------------
def main() -> int:
    checks, deviations, notes = [], [], []

    def check(name: str, ok: bool, detail: str = "") -> bool:
        checks.append({"check": name, "ok": bool(ok), "detail": detail})
        print(("PASS  " if ok else "FAIL  ") + name + (": " + detail if detail else ""))
        return bool(ok)

    # ---- the copied text function ---------------------------------------------------------
    builder_src = read_text(SHEET_BUILDER)
    same = all(inspect.getsource(fn) in builder_src for fn in (clean, md_safe, fmt_requirement))
    check("the text function is equal to the one in build_study2_review_sheet_v2.py", same,
          "clean, md_safe and fmt_requirement; the builder calls fmt_requirement(requirement, md=False) for sheet.json: "
          + str('fmt_requirement(r["requirement"], md=False)' in builder_src))

    # ---- inputs ---------------------------------------------------------------------------
    stories, n_sheet_stories = load_sheet()
    story_ids = sorted(stories)
    review_ids = [it["item"] for sid in story_ids for it in stories[sid]["items"]]
    check("sheet.json has 15 stories and 60 review items, each with its own id",
          n_sheet_stories == N_STORIES and len(stories) == N_STORIES and len(review_ids) == TOTALS["review"]
          and len(set(review_ids)) == len(review_ids),
          f"{len(stories)} stories, {len(review_ids)} items")
    bad_form = [it["item"] for sid in story_ids for it in stories[sid]["items"] if not ITEM_FORM.match(it["text"])]
    check("each review item has the text form of fmt_requirement", not bad_form, f"{len(bad_form)} differ")

    files, n_lines, latest, kept = load_records()
    n_error = len(latest) - len(kept)
    population = [
        {"story_id": sid, "arm": arm, "run": run, "model": model, "project": rec["project"]}
        for (sid, arm, run, model), rec in sorted(kept.items()) for _ in rec["requirements"]
    ]
    check("Study 2b input: 6 files, 330 lines, 1,741 requirements",
          len(files) == 6 and n_lines == 330 and len(population) == 1741,
          f"{len(files)} files, {n_lines} lines, {len(latest)} records after 'last line', {n_error} left out for an error, "
          f"{len(kept)} kept, {len(population)} requirements")
    if n_error:
        deviations.append(f"{n_error} records of Study 2b have an error and are left out")
    models = sorted({k[3] for k in kept})
    gem = [m for m in models if "gemma" in m.lower()]
    qwe = [m for m in models if "qwen" in m.lower()]
    if not check("two models: one gemma, one qwen", len(models) == 2 and len(gem) == 1 and len(qwe) == 1, ", ".join(models)):
        return finish(checks, deviations, notes, None)
    gem, qwe = gem[0], qwe[0]
    arms_found = sorted({k[1] for k in kept})
    check("the arms are N1, N0, B2, A2, I0", arms_found == sorted(ARMS), ", ".join(arms_found))
    record_story = {k[0]: r["project"] for k, r in kept.items()}
    check("the stories of Study 2b are the 15 stories of the sheet, with the same project",
          sorted(record_story) == story_ids and all(record_story[s] == stories[s]["project"] for s in story_ids))

    projects = sorted({stories[s]["project"] for s in story_ids})
    folders, anchors_ok = load_folders(projects)
    check("run_study2.py takes the documentation folder from the dataset (docs_dir of study2/<project>/stories.json)", anchors_ok)
    check("the documentation folder and the repository folder of each product exist",
          all(folders[p]["documentation"].is_dir() and folders[p]["repository"].is_dir() for p in projects),
          "; ".join(f"{p}: {folders[p]['documentation'].relative_to(RTC)} | {folders[p]['repository'].relative_to(RTC)}" for p in projects))
    check("each repository folder is below real_test_cases/repos/ and is a git repository",
          all(folders[p]["repository"].parent == REPOS and (folders[p]["repository"] / ".git").exists() for p in projects))
    manifest_hashes = []
    for path in files:
        mpath = path.parent / "manifest_s2b.json"
        manifest_hashes.append(json.loads(read_text(mpath)).get("dataset_sha256") == folders[path.parent.parent.name]["dataset_sha256"])
    check("the dataset of each Study 2b cell is the dataset file that gives the folders (SHA-256 of the manifest)",
          len(manifest_hashes) == 6 and all(manifest_hashes), f"{sum(manifest_hashes)} of {len(manifest_hashes)} manifests")
    src_missing, src_changed, n_src = [], [], 0
    for sid in story_ids:
        for f in stories[sid]["source_files"]:
            n_src += 1
            p = folders[stories[sid]["project"]]["documentation"] / f["name"]
            if not p.is_file():
                src_missing.append(f"{sid}: {f['name']}")
            else:
                with open(guard_in(p), "r", encoding="utf-8", errors="replace") as fh:
                    if "\n".join(fh.read().splitlines()) != f["text"]:
                        src_changed.append(f"{sid}: {f['name']}")
    check("each source file of the sheet is in the documentation folder with the same text",
          not src_missing and not src_changed,
          f"{n_src} files; missing: {src_missing or 'none'}; changed: {src_changed or 'none'}")

    # ---- the sample -----------------------------------------------------------------------
    rng = random.Random(SEED)
    key, batches, positions = {}, {}, {}
    for pos, sid in enumerate(story_ids):
        story = stories[sid]
        project = story["project"]
        positions[sid] = pos
        pools = {(arm, model, run): len(rec["requirements"]) for (s, arm, run, model), rec in kept.items() if s == sid}
        taken, units = set(), []
        for arm, model, run, k in plan_for(pos, gem, qwe, rng):
            units.extend(draw(rng, pools, taken, arm, model, run, k, sid, deviations))
        entries = []
        for arm, model, run, idx in units:
            req = kept[(sid, arm, run, model)]["requirements"][idx]
            entries.append((fmt_requirement(req, md=False), {
                "source": "s2b", "story_id": sid, "project": project, "arm": arm, "model": model,
                "run": run, "requirement_index": idx, "review_item": None,
            }))
        for it in story["items"]:
            entries.append((it["text"], {
                "source": "review", "story_id": sid, "project": project, "arm": None, "model": None,
                "run": None, "requirement_index": None, "review_item": it["item"],
            }))
        rng.shuffle(entries)
        items = []
        for n, (text, meta) in enumerate(entries, start=1):
            qid = f"{sid}-q{n:02d}"
            items.append({"qid": qid, "text": text})
            key[qid] = meta
        batches[sid] = {"story_id": sid, "project": project, "n_items": len(items), "items": items}

    # ---- write ----------------------------------------------------------------------------
    for sid in story_ids:
        write_text(OUT / "batches" / f"{sid}.json", dump_json(batches[sid]))
        f = folders[stories[sid]["project"]]
        write_text(OUT / "evidence" / f"{sid}.md", evidence_md(stories[sid], f["documentation"], f["repository"]))
    write_text(OUT / "private" / "key.json", dump_json(key))
    del key, batches  # the checks below read the files on disk

    # ---- checks on the files on disk ------------------------------------------------------
    batch_files = sorted(p.name for p in (OUT / "batches").iterdir())
    check("15 batch files, one for each story", batch_files == [f"{s}.json" for s in story_ids], f"{len(batch_files)} files")
    evidence_files = sorted(p.name for p in (OUT / "evidence").iterdir())
    check("15 evidence files, one for each story", evidence_files == [f"{s}.md" for s in story_ids], f"{len(evidence_files)} files")

    disk_key = json.loads(read_text(OUT / "private" / "key.json"))
    disk, leak_problems, text_hits, arm_hits = {}, [], [], []
    for sid in story_ids:
        path = OUT / "batches" / f"{sid}.json"
        if not path.is_file():
            leak_problems.append(f"{path.name}: missing")
            continue
        data, problems, hits, arms_in_text = scan_batch(path, sid, stories[sid]["project"])
        disk[sid] = data
        leak_problems += problems
        text_hits += hits
        arm_hits += arms_in_text
    all_items = [(sid, it) for sid in story_ids for it in disk.get(sid, {}).get("items", [])]
    qids = [it["qid"] for _, it in all_items]
    check("each qid is unique", len(qids) == len(set(qids)) == TOTALS["all"], f"{len(qids)} ids, {len(set(qids))} different")
    check("the key has one entry for each qid, with the 8 fields",
          sorted(disk_key) == sorted(qids)
          and all(list(v) == ["source", "story_id", "project", "arm", "model", "run", "requirement_index", "review_item"] for v in disk_key.values()),
          f"{len(disk_key)} entries")
    check("no batch file holds source_references, asvs_category, priority\", \"arm\", \"model\", gemma or qwen as a field or metadata; "
          "the fields are story_id, project, n_items, items (qid, text); each text has the form of a review item",
          not leak_problems, "; ".join(leak_problems[:8]) or "0 problems in 15 files")
    if text_hits:
        notes.append("A requirement text itself uses a word of the leak list (permitted): " + "; ".join(text_hits))
    print("INFO  words of the leak list inside a requirement text: " + ("; ".join(text_hits) or "none"))
    if arm_hits:
        notes.append("An item text holds a word that is equal to an arm label (written by the generator): " + "; ".join(arm_hits))
    print("INFO  arm labels (N1, N0, B2, A2, I0) as a word inside an item text: " + ("; ".join(arm_hits) or "none"))

    # Each text equals its source, found again through the key.
    wrong_text, units_seen, reviews_seen = [], [], []
    for sid, it in all_items:
        k = disk_key.get(it["qid"])
        if k is None or k["story_id"] != sid or k["project"] != stories[sid]["project"]:
            wrong_text.append(it["qid"])
        elif k["source"] == "s2b":
            rec = kept.get((sid, k["arm"], k["run"], k["model"]))
            ok = (rec is not None and isinstance(k["requirement_index"], int) and 0 <= k["requirement_index"] < len(rec["requirements"])
                  and fmt_requirement(rec["requirements"][k["requirement_index"]], md=False) == it["text"] and k["review_item"] is None)
            units_seen.append((sid, k["arm"], k["model"], k["run"], k["requirement_index"]))
            if not ok:
                wrong_text.append(it["qid"])
        elif k["source"] == "review":
            src = {x["item"]: x["text"] for x in stories[sid]["items"]}
            ok = src.get(k["review_item"]) == it["text"] and k["arm"] is None and k["model"] is None and k["run"] is None and k["requirement_index"] is None
            reviews_seen.append(k["review_item"])
            if not ok:
                wrong_text.append(it["qid"])
        else:
            wrong_text.append(it["qid"])
    check("each item text is equal to its source (Study 2b record through fmt_requirement, or the review item text as it is)",
          not wrong_text, f"{len(wrong_text)} differ")
    check("no requirement two times", len(set(units_seen)) == len(units_seen) and len(set(reviews_seen)) == len(reviews_seen),
          f"{len(set(units_seen))} different requirements of Study 2b, {len(set(reviews_seen))} different review items")
    same_text = []
    for sid in story_ids:
        c = Counter(it["text"] for it in disk.get(sid, {}).get("items", []))
        same_text += [f"{sid}: {n} items with one text" for t, n in sorted(c.items()) if n > 1]
    print("INFO  two different requirements with the same text in one batch: " + ("; ".join(same_text) or "none"))
    if same_text:
        notes.append("Different requirements with the same text in one batch: " + "; ".join(same_text))

    rows = [dict(v, qid=q) for q, v in sorted(disk_key.items())]
    s2b_rows = [r for r in rows if r["source"] == "s2b"]
    by_arm = Counter(r["arm"] for r in s2b_rows)
    got = {a: by_arm.get(a, 0) for a in ARMS}
    got["review"] = sum(1 for r in rows if r["source"] == "review")
    got["all"] = len(rows)
    totals_line = (f"N1 {got['N1']}, N0 {got['N0']}, B2 {got['B2']}, A2 {got['A2']}, I0 {got['I0']}, "
                   f"review items {got['review']}, all {got['all']}")
    check("totals: N1 180, N0 90, B2 90, A2 45, I0 45, review items 60, all 510", got == TOTALS, totals_line)

    design_problems = []
    for pos, sid in enumerate(story_ids):
        mine = [r for r in s2b_rows if r["story_id"] == sid]
        rev = sorted(r["review_item"] for r in rows if r["story_id"] == sid and r["source"] == "review")
        if rev != sorted(x["item"] for x in stories[sid]["items"]):
            design_problems.append(f"{sid}: the review items are not all the review items of the story")
        if len(mine) != N_S2B_PER_STORY or disk.get(sid, {}).get("n_items") != N_S2B_PER_STORY + len(rev):
            design_problems.append(f"{sid}: {len(mine)} Study 2b items")
        arm_n = Counter(r["arm"] for r in mine)
        if {a: arm_n.get(a, 0) for a in ARMS} != PER_STORY_ARM:
            design_problems.append(f"{sid}: arms {dict(arm_n)}")
        if any(d.startswith(sid + " ") for d in deviations):
            continue  # a reported fallback changes the cells of this story
        cell = Counter((r["arm"], r["model"], r["run"]) for r in mine)
        am = Counter((r["arm"], r["model"]) for r in mine)
        even = pos % 2 == 0
        want = {("N1", gem): 6, ("N1", qwe): 6, ("N0", gem): 3, ("N0", qwe): 3, ("B2", gem): 3, ("B2", qwe): 3,
                ("A2", gem): 2 if even else 1, ("A2", qwe): 1 if even else 2,
                ("I0", gem): 1 if even else 2, ("I0", qwe): 2 if even else 1}
        if dict(am) != want:
            design_problems.append(f"{sid}: arm and model counts")
        if any(cell.get(("N1", m, r), 0) != 2 or cell.get(("N0", m, r), 0) != 1 for m in (gem, qwe) for r in RUNS):
            design_problems.append(f"{sid}: N1 or N0 is not even over the runs")
        if sorted(r["run"] for r in mine if r["arm"] == "I0") != list(RUNS):
            design_problems.append(f"{sid}: the I0 requirements are not from 3 different runs")
    check("each story: 30 requirements of Study 2b in the cells of the design, plus all its review items",
          not design_problems, "; ".join(design_problems[:8]) or f"{len(story_ids)} stories")

    evidence_problems, evidence_words, evidence_arm_words = [], [], []
    for sid in story_ids:
        path = OUT / "evidence" / f"{sid}.md"
        f = folders[stories[sid]["project"]]
        if not path.is_file():
            evidence_problems.append(f"{path.name}: missing")
            continue
        problems, words, arm_words = scan_evidence(path, stories[sid], f["documentation"], f["repository"], disk.get(sid, {}).get("items", []))
        evidence_problems += problems
        if words:
            evidence_words.append(f"{sid}: {words}")
        if arm_words:
            evidence_arm_words.append(f"{sid}: {', '.join(arm_words)}")
    check("each evidence file: header with the two folders, then story_block, evidence and each source file as in sheet.json; "
          "no review item, no names table of an item, no item id",
          not evidence_problems, "; ".join(evidence_problems[:8]) or "0 problems in 15 files")
    print("INFO  gemma or qwen in an evidence file: " + ("; ".join(evidence_words) or "none"))
    print("INFO  arm labels (N1, N0, B2, A2, I0) as a word in an evidence file: " + ("; ".join(evidence_arm_words) or "none"))
    if evidence_words:
        notes.append("An evidence file holds the word gemma or qwen (text of sheet.json): " + "; ".join(evidence_words))
    if evidence_arm_words:
        notes.append("An evidence file holds a word that is equal to an arm label (text of sheet.json): " + "; ".join(evidence_arm_words))
    notes.append(
        "Part B of each evidence text (\"Other code-like names in the requirements\") comes from sheet.json as it is. "
        "The sheet builder made that table from the review items of the story only. It holds no name that only a "
        "Study 2b item uses."
    )

    # ---- design.json ----------------------------------------------------------------------
    by_story = {}
    for pos, sid in enumerate(story_ids):
        mine = [r for r in s2b_rows if r["story_id"] == sid]
        rev = [r["review_item"] for r in rows if r["story_id"] == sid and r["source"] == "review"]
        by_story[sid] = {
            "project": stories[sid]["project"], "position": pos, "position_is_even": pos % 2 == 0,
            "n_items": len(mine) + len(rev), "n_s2b": len(mine), "n_review": len(rev), "review_items": sorted(rev),
            "by_arm": {a: sum(1 for r in mine if r["arm"] == a) for a in ARMS},
            "by_model": nested_count(mine, "model"),
            "by_arm_and_model": nested_count(mine, "arm", "model"),
            "by_arm_model_run": nested_count(mine, "arm", "model", "run"),
        }
    outputs = [OUT / "private" / "key.json"]
    outputs += [OUT / "batches" / f"{s}.json" for s in story_ids] + [OUT / "evidence" / f"{s}.md" for s in story_ids]
    inputs = list(files) + [p.parent / "manifest_s2b.json" for p in files] + [SHEET, RUN_STUDY2, SHEET_BUILDER]
    inputs += [folders[p]["dataset"] for p in projects]
    ok = all(c["ok"] for c in checks)
    design = {
        "purpose": "Blind batches for the exploratory error check of Study 2b. No file of the study and no label is changed.",
        "seed": SEED,
        "random_generator": "random.Random(20261116), one stream. Stories in the sorted order of their ids. For each story: "
                            "the order of the I0 runs, then the cells (N1, N0, B2, A2, I0; gemma before qwen; run 1, 2, 3), "
                            "then the shuffle of the items.",
        "position_rule": "Position = index of the story in the sorted list of the 15 story ids, counted from 0. "
                         "Even position: A2 = 2 gemma + 1 qwen, I0 = 1 gemma + 2 qwen. Odd position: the reverse.",
        "requirement_index": "Index of the requirement in the list 'requirements' of its record, counted from 0.",
        "record_rule": "The last line for each (story_id, arm, run, model). A record with an error is left out.",
        "text_form": "fmt_requirement(req, md=False) of build_study2_review_sheet_v2.py: title, description, rationale, "
                     "acceptance criteria, implementation notes. A review item keeps its text from sheet.json.",
        "models": {"gemma": gem, "qwen": qwe},
        "plan_for_each_story": {"N1": "12: 6 for each model, 2 from each run", "N0": "6: 3 for each model, 1 from each run",
                                "B2": "6: 3 for each model", "A2": "3: 2 + 1 by the position rule",
                                "I0": "3: 1 + 2 by the position rule, from 3 different runs",
                                "review": "all review items of the story (1 to 5)"},
        "population": {
            "record_lines": n_lines, "records_kept": len(kept), "records_left_out_for_an_error": n_error,
            "requirements": len(population),
            "requirements_by_arm": {a: sum(1 for r in population if r["arm"] == a) for a in ARMS},
            "requirements_by_arm_and_model": nested_count(population, "arm", "model"),
        },
        "totals": got,
        "totals_line": totals_line,
        "counts": {
            "by_arm": {a: got[a] for a in ARMS},
            "by_model": nested_count(s2b_rows, "model"),
            "by_arm_and_model": nested_count(s2b_rows, "arm", "model"),
            "by_arm_model_run": nested_count(s2b_rows, "arm", "model", "run"),
            "by_project": nested_count(rows, "project", "source"),
            "by_story": by_story,
        },
        "folders": {p: {"documentation": str(folders[p]["documentation"]), "repository": str(folders[p]["repository"])} for p in projects},
        "inputs_sha256": {str(p): sha256_file(p) for p in inputs},
        "outputs_sha256": {str(p.relative_to(OUT)): sha256_file(p) for p in outputs},
        "deviations": deviations,
        "notes": notes,
        "checks": checks,
        "ok": ok,
    }
    write_text(OUT / "private" / "design.json", dump_json(design))
    return finish(checks, deviations, notes, {
        "totals": totals_line,
        "stories": [{"story_id": s, "project": stories[s]["project"], "n_items": disk.get(s, {}).get("n_items", 0)} for s in story_ids],
    })


def finish(checks, deviations, notes, result) -> int:
    ok = bool(result) and all(c["ok"] for c in checks)
    print()
    print("TOTALS  " + (result["totals"] if result else "not built"))
    print("DEVIATIONS  " + ("; ".join(deviations) or "none"))
    for n in notes:
        print("NOTE  " + n)
    print("RESULT  " + json.dumps({
        "ok": ok, "stories": result["stories"] if result else [], "totals": result["totals"] if result else "",
        "deviations": deviations, "checks_passed": sum(1 for c in checks if c["ok"]), "checks": len(checks),
    }, ensure_ascii=False))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
