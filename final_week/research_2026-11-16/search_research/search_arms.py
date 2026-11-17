"""Search methods compared with no AI text model (exploratory, 16 November 2026).

What it does: for the 15 stories that have an answer key, it runs several search
methods over the documentation folder and counts how many of the needed names
(answer-key identifiers) stand in the text that each method selects.

It reads only. It writes two result files into the folder given as argv[1].
It calls no text-generation model. It uses the embedder and the reranker of the tool
(all-mpnet-base-v2, ms-marco-MiniLM-L-6-v2) from the local cache, and rank_bm25.
The answer key is never part of a query.

Run from coded_project/secreqgen:
  PYTHONPATH=src TOKENIZERS_PARALLELISM=false .venv/bin/python <this file> <output folder>
"""
import collections
import json
import os
import re
import sys
import time

os.environ["HF_HUB_OFFLINE"] = "1"
os.environ["TRANSFORMERS_OFFLINE"] = "1"
os.environ["TOKENIZERS_PARALLELISM"] = "false"
from pathlib import Path

import numpy as np
from rank_bm25 import BM25Okapi
from sentence_transformers import CrossEncoder, SentenceTransformer

from secreqgen.ingestion.chunker import ArchitectureAwareChunker, Section
from secreqgen.retrieval.retriever import SECURITY_KEYWORD_MAP

OUT = Path(sys.argv[1])
R = Path("/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases")
PROJ = ["mastodon", "keycloak", "bitwarden"]
BUDGETS = [3000, 4500, 6000]
PAGE_CAP = 2000
ch = ArchitectureAwareChunker()

# ---------------------------------------------------------------- data
stories, docs_dir = {}, {}
for p in PROJ:
    d = json.load(open(R / "study2" / p / "stories.json"))
    docs_dir[p] = R / d["docs_dir"]
    stories[p] = d["stories"]

CH = {}  # project -> list of chunk dicts (document order)
for p in PROJ:
    chunks = []
    for f in sorted(docs_dir[p].rglob("*.md")):
        rel = str(f.relative_to(docs_dir[p]))
        content = ch._strip_front_matter(f.read_text(errors="replace"))
        if not content.strip():
            continue
        secs = ch._parse_markdown_structure(content) or [Section("", 0, content, [])]
        for s in secs:
            for c in ch._chunk_section(s, rel, len(chunks)):
                chunks.append(dict(file=rel, text=c.content, tok=ch.count_tokens(c.content)))
    CH[p] = chunks
print("chunks:", {p: len(CH[p]) for p in PROJ}, "| files:", {p: len({c['file'] for c in CH[p]}) for p in PROJ})

# ---------------------------------------------------------------- queries
def q_old(s):
    """The query of the present tool (retriever.py:238-301), with the keyword order fixed (sorted)."""
    text = " ".join([s["title"].lower(), s["story"].lower(), " ".join(s["acceptance_criteria"]).lower()])
    found = set()
    for concept, kws in SECURITY_KEYWORD_MAP.items():
        if re.search(rf"\b{re.escape(concept)}\b", text, re.IGNORECASE):
            found.update(kws[:3])
    parts = []
    if found:
        parts.append("Security requirements: " + " ".join(sorted(found)))
    parts.append(f"Feature: {s['title']}")
    if s["acceptance_criteria"]:
        parts.append("Requirements: " + "; ".join(s["acceptance_criteria"]))
    return " ".join(parts)


def q_clean(s):
    """Title, story sentence and acceptance criteria. No keyword list."""
    return s["title"] + "\n" + s["story"] + "\n" + "; ".join(s["acceptance_criteria"])


# ---------------------------------------------------------------- word search (BM25)
STOP = set("""a an the of to and or in on for with is are be as that this it its by at from so i we you they he she
want wants must should shall can could may might will would when if then not no do does did each all any which who whom
what how why where there their them his her our your my me us into than too very only also both more most such own same
other some these those has have had having been being was were am but nor over under again once here about against between
through during before after above below up down out off further""".split())
TOKEN = re.compile(r"[A-Za-z0-9]+(?:[._\-/:][A-Za-z0-9]+)*")
CAMEL = re.compile(r"[A-Z]+(?![a-z])|[A-Z]?[a-z]+|[0-9]+")


