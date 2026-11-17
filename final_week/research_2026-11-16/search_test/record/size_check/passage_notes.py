"""What do the AI models themselves say about each passage? Read only, no model.
The prompt asks the model to mark each passage: fits the story "yes", "partly" or "no" (passage notes).
Run from coded_project/secreqgen with PYTHONPATH=src:scripts."""
import collections, json, re, statistics as st
import tiktoken
from tuning_lib import lab_measures as L
from tuning_lib.passages import split_context
from tuning_lib.paths import TUNING_ROOT
from tuning_lib.prompts import PromptBuilder
from tuning_lib.xproject import XProjectBuilder

enc = tiktoken.get_encoding("cl100k_base")
CITE = re.compile(r"[Pp]assages?\s+(\d+(?:\s*(?:,|and|&|or|to|-|–)\s*(?:passages?\s+)?\d+)*)")
NAME = {"v3_pn_render_fact_hits": "old search", "s1_word_3000": "word 3,000", "s1_both_3000": "emb+words 3,000", "s1_both_4500": "emb+words 4,500"}

def cited(text):
    out = set()
    for m in CITE.finditer(text):
        out.update(int(x) for x in re.findall(r"\d+", m.group(1)))
    return out

def notes_of(raw):
    try:
        data = json.loads(raw)
    except Exception:
        i, j = raw.find("{"), raw.rfind("}")
        try:
            data = json.loads(raw[i:j + 1])
        except Exception:
            return None
    notes = data.get("passage_notes") if isinstance(data, dict) else None
    if not isinstance(notes, list):
        return None
    out = {}
    for n in notes:
        if isinstance(n, dict) and isinstance(n.get("passage"), int):
            out[n["passage"]] = str(n.get("fits_story", "")).strip().lower()
    return out

def run(run_name, builder):
    recs = [json.loads(l) for p in sorted((TUNING_ROOT / run_name).glob("*/*/records.jsonl")) for l in open(p, encoding="utf-8")]
    cache = {}
    fit_n = collections.defaultdict(collections.Counter); fit_tok = collections.defaultdict(collections.Counter)
    cite_by_fit = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0]))
    votes = collections.defaultdict(lambda: collections.defaultdict(list)); toks = collections.defaultdict(dict)
    note_tokens = collections.defaultdict(list); no_notes = collections.Counter(); answers = collections.Counter()
    for r in recs:
        if not r.get("requirements"): continue
        v = r["config_id"]; answers[v] += 1
        k = (r["story_id"], r["model"], v)
        if k not in cache:
            ps = []
            for p in split_context(builder.build(*k).block):
                head = p.text.split("\n", 1)[0]
                ps.append({"kind": p.kind, "title": re.sub(r" \(Relevance: [0-9.]+\)$", "", re.sub(r"^### \[\d+\] ", "", head)), "tokens": len(enc.encode(p.text))})
            cache[k] = ps
        ps = cache[k]
        notes = notes_of(r.get("raw_reply") or "")
        if notes is None:
            no_notes[v] += 1; continue
        try:
            raw = json.loads(r["raw_reply"]) if r["raw_reply"].lstrip().startswith("{") else None
        except Exception:
            raw = None
        if raw and isinstance(raw.get("passage_notes"), list):
            note_tokens[v].append(len(enc.encode(json.dumps(raw["passage_notes"], indent=2))))
        c = set()
        for req in r["requirements"]:
            c |= cited(L.requirement_text(req))
        for i, p in enumerate(ps, start=1):
            if p["kind"] != "doc": continue
            f = notes.get(i, "missing")
            f = f if f in ("yes", "partly", "no") else "missing"
            fit_n[v][f] += 1; fit_tok[v][f] += p["tokens"]
            cite_by_fit[v][f][0] += 1; cite_by_fit[v][f][1] += (i in c)
            votes[(r["story_id"], v)][p["title"]].append(f); toks[(r["story_id"], v)][p["title"]] = p["tokens"]
    print(f"\n######## run {run_name}")
    print("how the model marks the documentation passages (share of passages | share of the passage text):")
    for v in NAME:
        if v not in fit_n: continue
        n = sum(fit_n[v].values()); t = sum(fit_tok[v].values())
        print(f"   {NAME[v]:18s} " + " | ".join(f"{f}: {100*fit_n[v][f]/n:3.0f}% of passages, {100*fit_tok[v][f]/t:3.0f}% of text" for f in ("yes", "partly", "no", "missing")) + f" | answers with no notes: {no_notes[v]} of {answers[v]}")
    print("share of passages that the same answer cites, by its own mark:")
    for v in NAME:
        if v not in fit_n: continue
        print(f"   {NAME[v]:18s} " + " | ".join(f"{f}: {100*x[1]/x[0]:3.0f}%" for f in ("yes", "partly", "no") for x in [cite_by_fit[v][f]] if x[0]))
    print("over the 6 answers of a story: text in passages that 5 or 6 answers mark 'no' | that no answer marks 'yes':")
    for v in NAME:
        if v not in fit_n: continue
        a, b = [], []
        for (sid, vv), d in votes.items():
            if vv != v: continue
            tot = sum(toks[(sid, vv)].values())
            a.append(sum(toks[(sid, vv)][t] for t, fs in d.items() if sum(f == "no" for f in fs) >= max(1, len(fs) - 1)) / tot)
            b.append(sum(toks[(sid, vv)][t] for t, fs in d.items() if not any(f == "yes" for f in fs)) / tot)
        print(f"   {NAME[v]:18s} {100*st.mean(a):5.1f}% | {100*st.mean(b):5.1f}%")
    print("tokens of the passage notes in one answer:", {NAME[v]: round(st.mean(x)) for v, x in note_tokens.items()})

run("s1b_search", PromptBuilder())
run("x2_mattermost_search", XProjectBuilder(("mattermost",)))
