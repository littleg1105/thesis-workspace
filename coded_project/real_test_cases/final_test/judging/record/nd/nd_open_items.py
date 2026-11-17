"""Added judge round "nd": after the two Sonnet judges, find the items where their labels differ.

Usage: python nd_open_items.py <journal of the Sonnet judges[,second journal]> <tuning root> <folder for the Opus judge> <folder for the session>
For each product it writes <folder for the Opus judge>/<project>/disputed_items.json: the items with two different
labels, grouped by story, with the item text only (no label, no version, no model). That folder holds nothing else.
It writes <folder for the session>/two_judges.json (both rows of each item). It prints counts only.
It does not read the key of the round.
"""
import collections
import json
import sys
from pathlib import Path

journals, tuning, opus_dir, session_dir = sys.argv[1].split(","), Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])
PROJECTS = ("mastodon", "keycloak", "bitwarden")

seats = collections.defaultdict(dict)
for path in journals:
    labels = {}
    for line in open(path, encoding="utf-8"):
        try:
            d = json.loads(line)
        except ValueError:
            continue
        if d.get("type") == "started":
            labels[d["agentId"]] = d.get("label")
        elif d.get("type") == "result":
            r = d.get("result")
            if isinstance(r, str):
                try:
                    r = json.loads(r)
                except ValueError:
                    r = None
            seat = (labels.get(d.get("agentId")) or "?").split(":")[0]
            for row in (r or {}).get("rows") or []:
                seats[seat][row["qid"]] = row
print("seats found:", {s: len(r) for s, r in sorted(seats.items())})

two = {}
for project in PROJECTS:
    items, story_of = {}, {}
    for p in sorted((tuning / f"ft_b_{project}" / "judging" / "nd" / "batches").glob("*.json")):
        b = json.load(open(p, encoding="utf-8"))
        for it in b["items"]:
            items[it["qid"]] = it["text"]
            story_of[it["qid"]] = b["story_id"]
    for s in ("judge1", "judge2"):
        lacking = [q for q in items if q not in seats.get(s, {})]
        extra = [q for q in seats.get(s, {}) if q.rsplit("-n", 1)[0] in set(story_of.values()) and q not in items]
        if lacking or extra:
            raise SystemExit(f"{project}, seat {s}: {len(lacking)} labels are missing ({lacking[:5]}), {len(extra)} unknown ids ({extra[:5]})")
    pattern = collections.Counter()
    groups = collections.defaultdict(list)
    for q in sorted(items):
        rows = {s: {k: seats[s][q].get(k) for k in ("label", "kind", "claim", "why", "doubt")} for s in ("judge1", "judge2")}
        two[q] = rows
        a, b = rows["judge1"]["label"], rows["judge2"]["label"]
        if a == b:
            pattern["equal " + a] += 1
        else:
            pattern["different " + "/".join(sorted((a, b)))] += 1
            groups[story_of[q]].append({"qid": q, "text": items[q]})
    disputed = [{"story_id": s, "project": project, "n_items": len(g), "items": g} for s, g in sorted(groups.items())]
    out = opus_dir / project
    out.mkdir(parents=True, exist_ok=True)
    n = sum(g["n_items"] for g in disputed)
    (out / "disputed_items.json").write_text(json.dumps({"n_items": n, "stories": disputed}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{project}: items {len(items)} | different labels {n} in {len(disputed)} stories | {dict(sorted(pattern.items()))}")
session_dir.mkdir(parents=True, exist_ok=True)
(session_dir / "two_judges.json").write_text(json.dumps(two, ensure_ascii=False, indent=1), encoding="utf-8")