def bm25_tokens(text, drop_stop=False):
    out = []
    for m in TOKEN.finditer(text):
        whole = m.group(0)
        low = whole.lower()
        out.append(low)
        parts = re.split(r"[._\-/:]", whole)
        sub = []
        for part in parts:
            pieces = CAMEL.findall(part)
            sub.extend(x.lower() for x in pieces) if len(pieces) > 1 else None
            if len(parts) > 1:
                sub.append(part.lower())
        out.extend(x for x in sub if x and x != low)
    if drop_stop:
        out = [t for t in out if t not in STOP]
    return out


# ---------------------------------------------------------------- models
t0 = time.time()
emb = SentenceTransformer("sentence-transformers/all-mpnet-base-v2")
ce = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")
print("models loaded in %.0f s; embedder max_seq_length=%s; reranker max_length=%s" % (
    time.time() - t0, emb.max_seq_length, ce.max_length))

EMB, BM, BMPAGE, FILES = {}, {}, {}, {}
for p in PROJ:
    t0 = time.time()
    EMB[p] = emb.encode([c["text"] for c in CH[p]], normalize_embeddings=True, batch_size=32, show_progress_bar=False)
    BM[p] = BM25Okapi([bm25_tokens(Path(c["file"]).stem + " " + c["text"]) for c in CH[p]])
    files = sorted({c["file"] for c in CH[p]})
    FILES[p] = files
    BMPAGE[p] = BM25Okapi([bm25_tokens(Path(f).stem + " " + "\n".join(c["text"] for c in CH[p] if c["file"] == f)) for f in files])
    print(p, "embedded and indexed in %.0f s" % (time.time() - t0))


def dense_rank(p, query):
    qv = emb.encode([query], normalize_embeddings=True, show_progress_bar=False)[0]
    sims = EMB[p] @ qv
    order = list(np.argsort(-sims, kind="stable"))
    return order, sims


def bm25_rank(p, query):
    sc = BM[p].get_scores(bm25_tokens(query, drop_stop=True))
    return list(np.argsort(-sc, kind="stable"))


def bm25_page_rank(p, query):
    sc = BMPAGE[p].get_scores(bm25_tokens(query, drop_stop=True))
    return [FILES[p][i] for i in np.argsort(-sc, kind="stable")]


def rrf(lists, k=60):
    score = collections.defaultdict(float)
    for lst in lists:
        for r, ci in enumerate(lst, 1):
            score[ci] += 1.0 / (k + r)
    return sorted(score, key=lambda ci: (-score[ci], ci))


CE_TIME = []


def ce_rank(p, query, cands):
    t0 = time.time()
    sc = ce.predict([(query, CH[p][ci]["text"]) for ci in cands], show_progress_bar=False)
    CE_TIME.append((len(cands), time.time() - t0))
    return [ci for ci, _ in sorted(zip(cands, sc), key=lambda x: -float(x[1]))]


# ---------------------------------------------------------------- selection
def sel_top(order, n=5):
    return list(order[:n])


def sel_sections(p, order, budget):
    out, used = [], 0
    for ci in order[:50]:
        t = CH[p][ci]["tok"]
        if used + t > budget:
            continue
        out.append(ci)
        used += t
    return out


def sel_pagefill(p, order, budget, cap=PAGE_CAP, page_order=None):
    order = list(order[:50])
    pages = []
    for ci in order:
        f = CH[p][ci]["file"]
        if f not in pages:
            pages.append(f)
    if page_order is not None:
        pages = list(page_order)
    out, used = [], 0
    for f in pages:
        ranked = [ci for ci in order if CH[p][ci]["file"] == f]
        rest = [ci for ci in range(len(CH[p])) if CH[p][ci]["file"] == f and ci not in ranked]
        page_used = 0
        for ci in ranked + rest:
            t = CH[p][ci]["tok"]
            if page_used + t > cap or used + t > budget:
                continue
            out.append(ci)
            used += t
            page_used += t
        if budget - used < 50:
            break
    return out


