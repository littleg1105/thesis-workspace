"""Make the blind reading file of one story for the manual reading of the search test.

Usage: python manual_read_make.py <story id>
It mixes ALL requirements of the story (each version, model and repeat of run s1b_search), gives each a
code, and writes the texts with no version name to manual_read/<story>_items.md. The key goes to
manual_read/private/<story>_key.json. Run from coded_project/secreqgen with PYTHONPATH=src:scripts.
"""
import json
import random
import sys
from pathlib import Path

from tuning_lib.judging import item_text

sid = sys.argv[1]
RT = Path("/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases")
OUT = Path("/Users/georgeg/Documents/Uni Docs/Thesis/final_week/research_2026-11-16/search_test/manual_read")
run = RT / "tuning/s1b_search"
recs = [json.loads(l) for f in sorted(run.glob("*/*/records.jsonl")) for l in open(f)]
recs = [r for r in recs if r["story_id"] == sid]
assert len(recs) == 24, len(recs)
key = json.load(open(run / "judging/j1/private/key.json"))
sampled = {(k["version"], k["model"], k["repeat"], k["requirement_index"]): q for q, k in key.items() if k["story_id"] == sid}
items = []
for r in recs:
    version = r["config_id"].split()[-1]
    for i, req in enumerate(r["requirements"] or []):
        items.append(dict(version=version, model=r["model"], repeat=r["run"], index=i, text=item_text(req),
                          qid=sampled.get((version, r["model"], r["run"], i))))
random.Random(f"manual|{sid}").shuffle(items)
story = next(s for p in ("mastodon", "keycloak", "bitwarden") for s in json.load(open(RT / "study2" / p / "stories.json"))["stories"] if s["id"] == sid)
L = [f"# Manual reading: {sid} ({len(items)} requirements, mixed, the option is hidden)", "",
     f"**Story.** {story['title']}. {story['story']}", "", "**Criteria.**"] + [f"{n}. {c}" for n, c in enumerate(story["acceptance_criteria"], 1)] + [""]
keyout = {}
for n, it in enumerate(items, 1):
    code = f"R{n:03d}"
    keyout[code] = {k: it[k] for k in ("version", "model", "repeat", "index", "qid")}
    L += [f"## {code}", "", it["text"].strip(), ""]
(OUT / f"{sid}_items.md").write_text("\n".join(L), encoding="utf-8")
(OUT / "private").mkdir(exist_ok=True)
(OUT / "private" / f"{sid}_key.json").write_text(json.dumps(keyout, indent=0), encoding="utf-8")
print(sid, "items:", len(items), "| characters:", sum(len(x) for x in L), "| sampled by the Sonnet judge:", sum(1 for it in items if it["qid"]))
