"""Model test, last step: the final label of each item of the five runs m1_<product>_models, and the judgments files.

Usage: python m1_final.py <journal of the Opus judge, or the word none>
Final label: a decision of the main session (m1_final/main_session_decisions.json) wins; else the common label of the
two Sonnet judges; else the label of two of the three judges. Three different labels with no decision stop the script.
It writes judgments_m1_<product>_models_j1.json (seat "final") for each product into the scratch folder.
"""
import collections, json, sys
from pathlib import Path

RT = Path("/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/tuning")
SP = Path("/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/build_lab")
OUT = SP / "m1_final"
PRODUCTS = ["mattermost", "gitlab", "keycloak", "bitwarden", "mastodon"]
two = json.load(open(OUT / "two_judges.json", encoding="utf-8"))
opus = {}
if sys.argv[1] != "none":
    for line in open(sys.argv[1], encoding="utf-8"):
        try: d = json.loads(line)
        except Exception: continue
        if d.get("type") == "result":
            r = d.get("result")
            if isinstance(r, str):
                try: r = json.loads(r)
                except Exception: r = None
            for row in (r or {}).get("rows") or []:
                opus[row["qid"]] = row
mp = OUT / "main_session_decisions.json"
main = json.load(open(mp, encoding="utf-8")) if mp.is_file() else {}
how, open_three = collections.Counter(), []
for product in PRODUCTS:
    judgments = collections.defaultdict(lambda: collections.defaultdict(list))
    for p in sorted((RT / f"m1_{product}_models" / "judging" / "j1" / "batches").glob("*.json")):
        b = json.load(open(p, encoding="utf-8"))
        for it in b["items"]:
            q = it["qid"]; r1, r2 = two[q]["judge1"], two[q]["judge2"]
            if q in main: src, k = main[q], "main session"
            elif r1["label"] == r2["label"]: src, k = r1, "two Sonnet judges equal"
            else:
                o = opus.get(q)
                if o is None: raise SystemExit(f"no Opus label for the disputed item {q}")
                if o["label"] == r1["label"]: src, k = r1, "Opus with Sonnet judge 1"
                elif o["label"] == r2["label"]: src, k = r2, "Opus with Sonnet judge 2"
                else:
                    open_three.append(q); continue
            how[k] += 1
            judgments[b["story_id"]]["final"].append({"qid": q, "label": src["label"], "kind": src.get("kind") or "none", "claim": src.get("claim") or "", "why": src.get("why") or "", "doubt": bool(src.get("doubt"))})
    (SP / f"judgments_m1_{product}_models_j1.json").write_text(json.dumps(judgments, ensure_ascii=False, indent=1), encoding="utf-8")
print("how the final label was made:", dict(how))
if open_three:
    print("STOP: three different labels and no decision of the main session for:", open_three); raise SystemExit(1)
print("judgments files written for:", PRODUCTS)
