"""Build the reading files for the Opus agent of rule (3): the judged requirements of round 2.

It reads only the run r2_designs (10 development stories) and the judgments of its one Sonnet judge.
It writes only into the scratch folder opus_r2/. It changes no file of the run.
"""
import collections
import json
import re
from pathlib import Path

RUN = Path("/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/tuning/r2_designs")
SP = Path("/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/build_lab")
OUT = SP / "opus_r2"
(OUT / "prompts").mkdir(parents=True, exist_ok=True)

V2 = ["v2_passage_notes", "v2_core", "v2_names_first", "v2_evidence_first", "v2_contrast_example", "v2_by_criterion", "v2_obligations"]
ALL = ["v0_old", "t_drop_hits"] + V2

key = json.load(open(RUN / "judging/j1/private/key.json", encoding="utf-8"))
judg = json.load(open(SP / "judgments_r2_designs_j1.json", encoding="utf-8"))
rows = {}
for story, seats in judg.items():
    for seat, rr in seats.items():
        for r in rr:
            rows[r["qid"]] = r
texts = {}
for p in sorted((RUN / "judging/j1/batches").glob("*.json")):
    b = json.load(open(p, encoding="utf-8"))
    for it in b["items"]:
        texts[it["qid"]] = it["text"]

missing = [q for q in key if q not in rows]
print("items in the key:", len(key), "| with a label:", len(rows), "| with no label:", len(missing))

# ---------------------------------------------------------------- 1. summary table
cnt = collections.defaultdict(collections.Counter)
kinds = collections.defaultdict(collections.Counter)
by_story = collections.defaultdict(collections.Counter)
for q, k in key.items():
    r = rows.get(q)
    if not r:
        continue
    cnt[(k["version"], k["model"])][r["label"]] += 1
    cnt[(k["version"], "both")][r["label"]] += 1
    by_story[(k["version"], k["story_id"])][r["label"]] += 1
    if r["label"] == "U":
        kinds[k["version"]][r.get("kind") or "?"] += 1

L = ["# Round 2 of the prompt loop: summary of the labels of the one Sonnet judge", "",
     "S = specific and supported. G = generic. U = wrong or not supported. 120 requirements for each version (6 for each story and model).", "",
     "| version | model | S | G | U |", "|---|---|---|---|---|"]
for v in ALL:
    for m in ("qwen3.8:27b", "gemma4:26b", "both"):
        c = cnt[(v, m)]
        L.append(f"| {v} | {m} | {c['S']} | {c['G']} | {c['U']} |")
L += ["", "## Kinds of U for each version", "", "| version | " + " | ".join(["unsupported_detail", "wrong_purpose_or_case", "name_not_found", "wrong_fact", "wrong_name_form", "not_usable"]) + " |", "|---|---|---|---|---|---|---|"]
for v in ALL:
    L.append(f"| {v} | " + " | ".join(str(kinds[v][x]) for x in ["unsupported_detail", "wrong_purpose_or_case", "name_not_found", "wrong_fact", "wrong_name_form", "not_usable"]) + " |")
stories = sorted({k["story_id"] for k in key.values()})
L += ["", "## S, G, U for each story (both models together, 12 requirements for each cell)", "", "| story | " + " | ".join(ALL) + " |", "|---|" + "---|" * len(ALL)]
for s in stories:
    L.append(f"| {s} | " + " | ".join("{S}/{G}/{U}".format(S=by_story[(v, s)]["S"], G=by_story[(v, s)]["G"], U=by_story[(v, s)]["U"]) for v in ALL) + " |")