# ---------------------------------------------------------------- measures
def whole_token(name, text):
    left = r"(?<![A-Za-z0-9])" if name[0].isalnum() else ""
    right = r"(?![A-Za-z0-9_])" if name[-1].isalnum() else ""
    return re.search(left + re.escape(name) + right, text) is not None


def measure(p, s, text, tokens, files_tokens):
    ids = list(dict.fromkeys(s["fact_sheet"]["identifiers"]))
    sub = [n for n in ids if n in text]
    wt = [n for n in ids if whole_token(n, text)]
    src = {os.path.basename(x) for x in s["fact_sheet"]["source_files"] if x.endswith(".md")}
    off = None
    if src and tokens:
        off = sum(t for f, t in files_tokens if os.path.basename(f) not in src) / tokens
    return dict(n=len(ids), found=len(sub), found_whole=len(wt), tokens=tokens, off=off, missed=[n for n in ids if n not in sub])


def measure_sel(p, s, sel):
    text = "\n".join(CH[p][ci]["text"] for ci in sel)
    return dict(measure(p, s, text, sum(CH[p][ci]["tok"] for ci in sel), [(CH[p][ci]["file"], CH[p][ci]["tok"]) for ci in sel]),
                passages=len(sel), pages=len({CH[p][ci]["file"] for ci in sel}), files=sorted({CH[p][ci]["file"] for ci in sel}))


HDR = re.compile(r"^### \[(\d+)\] (.+?) > (.*?) \(Relevance: ([\d.]+)\)\s*$", re.M)


def stored_arm(p, s):
    fr = json.load(open(R / "study2b" / p / "qwen3_8_27b" / "retrieval_frozen.json"))
    ctx = fr[s["id"]]["context"]
    hs = list(HDR.finditer(ctx))
    docs = []
    for i, h in enumerate(hs):
        end = hs[i + 1].start() if i + 1 < len(hs) else len(ctx)
        body = ctx[h.start():end]
        second = body.split("\n")[1] if "\n" in body else ""
        if not second.startswith("### code search hit"):
            docs.append((h.group(2), body))
    text = "\n".join(b for _, b in docs)
    ft = [(f, ch.count_tokens(b)) for f, b in docs]
    m = measure(p, s, text, sum(t for _, t in ft), ft)
    return dict(m, passages=len(docs), pages=len({f for f, _ in docs}), files=sorted({f for f, _ in docs}))


# ---------------------------------------------------------------- run
RES = collections.OrderedDict()  # arm -> {story id -> measure}
POOL = collections.OrderedDict()  # pool name -> {story id -> names found in the pool text}
DETAIL = {}


def put(arm, sid, m):
    RES.setdefault(arm, {})[sid] = m


def pool(name, p, s, cands):
    text = "\n".join(CH[p][ci]["text"] for ci in cands)
    ids = list(dict.fromkeys(s["fact_sheet"]["identifiers"]))
    POOL.setdefault(name, {})[s["id"]] = sum(1 for n in ids if n in text)


