"""Save the results of the third step of the search research (deep checks, scout, verifier, Opus judge).

Usage: python save_search_research_c.py <journal.jsonl>
It writes into final_week/research_2026-11-16/search_research/.
"""
import json
import sys
from pathlib import Path

journal = sys.argv[1]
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
print("labels:", sorted(results))


def ev_lines(items):
    out = []
    for e in items or []:
        out.append(f"  - ({e.get('year')}, independent: {e.get('independent')}) {e.get('claim')} | {e.get('number')} | {e.get('setting')} | {e.get('url')}")
    return out


L = ["# Research on the search step: digest of the third step (deep checks, scout, judge)", ""]
surveys = {}
for label, r in sorted(results.items()):
    if label.startswith("survey-c:"):
        surveys[label.split(":", 1)[1]] = r
(OUT / "surveys_c.json").write_text(json.dumps(surveys, ensure_ascii=False, indent=1), encoding="utf-8")
for key, s in sorted(surveys.items()):
    if not isinstance(s, dict):
        L += [f"## Survey {key}: no structured answer", ""]
        continue
    L += [f"## Survey {key}: {s.get('topic', '')}", "", f"**Best idea:** {s.get('best_idea_in_two_sentences', '')}", ""]
    for m in s.get("methods", []):
        L += [f"### {m.get('name')} [{m.get('verdict')}]", "", f"- What: {m.get('what_it_is')}", f"- Change here: {m.get('change_for_this_tool')}",
              f"- Small corpus: {m.get('fits_small_corpus')} | Exact names: {m.get('fits_exact_names')}", f"- One Mac: {m.get('runs_on_one_mac')}",
              f"- Build: {m.get('build_hours')} | Run cost: {m.get('cost_at_run_time')}", f"- Risks: {m.get('risks')}",
              f"- Test with no LLM: {m.get('test_with_no_llm')}", f"- Why: {m.get('why')}"]
        for e in m.get("evidence", []):
            L.append(f"  - Evidence ({e.get('year')}): {e.get('claim')} | {e.get('number')} | {e.get('setting')} | {e.get('source_title')} | {e.get('url')}")
        L.append("")
    L += [f"Notes: {s.get('notes', '')}", ""]
for label, r in sorted(results.items()):
    if label.startswith("deep:"):
        key = label.split(":", 1)[1]
        (OUT / f"deep_{key}.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
        if not isinstance(r, dict):
            L += [f"## Deep check {key}: no structured answer", ""]
            continue
        L += [f"## Deep check {key}: {r.get('method')}", "", f"**Verdict: {r.get('verdict')} (confidence {r.get('confidence')})**", "",
              f"- Recipe: {r.get('recipe')}", f"- Conditions for a gain here: {r.get('conditions_for_gain_here')}",
              f"- Expected effect here: {r.get('expected_effect_here')}", f"- New risks: {r.get('new_risks')}", f"- Kill test: {r.get('kill_test')}",
              "- Evidence for:"] + ev_lines(r.get("evidence_for")) + ["- Evidence against:"] + ev_lines(r.get("evidence_against")) + [f"- Notes: {r.get('notes')}", ""]
for label, r in sorted(results.items()):
    if label.startswith("scout:"):
        text = r if isinstance(r, str) else json.dumps(r, ensure_ascii=False, indent=1)
        (OUT / "scout_local_facts.md").write_text(text, encoding="utf-8")
        L += ["## Local scout: see scout_local_facts.md", ""]
        print("scout characters:", len(text))
    if label.startswith("check:"):
        (OUT / "check_verify_claims_b.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
        L += ["## Check of the claims of group b", "", "```json", json.dumps(r, ensure_ascii=False, indent=1), "```", ""]
    if label.startswith("judge:"):
        (OUT / "judge_opus.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
        print("judge keys:", sorted(r.keys()) if isinstance(r, dict) else type(r))
(OUT / "digest_c.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("digest characters:", len("\n".join(L)))
for key, s in sorted(surveys.items()):
    print("survey", key, [m.get("verdict") for m in (s or {}).get("methods", [])] if isinstance(s, dict) else s)
for label, r in sorted(results.items()):
    if label.startswith("deep:") and isinstance(r, dict):
        print(label, "|", r.get("verdict"), "|", r.get("confidence"))