(OUT / "summary.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def block(q, full=True):
    k, r = key[q], rows[q]
    head = f"### {q} | {k['story_id']} | {k['version']} | {k['model']} | repeat {k['repeat']} | requirement {k['requirement_index']}"
    judge = f"Judge: label {r['label']}, kind {r.get('kind')}, doubt {r.get('doubt')}. Claim checked: {r.get('claim') or '(none)'} | Why: {r.get('why')}"
    t = texts[q] if full else texts[q][:500]
    return head + "\n\n" + judge + "\n\n" + t.strip() + "\n"


# ---------------------------------------------------------------- 2. each U item of the seven short versions
L = ["# Round 2: each requirement of the seven short versions that the judge labelled U", ""]
n_u = 0
for v in V2:
    qs = [q for q, k in key.items() if k["version"] == v and rows.get(q, {}).get("label") == "U"]
    L += [f"## {v}: {len(qs)} of 120", ""]
    for q in sorted(qs):
        L.append(block(q))
        n_u += 1
(OUT / "u_items_short_versions.md").write_text("\n".join(L) + "\n", encoding="utf-8")

# ---------------------------------------------------------------- 3. the G items of the two leading versions
L = ["# Round 2: each requirement of v2_passage_notes and v2_core that the judge labelled G (generic)", ""]
n_g = 0
for v in ("v2_passage_notes", "v2_core"):
    qs = [q for q, k in key.items() if k["version"] == v and rows.get(q, {}).get("label") == "G"]
    L += [f"## {v}: {len(qs)} of 120", ""]
    for q in sorted(qs):
        L.append(block(q))
        n_g += 1
(OUT / "g_items_two_leading_versions.md").write_text("\n".join(L) + "\n", encoding="utf-8")

# ---------------------------------------------------------------- 4. what the old prompt wrote correctly (S) and wrongly (U)
L = ["# Round 2: the requirements of v0_old and t_drop_hits with label S or U", "",
     "Use: see which specific and supported content the old prompt wrote that the short versions do not write.", ""]
for v in ("v0_old", "t_drop_hits"):
    for lab in ("S", "U"):
        qs = [q for q, k in key.items() if k["version"] == v and rows.get(q, {}).get("label") == lab]
        L += [f"## {v}, label {lab}: {len(qs)} of 120", ""]
        for q in sorted(qs):
            L.append(block(q))
(OUT / "old_prompt_s_and_u_items.md").write_text("\n".join(L) + "\n", encoding="utf-8")

# ---------------------------------------------------------------- 5. the S items of the two leading versions (short)
L = ["# Round 2: the requirements of v2_passage_notes and v2_core with label S", ""]
for v in ("v2_passage_notes", "v2_core"):
    qs = [q for q, k in key.items() if k["version"] == v and rows.get(q, {}).get("label") == "S"]
    L += [f"## {v}: {len(qs)} of 120", ""]
    for q in sorted(qs):
        L.append(block(q))
(OUT / "s_items_two_leading_versions.md").write_text("\n".join(L) + "\n", encoding="utf-8")

# ---------------------------------------------------------------- 6. prompts as sent, and the passage notes of the answers
stats = []
n_prompts = 0
for rec_file in sorted(RUN.glob("*/*/records.jsonl")):
    for line in open(rec_file, encoding="utf-8"):
        d = json.loads(line)
        v, s, m, rep = d.get("config_id"), d.get("story_id"), d.get("model"), d.get("run")
        if v in ("v2_passage_notes", "v0_old") and rep == 1 and not d.get("error"):
            name = f"{s}__{m.replace(':', '_')}__{v}.txt"
            (OUT / "prompts" / name).write_text(
                "===== SYSTEM PROMPT =====\n" + (d.get("prompt_system") or "") + "\n===== USER PROMPT =====\n" + (d.get("prompt_user_sent") or "") + "\n===== RAW ANSWER OF THE MODEL =====\n" + (d.get("raw_reply") or ""),
                encoding="utf-8")
            n_prompts += 1
        if v == "v2_passage_notes" and not d.get("error"):
            user = d.get("prompt_user_sent") or ""
            n_pass = len(re.findall(r"^### \[\d+\]", user, flags=re.M))
            raw = (d.get("raw_reply") or "").strip()
            raw = re.sub(r"^```(?:json)?\s*", "", raw)
            raw = re.sub(r"\s*```\s*$", "", raw)
            fits = collections.Counter()
            n_notes = None
            try:
                obj = json.loads(raw)
                notes = obj.get("passage_notes") or []
                n_notes = len(notes)
                for n in notes:
                    fits[str(n.get("fits_story")).strip().lower()] += 1
            except Exception:
                pass
            stats.append((s, m, rep, n_pass, n_notes, fits["yes"], fits["partly"], fits["no"], d.get("n_requirements")))
L = ["# Round 2, version v2_passage_notes: the notes that the model wrote for the passages", "",
     "| story | model | repeat | passages in the prompt | notes written | yes | partly | no | requirements |", "|---|---|---|---|---|---|---|---|---|"]
tot = collections.Counter()
for row in sorted(stats):
    L.append("| " + " | ".join(str(x) for x in row) + " |")
    tot[(row[1], "passages")] += row[3]
    tot[(row[1], "yes")] += row[5]
    tot[(row[1], "partly")] += row[6]
    tot[(row[1], "no")] += row[7]
    tot[(row[1], "answers")] += 1
    tot[(row[1], "notes_missing")] += 1 if row[4] is None else 0
L += ["", "## Totals", ""]
for m in ("qwen3.8:27b", "gemma4:26b"):
    L.append(f"- {m}: {tot[(m, 'answers')]} answers, {tot[(m, 'passages')]} passages; notes: yes {tot[(m, 'yes')]}, partly {tot[(m, 'partly')]}, no {tot[(m, 'no')]}; answers where the notes could not be read: {tot[(m, 'notes_missing')]}")
(OUT / "passage_notes_stats.md").write_text("\n".join(L) + "\n", encoding="utf-8")

print("U items of the short versions:", n_u, "| G items of the two leading versions:", n_g, "| prompt files:", n_prompts)
for m in ("qwen3.8:27b", "gemma4:26b"):
    print(m, {k[1]: v for k, v in tot.items() if k[0] == m})
for p in sorted(OUT.glob("*.md")):
    print(p.name, p.stat().st_size)