for p in PROJ:
    for s in stories[p]:
        sid = s["id"]
        qo, qc = q_old(s), q_clean(s)
        put("A. present tool, stored passages (as it ran)", sid, stored_arm(p, s))

        d_old, sims_old = dense_rank(p, qo)
        cand = [ci for ci in d_old[:30] if sims_old[ci] >= 0.4]
        present = ce_rank(p, qo, cand)
        put("B. present method made again (old query, cut 0.4, 30 candidates, reranker, best 5)", sid, measure_sel(p, s, sel_top(present)))
        DETAIL.setdefault(sid, {})["old_candidates_under_0.4_in_top30"] = sum(1 for ci in d_old[:30] if sims_old[ci] < 0.4)

        d_new, sims_new = dense_rank(p, qc)
        cand = [ci for ci in d_new[:30] if sims_new[ci] >= 0.4]
        put("C. clean query only (cut 0.4, 30 candidates, reranker, best 5)", sid, measure_sel(p, s, sel_top(ce_rank(p, qc, cand))))
        DETAIL[sid]["clean_candidates_under_0.4_in_top30"] = sum(1 for ci in d_new[:30] if sims_new[ci] < 0.4)
        DETAIL[sid]["clean_candidates_under_0.4_in_top50"] = sum(1 for ci in d_new[:50] if sims_new[ci] < 0.4)

        b_new = bm25_rank(p, qc)
        hyb = rrf([d_new[:30], b_new[:30]])[:50]
        d50 = ce_rank(p, qc, d_new[:50])
        h50 = ce_rank(p, qc, hyb)
        allr = ce_rank(p, qc, list(range(len(CH[p]))))
        pages_bm25 = bm25_page_rank(p, qc)

        pool("dense, old query, 30", p, s, d_old[:30])
        pool("dense, clean query, 30", p, s, d_new[:30])
        pool("dense, clean query, 50", p, s, d_new[:50])
        pool("word search, clean query, 30", p, s, b_new[:30])
        pool("word search, clean query, 50", p, s, b_new[:50])
        pool("dense 30 + word search 30 merged", p, s, hyb)
        pool("whole folder (upper limit)", p, s, list(range(len(CH[p]))))

        firsts = collections.OrderedDict([
            ("D. dense 50, reranker", d50),
            ("E. dense + word search merged, reranker", h50),
            ("F. reranker over every section of the folder", allr),
            ("G. dense + word search merged, NO reranker", hyb),
            ("H. word search only, NO reranker", b_new[:50]),
            ("I. dense only, clean query, NO reranker", d_new[:50]),
        ])
        for name, order in firsts.items():
            put(f"{name} | best 5 sections", sid, measure_sel(p, s, sel_top(order)))
            for T in BUDGETS:
                put(f"{name} | sections to {T} tokens", sid, measure_sel(p, s, sel_sections(p, order, T)))
                put(f"{name} | page fill to {T} tokens", sid, measure_sel(p, s, sel_pagefill(p, order, T)))
        for T in BUDGETS:
            put(f"J. pages ranked by word search over whole pages | page fill to {T} tokens", sid,
                measure_sel(p, s, sel_pagefill(p, [], T, page_order=pages_bm25)))
            put(f"K. pages ranked by word search, sections inside ordered by the reranker | page fill to {T} tokens", sid,
                measure_sel(p, s, sel_pagefill(p, allr[:50], T, page_order=pages_bm25)))
            put(f"L. pages ranked by word search, whole pages with no page limit | page fill to {T} tokens", sid,
                measure_sel(p, s, sel_pagefill(p, [], T, cap=10**9, page_order=pages_bm25)))
        print("done", sid, flush=True)

# ---------------------------------------------------------------- report
TOTAL = {p: sum(len(dict.fromkeys(s["fact_sheet"]["identifiers"])) for s in stories[p]) for p in PROJ}
SID = {p: [s["id"] for s in stories[p]] for p in PROJ}
L = ["# Search methods compared with no AI text model (exploratory, 16 November 2026)", "",
     "Count: needed names (answer-key identifiers) that stand in the selected documentation text. "
     "Match rule: exact, case-sensitive substring (the rule of the scout). 15 stories, 167 names "
     f"(mastodon {TOTAL['mastodon']}, keycloak {TOTAL['keycloak']}, bitwarden {TOTAL['bitwarden']}). "
     "5 names stand in no documentation file, so 162 is the upper limit.", "",
     "| arm | mastodon | keycloak | bitwarden | all | whole-token count | mean tokens | mean passages | mean pages | text from other files (KC, BW) | stories better / equal / worse than A |",
     "|---|---|---|---|---|---|---|---|---|---|---|"]
