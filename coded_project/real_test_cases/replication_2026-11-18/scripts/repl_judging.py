"""Replication, primary outcome: the blind sample for the judges, and the final labels.

batches   For each product: draws 3 requirements for each story, method and model (tuning_lib.judging.build_batches,
          seed 20261118), writes the blind batches and the private key below runs/rp_<product>/judging/main/, and
          builds a clean folder for the judges (--judge-root, outside this experiment folder). That folder holds only
          what a judge may read: the labelling rules, one evidence file for each story (story, criteria, system
          description), the batch files, a copy of the documentation folder and a copy of the source tree.
          It holds no key, no prompt, no passage and no answer of a method.
merge     Reads the answer files of the two judges (seat 1 and seat 2), checks them, stores them in
          judging/two_judges_<product>.json, and writes the items on which the judges differ for the third judge.
final     Joins the two judges, the third judge (Opus) and the recorded decisions of the main session into
          judging/final_labels_<product>.json.

Run from coded_project/secreqgen with PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import repl_common as C  # noqa: E402

from tuning_lib import judging as J  # noqa: E402
from tuning_lib.guard import guarded_mkdir, guarded_write_text  # noqa: E402

SEED = 20261118
PER_CELL = 3
ROUND = "main"
LABELS = ("S", "G", "U")
KINDS = ("none", "name_not_found", "unsupported_detail", "wrong_fact", "wrong_name_form", "wrong_purpose_or_case", "not_usable")
RULES = C.RTC / "study2" / "review_v2" / "labelling_rules.md"
TEST_RULE = "A name that exists only in test code counts as not found."
REPO_HINT = {
    "keycloak": "The documentation source of the product is in its folder docs. The server code is in the folders quarkus, services, "
                "server-spi, server-spi-private, core, model, federation and authz. Search these first, and the full repository only "
                "if the name is not there. Do not search the folders testsuite and tests.",
    "bitwarden": "The server code is in the folders src and bitwarden_license. Search these first, and the full repository only if the "
                 "name is not there. Do not search the folder test. In the documentation folder, search the Markdown files only.",
    "mastodon": "The code is in the folders app, lib, config and db. Search these first, and the full repository only if the name is "
                "not there. Do not search the folders spec, vendor and node_modules.",
    "gitlab": "The code is in the folders app, lib, config, db and ee. The repository also holds the manual of the product in its folder "
              "doc. Search these first, and the full repository only if the name is not there. Do not search the folders spec, qa, "
              "vendor, locale, tmp and node_modules.",
    "mattermost": "The server code is in the folder server and the web client in the folder webapp. Search these first. Do not search "
                  "the folder e2e-tests, folders named testdata and files with a name that ends in _test.go.",
    "grafana": "The server code is in the folders pkg, apps and conf. The web client is in the folders public/app and packages. The manual "
               "of the product is in docs/sources (the same pages as the documentation folder). Search these first. Do not search the "
               "folders e2e, e2e-playwright, devenv and node_modules, and files with a name that ends in _test.go or .test.ts.",
    "discourse": "The code is in the folders app, lib, config, db, frontend and plugins. Search these first. Do not search the folders "
                 "spec, test, vendor and node_modules.",
    "joomla": "The code is in the folders administrator, api, components, libraries, plugins, modules, installation, layouts and "
              "language. Search these first. Do not search the folders tests, build and node_modules.",
    "nextcloud": "The code is in the folders lib, core, apps, config and ocs. Search these first. Do not search the folders tests, "
                 "3rdparty, dist, cypress, __tests__, __mocks__ and node_modules.",
    "strapi": "The code is in the folder packages. Search it first. Do not search the folders tests, examples and node_modules, and "
              "folders named __tests__.",
}


def clone_tree(src: Path, dst: Path) -> None:
    """Copy a folder as APFS clones (no extra disk space). The copy holds no .git folder."""
    if dst.exists():
        return
    dst.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["cp", "-Rc", str(src), str(dst)], check=True)
    git = dst / ".git"
    if git.exists():
        shutil.rmtree(git, ignore_errors=True)


def evidence_text(story, product: C.Product, context: str) -> str:
    criteria = "\n".join(f"{n}. {ac}" for n, ac in enumerate(story.acceptance_criteria, start=1))
    return (f"# Evidence for story {story.story_id}\n\nProduct: {product.name}\n\n"
            f"Documentation folder: docs/{product.name}\n\nRepository folder: repos/{product.repo_folder}\n\n"
            f"## Story block\n\n{story.title}\n\n{story.story}\n\nAcceptance criteria:\n\n{criteria}\n\n"
            f"## System description\n\n```yaml\n{context.rstrip()}\n```\n\n"
            "This product has no fact sheet and no documentation excerpts in this file. Check each project-specific claim of an "
            "item by search: first the documentation folder, then the repository folder.\n")


def cmd_batches(args: argparse.Namespace) -> int:
    C.apply_patches()
    root = Path(args.judge_root).resolve()
    if C.EXP.resolve() in root.parents or root == C.EXP.resolve():
        print("[FAIL] the folder of the judges must be outside the experiment folder")
        return 2
    for sub in ("rules", "evidence", "batches", "jobs"):
        (root / sub).mkdir(parents=True, exist_ok=True)
    shutil.copyfile(RULES, root / "rules" / "labelling_rules.md")
    for name in ("JUDGE_INSTRUCTIONS.md", "THIRD_JUDGE_INSTRUCTIONS.md"):
        shutil.copyfile(C.JUDGING / name, root / name)
    jobs = json.loads((root / "judge_jobs.json").read_text(encoding="utf-8")) if (root / "judge_jobs.json").is_file() else []
    for name in args.products.split(","):
        product = C.PRODUCTS[name]
        stories = C.load_stories(name)
        run_dir = C.RUNS / f"rp_{name}"
        design = J.build_batches(run_dir, versions=list(C.VERSIONS), stories=sorted(stories), per_cell=PER_CELL, seed=SEED,
                                 round_name=ROUND, allow_short=True, guard=C.GUARD)
        context = (C.INPUTS / name / "system_context.yaml").read_text(encoding="utf-8")
        clone_tree(product.docs_dir, root / "docs" / name)
        clone_tree(C.P.REPOS_ROOT / product.repo_folder, root / "repos" / product.repo_folder)
        n_md = sum(1 for _ in (root / "docs" / name).glob("**/*.md"))
        for sid, n_items in design.n_items_by_story.items():
            (root / "evidence" / f"{sid}.md").write_text(evidence_text(stories[sid], product, context), encoding="utf-8")
            shutil.copyfile(run_dir / "judging" / ROUND / "batches" / f"{sid}.json", root / "batches" / f"{sid}.json")
            job = {"story_id": sid, "product": name, "n_items": n_items, "docs": f"docs/{name}", "n_doc_files": n_md,
                   "repo": f"repos/{product.repo_folder}", "repo_hint": REPO_HINT[name] + " " + TEST_RULE}
            (root / "jobs" / f"{sid}.json").write_text(json.dumps(job, indent=1) + "\n", encoding="utf-8")
            jobs = [j for j in jobs if j["story_id"] != sid] + [job]
        print(f"{name}: {len(design.n_items_by_story)} stories, {design.n_items} items, {len(design.deviations)} cells with fewer than {PER_CELL}")
        for line in design.deviations:
            print("   short cell:", line)
    (root / "judge_jobs.json").write_text(json.dumps(sorted(jobs, key=lambda j: j["story_id"]), indent=1) + "\n", encoding="utf-8")
    print(f"jobs of the judges: {len(jobs)} stories, {sum(j['n_items'] for j in jobs)} items")
    return 0


def _check_rows(rows: list, qids: list[str], where: str) -> list[str]:
    problems = []
    got = [r.get("qid") for r in rows if isinstance(r, dict)]
    if sorted(got) != sorted(qids):
        problems.append(f"{where}: the rows do not cover the items exactly ({len(got)} rows, {len(qids)} items)")
    for r in rows:
        if not isinstance(r, dict) or r.get("label") not in LABELS or r.get("kind") not in KINDS:
            problems.append(f"{where}: bad label or kind in {r.get('qid') if isinstance(r, dict) else r!r}")
        elif (r["label"] == "U") != (r["kind"] != "none"):
            problems.append(f"{where}: {r['qid']} has label {r['label']} with kind {r['kind']}")
    return problems


def _load_answer(path: Path, qids: list[str]) -> tuple[list[dict] | None, list[str]]:
    if not path.is_file():
        return None, [f"{path.name}: no answer file"]
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        rows = data["rows"]
    except (ValueError, KeyError, TypeError) as exc:
        return None, [f"{path.name}: not readable ({type(exc).__name__})"]
    for r in rows:  # form only: a judge wrote an empty kind for S or G; the instructions ask for "none"
        if isinstance(r, dict) and r.get("label") in ("S", "G") and r.get("kind") in ("", None):
            r["kind"] = "none"
    problems = _check_rows(rows, qids, path.name)
    return (rows if not problems else None), problems


def cmd_merge(args: argparse.Namespace) -> int:
    root, answers = Path(args.judge_root).resolve(), Path(args.answers).resolve()
    status = 0
    (root / "disputed").mkdir(exist_ok=True)
    for name in args.products.split(","):
        stories = sorted(json.loads((C.RUNS / f"rp_{name}" / "judging" / ROUND / "private" / "design.json").read_text())["stories"])
        merged: dict[str, dict] = {}
        disputed = []
        for sid in stories:
            batch = json.loads((C.RUNS / f"rp_{name}" / "judging" / ROUND / "batches" / f"{sid}.json").read_text(encoding="utf-8"))
            qids = [i["qid"] for i in batch["items"]]
            seats = {}
            for seat in (1, 2):
                rows, problems = _load_answer(answers / f"seat{seat}" / f"{sid}.json", qids)
                for p in problems:
                    print(f"[PROBLEM] seat {seat} {p}")
                    status = 1
                seats[seat] = {r["qid"]: r for r in rows} if rows else None
            if not all(seats.values()):
                continue
            for item in batch["items"]:
                q = item["qid"]
                a, b = seats[1][q], seats[2][q]
                merged[q] = {"seat1": a, "seat2": b}
                if a["label"] != b["label"]:
                    disputed.append({"qid": q, "story_id": sid, "text": item["text"],
                                     "judge_A": {k: a.get(k) for k in ("label", "kind", "claim", "why", "where", "doubt")},
                                     "judge_B": {k: b.get(k) for k in ("label", "kind", "claim", "why", "where", "doubt")}})
        guarded_mkdir(C.JUDGING, guard=C.GUARD)
        guarded_write_text(C.JUDGING / f"two_judges_{name}.json", json.dumps(merged, indent=1, ensure_ascii=False) + "\n", guard=C.GUARD)
        (root / "disputed" / f"{name}.json").write_text(json.dumps({"product": name, "n_items": len(disputed), "items": disputed}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        n = len(merged)
        print(f"{name}: {n} items with two labels, {len(disputed)} disputed ({100 * len(disputed) / n:.0f} of 100)" if n else f"{name}: no complete story")
    return status


def cmd_final(args: argparse.Namespace) -> int:
    answers = Path(args.answers).resolve()
    status = 0
    for name in args.products.split(","):
        two = json.loads((C.JUDGING / f"two_judges_{name}.json").read_text(encoding="utf-8"))
        opus_path = answers / "opus" / f"{name}.json"
        opus = {r["qid"]: r for r in json.loads(opus_path.read_text(encoding="utf-8"))["rows"]} if opus_path.is_file() else {}
        dpath = C.JUDGING / f"main_session_decisions_{name}.json"
        decisions = {r["qid"]: r for r in json.loads(dpath.read_text(encoding="utf-8"))["decisions"]} if dpath.is_file() else {}
        final: dict[str, dict] = {}
        open_items = []
        for q, pair in two.items():
            a, b = pair["seat1"], pair["seat2"]
            row = {"seat1": a["label"], "seat2": b["label"], "opus": None, "main_session": None}
            if a["label"] == b["label"]:
                chosen, source = a, "two judges agree"
            else:
                o = opus.get(q)
                row["opus"] = o["label"] if o else None
                if o and o["label"] in (a["label"], b["label"]):
                    chosen, source = o, "third judge (two of three)"
                elif q in decisions:
                    chosen, source = decisions[q], "main session"
                    row["main_session"] = decisions[q]["label"]
                else:
                    open_items.append(q)
                    continue
            if chosen["label"] not in LABELS or chosen.get("kind", "none") not in KINDS:
                print(f"[PROBLEM] {q}: bad final row")
                status = 1
                continue
            final[q] = {**row, "label": chosen["label"], "kind": chosen.get("kind", "none"), "claim": chosen.get("claim", ""),
                        "where": chosen.get("where", ""), "why": chosen.get("why", ""), "source": source,
                        "doubt": bool(a.get("doubt")) or bool(b.get("doubt"))}
        if open_items:
            print(f"{name}: {len(open_items)} items wait for a decision: {', '.join(open_items)}")
            status = 1
        guarded_write_text(C.JUDGING / f"final_labels_{name}.json", json.dumps(final, indent=1, ensure_ascii=False) + "\n", guard=C.GUARD)
        srcs = {}
        for r in final.values():
            srcs[r["source"]] = srcs.get(r["source"], 0) + 1
        print(f"{name}: {len(final)} of {len(two)} final labels; {srcs}")
    return status


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    for cmd, fn in (("batches", cmd_batches), ("merge", cmd_merge), ("final", cmd_final)):
        s = sub.add_parser(cmd)
        s.add_argument("--products", required=True, help="comma list")
        s.add_argument("--judge-root", default="", help="clean folder of the judges (outside this experiment folder)")
        s.add_argument("--answers", default="", help="folder with the answer files of the judges")
        s.set_defaults(fn=fn)
    args = parser.parse_args(argv)
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
