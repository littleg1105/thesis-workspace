"""Save the results of a research workflow on the search step into the thesis folder, and write a digest.

Usage: python save_search_research.py <journal.jsonl> <tag>
It writes into final_week/research_2026-11-16/search_research/: one file for each ground report, one JSON file
with the surveys of this journal, the check results, and a digest in Markdown.
"""
import json
import sys
from pathlib import Path

journal, tag = sys.argv[1], sys.argv[2]
OUT = Path("/Users/georgeg/Documents/Uni Docs/Thesis/final_week/research_2026-11-16/search_research")
OUT.mkdir(parents=True, exist_ok=True)

labels, results = {}, {}
for line in open(journal, encoding="utf-8"):
    try:
        d = json.loads(line)
    except Exception:
        continue
    if d.get("type") == "started":
        labels[d["agentId"]] = d.get("label")
    elif d.get("type") == "result":
        r = d.get("result")
        if isinstance(r, str):
            try:
                r = json.loads(r)
            except Exception:
                pass
        results[labels.get(d.get("agentId"), "?")] = r

surveys = {}
L = [f"# Research on the search step: digest of group {tag}", ""]
for label, r in sorted(results.items()):
    if label.startswith("ground:"):
        name = label.split(":", 1)[1].replace("-", "_")
        text = r if isinstance(r, str) else json.dumps(r, ensure_ascii=False, indent=1)
        (OUT / f"ground_{name}.md").write_text(text, encoding="utf-8")
        print("ground report:", name, len(text))
    elif label.startswith("survey"):
        key = label.split(":", 1)[1]
        surveys[key] = r
for key, s in sorted(surveys.items()):
    if not isinstance(s, dict):
        L += [f"## Topic {key}: no structured answer", ""]
        continue
    L += [f"## Topic {key}: {s.get('topic', '')}", "", f"**Best idea:** {s.get('best_idea_in_two_sentences', '')}", ""]
    for m in s.get("methods", []):
        L += [f"### {m.get('name')} [{m.get('verdict')}]", "",
              f"- What: {m.get('what_it_is')}",
              f"- Change here: {m.get('change_for_this_tool')}",
              f"- Small corpus: {m.get('fits_small_corpus')} | Exact names: {m.get('fits_exact_names')}",
              f"- One Mac: {m.get('runs_on_one_mac')}",
              f"- Build: {m.get('build_hours')} | Run cost: {m.get('cost_at_run_time')}",
              f"- Risks: {m.get('risks')}",
              f"- Test with no LLM: {m.get('test_with_no_llm')}",
              f"- Why: {m.get('why')}"]
        for e in m.get("evidence", []):
            L.append(f"  - Evidence ({e.get('year')}): {e.get('claim')} | {e.get('number')} | {e.get('setting')} | {e.get('source_title')} | {e.get('url')}")
        L.append("")
    if s.get("key_claims"):
        L += ["Key claims:"] + [f"- [{c.get('weight')}] {c.get('claim')} | {c.get('number')} | {c.get('url')}" for c in s["key_claims"]] + [""]
    L += [f"Notes: {s.get('notes', '')}", ""]
(OUT / f"surveys_{tag}.json").write_text(json.dumps(surveys, ensure_ascii=False, indent=1), encoding="utf-8")
for label, r in sorted(results.items()):
    if label.startswith("check:"):
        name = label.split(":", 1)[1].replace("-", "_")
        (OUT / f"check_{name}_{tag}.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
        L += [f"## Check: {name}", "", "```json", json.dumps(r, ensure_ascii=False, indent=1), "```", ""]
(OUT / f"digest_{tag}.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("surveys:", sorted(surveys), "| digest characters:", len("\n".join(L)))
n = {k: [m.get("verdict") for m in (v or {}).get("methods", [])] for k, v in surveys.items() if isinstance(v, dict)}
for k, v in sorted(n.items()):
    print(" ", k, v)