base = RES["A. present tool, stored passages (as it ran)"]
summary = {}
for arm, per in RES.items():
    row = {}
    for p in PROJ:
        row[p] = sum(per[sid]["found"] for sid in SID[p])
    tot = sum(row.values())
    wt = sum(m["found_whole"] for m in per.values())
    mt = sum(m["tokens"] for m in per.values()) / len(per)
    mp = sum(m["passages"] for m in per.values()) / len(per)
    mg = sum(m["pages"] for m in per.values()) / len(per)
    offs = [m["off"] for sid, m in per.items() if m["off"] is not None]
    off = 100 * sum(offs) / len(offs) if offs else float("nan")
    better = sum(1 for sid in per if per[sid]["found"] > base[sid]["found"])
    equal = sum(1 for sid in per if per[sid]["found"] == base[sid]["found"])
    worse = sum(1 for sid in per if per[sid]["found"] < base[sid]["found"])
    summary[arm] = dict(row, all=tot, whole=wt, tokens=mt, passages=mp, pages=mg, off=off, better=better, equal=equal, worse=worse)
    L.append(f"| {arm} | {row['mastodon']} | {row['keycloak']} | {row['bitwarden']} | {tot} | {wt} | {mt:.0f} | {mp:.1f} | {mg:.1f} | {off:.0f}% | {better} / {equal} / {worse} |")
L += ["", "## Needed names inside the candidate lists (before the selection)", "",
      "| candidate list | mastodon | keycloak | bitwarden | all |", "|---|---|---|---|---|"]
pool_summary = {}
for name, per in POOL.items():
    row = {p: sum(per[sid] for sid in SID[p]) for p in PROJ}
    pool_summary[name] = dict(row, all=sum(row.values()))
    L.append(f"| {name} | {row['mastodon']} | {row['keycloak']} | {row['bitwarden']} | {sum(row.values())} |")
L += ["", "## Each story, for the main arms (names found / names needed)", ""]
main_arms = [a for a in RES if a.startswith("A.") or a.startswith("B.") or a.startswith("C.") or "4500" in a]
L.append("| story | needed | " + " | ".join(a.split(".")[0] + ("" if "|" not in a else " " + a.split("|")[1].strip().replace(" to 4500 tokens", "")) for a in main_arms) + " |")
L.append("|---|---|" + "---|" * len(main_arms))
for p in PROJ:
    for sid in SID[p]:
        L.append(f"| {sid} | {base[sid]['n']} | " + " | ".join(str(RES[a][sid]["found"]) for a in main_arms) + " |")
L += ["", "Arm letters: " + "; ".join(sorted({a.split('|')[0].strip() for a in RES})), ""]
L += ["## Candidates under the 0.4 cut (count in the dense list)", "", "| story | old query, in best 30 | clean query, in best 30 | clean query, in best 50 |", "|---|---|---|---|"]
for p in PROJ:
    for sid in SID[p]:
        d = DETAIL[sid]
        L.append(f"| {sid} | {d['old_candidates_under_0.4_in_top30']} | {d['clean_candidates_under_0.4_in_top30']} | {d['clean_candidates_under_0.4_in_top50']} |")
n_all = [t for n, t in CE_TIME if n > 60]
L += ["", "Reranker time over every section of one folder: median %.1f s, longest %.1f s (%d runs)." % (
    float(np.median(n_all)), max(n_all), len(n_all)) if n_all else "", ""]
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "arms_no_model.md").write_text("\n".join(L) + "\n", encoding="utf-8")
(OUT / "arms_no_model.json").write_text(json.dumps(dict(summary=summary, pool=pool_summary, per_story=RES, detail=DETAIL,
                                                         chunks={p: len(CH[p]) for p in PROJ}), ensure_ascii=False, indent=1), encoding="utf-8")
print("\n".join(L[:60]))
