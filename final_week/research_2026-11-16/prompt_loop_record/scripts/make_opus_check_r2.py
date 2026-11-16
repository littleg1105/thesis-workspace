"""Build a blind second-opinion sample for Opus judges from round 2.

Rule of the sample (fixed before the Opus labels exist): the first development story of each product by id,
and the second one of Keycloak; for each of these 4 stories, each judged requirement of v0_old and of
v2_passage_notes (12 + 12), mixed with a fixed seed and with neutral ids.
It writes the batches into opus_r2/check_batches/ and the key into opus_r2_private/ (the Opus judges do not open it).
"""
import json
import random
from pathlib import Path

RUN = Path("/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/tuning/r2_designs")
SP = Path("/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/build_lab")
OUT = SP / "opus_r2" / "check_batches"
PRIV = SP / "opus_r2_private"
OUT.mkdir(parents=True, exist_ok=True)
PRIV.mkdir(parents=True, exist_ok=True)

STORIES = ["BW-S2-001", "KC-S2-001", "KC-S2-002", "MT-ADV-002"]
VERSIONS = ("v0_old", "v2_passage_notes")

key = json.load(open(RUN / "judging/j1/private/key.json", encoding="utf-8"))
judg = json.load(open(SP / "judgments_r2_designs_j1.json", encoding="utf-8"))
sonnet = {}
for story, seats in judg.items():
    for seat, rr in seats.items():
        for r in rr:
            sonnet[r["qid"]] = r
texts = {}
for p in sorted((RUN / "judging/j1/batches").glob("*.json")):
    for it in json.load(open(p, encoding="utf-8"))["items"]:
        texts[it["qid"]] = it["text"]

check_key = {}
for s in STORIES:
    qs = sorted(q for q, k in key.items() if k["story_id"] == s and k["version"] in VERSIONS)
    random.Random(f"20261116|opus_check|{s}").shuffle(qs)
    items = []
    for i, q in enumerate(qs, 1):
        cid = f"{s}-c{i:02d}"
        items.append({"qid": cid, "text": texts[q]})
        check_key[cid] = {"source_qid": q, "story_id": s, "version": key[q]["version"], "model": key[q]["model"],
                          "sonnet_label": sonnet[q]["label"], "sonnet_kind": sonnet[q].get("kind"), "sonnet_doubt": sonnet[q].get("doubt")}
    (OUT / f"{s}.json").write_text(json.dumps({"story_id": s, "project": key[qs[0]]["project"], "n_items": len(items), "items": items}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(s, key[qs[0]]["project"], "items:", len(items))
(PRIV / "check_key.json").write_text(json.dumps(check_key, ensure_ascii=False, indent=1), encoding="utf-8")
print("key rows:", len(check_key))
