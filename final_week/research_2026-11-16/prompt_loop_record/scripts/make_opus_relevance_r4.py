"""Build the sample for the Opus check of round 4: does a cited fact support the point of its requirement?

Rule of the sample (fixed before any Opus label): from the judged requirements of v3_pn_render_fact and
v3_pn_render_fact_hits whose rationale names a passage number, 2 for each story, model and version
(fewer if a cell has fewer), drawn with a fixed seed. Neutral ids. The version is not shown.
It writes into opus_r4/ (items and passage blocks) and opus_r4_private/ (the key).
"""
import json
import random
import re
from pathlib import Path

RUN = Path("/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/tuning/r4_screen")
SP = Path("/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/build_lab")
OUT = SP / "opus_r4"
PRIV = SP / "opus_r4_private"
(OUT / "blocks").mkdir(parents=True, exist_ok=True)
PRIV.mkdir(parents=True, exist_ok=True)

VERSIONS = ("v3_pn_render_fact", "v3_pn_render_fact_hits")
CITE = re.compile(r"passages?\s*\[?\d+", re.I)
GROUPS = {
    "bw": ["BW-S2-001", "BW-S2-002", "BW-S2-005"],
    "kc_a": ["KC-S2-001", "KC-S2-002"],
    "kc_b": ["KC-S2-003", "KC-S2-005"],
    "mt": ["MT-ADV-002", "MT-ADV-003", "MT-ADV-004"],
}

key = json.load(open(RUN / "judging/j1/private/key.json", encoding="utf-8"))
judg = json.load(open(SP / "judgments_r4_screen_j1.json", encoding="utf-8"))
sonnet = {r["qid"]: r for seats in judg.values() for rows in seats.values() for r in rows}
texts = {}
for p in sorted((RUN / "judging/j1/batches").glob("*.json")):
    for it in json.load(open(p, encoding="utf-8"))["items"]:
        texts[it["qid"]] = it["text"]

records = {}
for f in sorted(RUN.glob("*/*/records.jsonl")):
    for line in open(f, encoding="utf-8"):
        d = json.loads(line)
        if d.get("error"):
            continue
        records[(d["config_id"], d["model"], d["story_id"], int(d["run"]))] = d


def block_and_story(user: str) -> str:
    """The part of the prompt from the documentation heading to the end of the story (no task, no format)."""
    i = user.find("## Project Documentation")
    j = user.find("## Task")
    return user[i:j].rstrip() + "\n"


block_ids = {}
priv = {}
items_by_group = {g: [] for g in GROUPS}
n = 0
for group, stories in GROUPS.items():
    for story in stories:
        for model in ("qwen3.8:27b", "gemma4:26b"):
            for version in VERSIONS:
                pool = sorted(q for q, k in key.items()
                              if k["story_id"] == story and k["model"] == model and k["version"] == version
                              and CITE.search(texts[q]))
                random.Random(f"20261116|relevance|{story}|{model}|{version}").shuffle(pool)
                for q in pool[:2]:
                    k = key[q]
                    rec = records[(version, model, story, int(k["repeat"]))]
                    bkey = (version, model, story)
                    if bkey not in block_ids:
                        block_ids[bkey] = f"blk_{len(block_ids) + 1:03d}.txt"
                        (OUT / "blocks" / block_ids[bkey]).write_text(block_and_story(rec["prompt_user_sent"]), encoding="utf-8")
                    n += 1
                    cid = f"{group}-r{n:03d}"
                    items_by_group[group].append({"id": cid, "story_id": story, "block_file": block_ids[bkey], "text": texts[q]})
                    priv[cid] = {"source_qid": q, "story_id": story, "model": model, "version": version,
                                 "sonnet_label": sonnet[q]["label"], "sonnet_kind": sonnet[q].get("kind")}
for group, items in items_by_group.items():
    random.Random(f"20261116|relevance|mix|{group}").shuffle(items)
    (OUT / f"items_{group}.json").write_text(json.dumps({"group": group, "n_items": len(items), "items": items}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(group, "items:", len(items))
(PRIV / "key.json").write_text(json.dumps(priv, ensure_ascii=False, indent=1), encoding="utf-8")
print("total items:", n, "| block files:", len(block_ids))
