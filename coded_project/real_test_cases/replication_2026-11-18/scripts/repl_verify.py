"""Replication, last step: checks of the saved records. Prints one PASS or FAIL line for each check.

  1  each run is complete: 60 planned answers for each product; a cell with fewer than 3 answers is allowed only when
     the missing answers are recorded as failed after 3 attempts (they are listed)
  2  the prompt of each record has the hash that the record states
  3  each stored prompt (both methods) is equal, byte for byte, to the prompt that the lab builder makes from the
     stored passages of that story and model (old search block for OLD; word search passages for NEW)
  4  method OLD: the prompt holds the stored block of the old search; method NEW: its passages come from the stored
     word search (a passage that holds only template markup is dropped by the rules of the version, as in the final test)
  5  both methods of a story and model got the same story text, criteria and system description
  6  the stories of the run are the stories of inputs/ (hash in the run manifest and in stories_index.json)
  7  the lab code of each run has the hashes of the manifest of the final test (ft_a_keycloak)
  8  the registered data of the earlier studies did not change during a run (hash lists before and after)
  9  the protocol hash that each search stored is a kept version of the protocol
 10  the key of each sample covers exactly the items of its batches; the final labels cover the key (if they exist)

Run from coded_project/secreqgen with PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts:
  <python> ../real_test_cases/replication_2026-11-18/scripts/repl_verify.py --products a,b,c
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import repl_common as C  # noqa: E402

from tuning_lib.final_test import old_search_block  # noqa: E402
from tuning_lib.passages import split_context  # noqa: E402
from tuning_lib.paths import model_slug  # noqa: E402
from tuning_lib.records import read_jsonl  # noqa: E402

_HEAD = re.compile(r"^### \[\d+\] ")


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def body(passage_text: str) -> str:
    return _HEAD.sub("", passage_text, count=1)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--products", required=True)
    args = parser.parse_args(argv)
    C.apply_patches()
    products = args.products.split(",")
    fails: dict[int, list[str]] = {n: [] for n in range(1, 11)}
    short: list[str] = []
    counts = {"records": 0, "old_prompts": 0, "new_prompts": 0, "new_passages": 0}
    versions = {p.name.split("_")[1].split(".")[0] for p in (C.EXP / "protocol_versions").glob("PROTOCOL_*.md")}
    versions.add(hashlib.sha256(C.PROTOCOL.read_bytes()).hexdigest()[:12])
    ft_code = json.loads((C.RTC / "tuning" / "ft_a_keycloak" / "manifest.json").read_text(encoding="utf-8"))["code"]["file_sha256"]
    index = json.loads((C.EXP / "stories" / "stories_index.json").read_text(encoding="utf-8"))["products"]
    for name in products:
        run = C.RUNS / f"rp_{name}"
        man = json.loads((run / "manifest.json").read_text(encoding="utf-8"))
        stories = C.load_stories(name)
        if man["state"] != "complete" or man["jobs"]["final_ok"] + man["jobs"]["final_failed"] != 60 or man["jobs"]["not_final"] != 0:
            fails[1].append(f"{name}: state {man['state']}, ok {man['jobs']['final_ok']}, failed {man['jobs']['final_failed']}")
        short_allowed = man["jobs"]["final_failed"]
        if man["inputs"]["user_stories_sha256"] != index[name]["user_stories_sha256"]:
            fails[6].append(name)
        for key, value in man["code"]["file_sha256"].items():
            if key in ft_code and ft_code[key] != value:
                fails[7].append(f"{name}: {key}")
        for when in ("before", "after"):
            if not all(r["ok"] for r in man["hash_lists"][when].values()):
                fails[8].append(f"{name}: {when}")
        builder = C.ReplBuilder((name,))
        word = json.loads((C.WORD_SEARCH / C.SEARCH_OPTION / f"retrieval_frozen_{name}.json").read_text(encoding="utf-8"))["stories"]
        cells: dict[tuple, int] = {}
        non_doc: dict[tuple, set] = {}
        for model in C.MODELS:
            sman = json.loads((C.OLD_SEARCH / name / model_slug(model) / "manifest.json").read_text(encoding="utf-8"))
            if sman["protocol_sha256"][:12] not in versions:
                fails[9].append(f"{name} {model}")
            for rec in read_jsonl(run / name / model_slug(model) / "records.jsonl"):
                if rec.get("error") is not None:
                    continue
                counts["records"] += 1
                sid, version = rec["story_id"], rec["config_id"]
                cells[(sid, version, model)] = cells.get((sid, version, model), 0) + 1
                user = rec["prompt_user_sent"]
                if sha(user) != rec["prompt_user_sha256"] or sha(rec["prompt_system"]) != rec["prompt_system_sha256"]:
                    fails[2].append(f"{name} {sid} {version} {model}")
                story = stories[sid]
                if story.story not in user or any(ac not in user for ac in story.acceptance_criteria):
                    fails[5].append(f"{name} {sid} {version} {model}: story text")
                context = (C.INPUTS / name / "system_context.yaml").read_text(encoding="utf-8")
                if context.strip() not in user:
                    fails[5].append(f"{name} {sid} {version} {model}: system description")
                built = builder.build(sid, model, version)
                if built.user != user or built.system != rec["prompt_system"]:
                    fails[3].append(f"{name} {sid} {version} {model}")
                if version == "v0_old":
                    counts["old_prompts"] += 1
                    block, _has_docs = old_search_block(name, model, sid, C.OLD_SEARCH)
                    if block not in user:
                        fails[4].append(f"{name} {sid} {model}: old block")
                else:
                    counts["new_prompts"] += 1
                    # compare the pages: the rules of the version can render markup in a title, but never the file name
                    stored = [body(x.text).split("\n", 1)[0].split(" > ")[0] for x in split_context(word[sid]["doc_block"])]
                    shown = [body(x.text).split("\n", 1)[0].split(" > ")[0] for x in split_context(built.block) if x.kind == "doc"]
                    counts["new_passages"] += len(shown)
                    if not shown or len(shown) > len(stored) or any(page not in stored for page in shown):
                        fails[4].append(f"{name} {sid} {model}: a passage of the prompt is not from the stored word search")
        missing = 0
        for sid in stories:
            for version in C.VERSIONS:
                for model in C.MODELS:
                    have = cells.get((sid, version, model), 0)
                    if have != C.REPEATS:
                        missing += C.REPEATS - have
                        short.append(f"{name} {sid} {C.METHOD[version]} {model}: {have} of {C.REPEATS} answers")
        if missing != short_allowed:
            fails[1].append(f"{name}: {missing} answers are missing, {short_allowed} are recorded as failed")
        kpath = run / "judging" / "main" / "private" / "key.json"
        if kpath.is_file():
            key = json.loads(kpath.read_text(encoding="utf-8"))
            qids = {i["qid"] for f in (run / "judging" / "main" / "batches").glob("*.json") for i in json.loads(f.read_text(encoding="utf-8"))["items"]}
            if qids != set(key):
                fails[10].append(f"{name}: key and batches differ")
            fpath = C.JUDGING / f"final_labels_{name}.json"
            if fpath.is_file() and set(json.loads(fpath.read_text(encoding="utf-8"))) != set(key):
                fails[10].append(f"{name}: final labels do not cover the key")
    text = {1: "each run is complete (60 planned answers; a missing answer is a recorded failure)", 2: "prompt hashes equal the stated hashes",
            3: "each stored prompt equals the prompt that the lab builder makes from the stored passages",
            4: "OLD prompts hold the old search block; NEW prompts hold passages from the pages of the stored word search only",
            5: "both methods got the same story, criteria and system description", 6: "the stories of the run are the stories of inputs/",
            7: "lab code hashes equal the manifest of the final test", 8: "registered data of earlier studies unchanged during the runs",
            9: "protocol hash of each search is a kept protocol version", 10: "keys, batches and final labels cover the same items"}
    for n in range(1, 11):
        print(f"[{'PASS' if not fails[n] else 'FAIL'}] {n:2d} {text[n]}" + ("" if not fails[n] else f": {len(fails[n])} problems, first: {fails[n][0]}"))
    print(f"checked: {len(products)} products, {counts['records']} answers, {counts['old_prompts']} prompts of OLD, {counts['new_prompts']} prompts of NEW "
          f"({counts['new_passages']} documentation passages in them)")
    for line in short:
        print("cell with a recorded failure:", line)
    return 1 if any(fails.values()) else 0


if __name__ == "__main__":
    sys.exit(main())
