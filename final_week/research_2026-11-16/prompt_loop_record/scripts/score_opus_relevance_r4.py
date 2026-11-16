"""Tabulate the Opus check of round 4: is the cited fact in the passage, and does it support the requirement?

Usage: python score_opus_relevance_r4.py <journal of the Opus workflow>
Read only, except one result file in the scratch folder.
"""
import collections
import json
import sys
from pathlib import Path

SP = Path("/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/build_lab")
key = json.load(open(SP / "opus_r4_private" / "key.json", encoding="utf-8"))
rows = {}
for line in open(sys.argv[1], encoding="utf-8"):
    try:
        d = json.loads(line)
    except Exception:
        continue
    if d.get("type") == "result":
        r = d.get("result")
        if isinstance(r, str):
            try:
                r = json.loads(r)
            except Exception:
                r = None
        for row in (r or {}).get("rows") or []:
            rows[row["id"]] = row
print("items in the key:", len(key), "| rows:", len(rows), "| missing:", [k for k in key if k not in rows][:5])


def tab(title, group_fn):
    c = collections.defaultdict(collections.Counter)
    for i, k in key.items():
        if i not in rows:
            continue
        r = rows[i]
        g = group_fn(k)
        c[g]["n"] += 1
        c[g]["in_" + r["fact_in_passage"]] += 1
        c[g]["sup_" + r["supports_requirement"]] += 1
        c[g]["uses_" + r["requirement_uses_fact"]] += 1
        if r["fact_in_passage"] == "yes" and r["supports_requirement"] == "direct":
            c[g]["yes_and_direct"] += 1
    out = [f"## {title}", "", "| group | items | fact in the passage: yes / partly / no | supports the requirement: direct / loose / none | in the passage AND direct | requirement itself uses the fact: yes / no |", "|---|---|---|---|---|---|"]
    for g in sorted(c):
        x = c[g]
        out.append(f"| {g} | {x['n']} | {x['in_yes']} / {x['in_partly']} / {x['in_no']} | {x['sup_direct']} / {x['sup_loose']} / {x['sup_none']} | {x['yes_and_direct']} | {x['uses_yes']} / {x['uses_no']} |")
    return out + [""]


L = ["# Opus check of round 4: the documented fact that a requirement cites (80 requirements)", ""]
L += tab("All", lambda k: "all")
L += tab("By version", lambda k: k["version"])
L += tab("By model", lambda k: k["model"])
L += tab("By product", lambda k: k["story_id"][:2])
L += tab("By the label of the Sonnet judge", lambda k: "Sonnet " + k["sonnet_label"])
L += tab("By story", lambda k: k["story_id"])
L += ["## Each item that is not (in the passage: yes) and (direct)", ""]
for i, k in sorted(key.items()):
    r = rows.get(i)
    if not r or (r["fact_in_passage"] == "yes" and r["supports_requirement"] == "direct"):
        continue
    L.append(f"- {i} ({k['story_id']}, {k['model']}, {k['version']}, Sonnet {k['sonnet_label']}): in passage {r['fact_in_passage']}, supports {r['supports_requirement']}, uses {r['requirement_uses_fact']}. Fact: {r['cited_fact']} | {r['note']}")
out = SP / "opus_r4" / "opus_relevance_result.md"
out.write_text("\n".join(L) + "\n", encoding="utf-8")
print("\n".join(L))
