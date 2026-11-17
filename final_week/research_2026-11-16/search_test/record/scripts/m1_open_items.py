"""Model test (runs m1_<product>_models), step after the two Sonnet judges: the items with two different labels.

Usage: python m1_open_items.py <journal of the Sonnet judges[,second journal]>
It writes into the scratch folder m1_final/: two_judges.json (all five runs) and disputed_items.json, in which the
items are grouped by product and story and hold the text only (no label, no model), for ONE Opus judge.
It does not read a key. Run from anywhere.
"""
import collections, json, sys
from pathlib import Path

RT = Path("/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/tuning")
SP = Path("/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/build_lab")
OUT = SP / "m1_final"; OUT.mkdir(parents=True, exist_ok=True)
PRODUCTS = ["mattermost", "gitlab", "keycloak", "bitwarden", "mastodon"]
seats = collections.defaultdict(dict)
for path in sys.argv[1].split(","):
    labels = {}
    for line in open(path, encoding="utf-8"):
        try: d = json.loads(line)
        except Exception: continue
        if d.get("type") == "started": labels[d["agentId"]] = d.get("label")
        elif d.get("type") == "result":
            r = d.get("result")
            if isinstance(r, str):
                try: r = json.loads(r)
                except Exception: r = None
            seat = (labels.get(d.get("agentId"), "?")).split(":")[0]
            for row in (r or {}).get("rows") or []:
                seats[seat][row["qid"]] = row
print("seats found:", {s: len(r) for s, r in sorted(seats.items())})
items, story_of, product_of = {}, {}, {}
for product in PRODUCTS:
    for p in sorted((RT / f"m1_{product}_models" / "judging" / "j1" / "batches").glob("*.json")):
        b = json.load(open(p, encoding="utf-8"))
        for it in b["items"]:
            items[it["qid"]] = it["text"]; story_of[it["qid"]] = b["story_id"]; product_of[it["qid"]] = product
for s in ("judge1", "judge2"):
    lacking = [q for q in items if q not in seats.get(s, {})]
    if lacking:
        raise SystemExit(f"seat {s}: {len(lacking)} labels are missing, for example {lacking[:6]}")
two, pattern = {}, collections.Counter()
groups = collections.defaultdict(lambda: collections.defaultdict(list))
for q in sorted(items):
    rows = {s: {k: seats[s][q].get(k) for k in ("label", "kind", "claim", "why", "doubt")} for s in ("judge1", "judge2")}
    two[q] = rows
    a, b = rows["judge1"]["label"], rows["judge2"]["label"]
    if a == b: pattern["equal"] += 1
    else:
        pattern["different: " + "/".join(sorted((a, b)))] += 1
        groups[product_of[q]][story_of[q]].append({"qid": q, "text": items[q]})
(OUT / "two_judges.json").write_text(json.dumps(two, ensure_ascii=False, indent=1), encoding="utf-8")
out = {"n_items": sum(len(v) for g in groups.values() for v in g.values()),
       "products": [{"project": pr, "stories": [{"story_id": s, "n_items": len(v), "items": v} for s, v in sorted(groups[pr].items())]} for pr in PRODUCTS if pr in groups]}
(OUT / "disputed_items.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("items:", len(items), "| equal labels:", pattern["equal"], "| different labels:", len(items) - pattern["equal"])
for k, v in sorted(pattern.items(), key=lambda x: -x[1]): print(f"  {k}: {v}")
print("disputed by product:", {g["project"]: sum(s["n_items"] for s in g["stories"]) for g in out["products"]})
bothU = [q for q, r in two.items() if r["judge1"]["label"] == r["judge2"]["label"] == "U"]
print("two U labels:", len(bothU))
