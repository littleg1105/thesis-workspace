"""Independent check of thesis/numbers/numbers.json.

This script computes each number of numbers.json again from the raw files and
compares. It does NOT import thesis/numbers/stats.py, the modules in
thesis/numbers/sections/, or scripts/analyze_study2.py. All code is new. One
exception: the open screen of lock 6.6 imports scripts/study2_names.py, because
the lock names its functions (extract_names, requirement_text,
ProjectSources.lookup) as the definition of that screen.

Methods
- Study 2 outcome: lab notebook section 14 and thesis/analysis_lock.md
  section 4, from the raw records.jsonl files. Rates, differences and p-values
  are exact fractions (fractions.Fraction), so a zero and a tie are exact.
- Exact Wilcoxon test: own enumeration of all 2^n sign patterns, zero
  differences dropped, mean ranks for ties. Where there is no zero and no tie,
  the p-value is also compared with scipy.stats.wilcoxon(method="exact").
- May matrix: own computation from the raw run files, compared also with the
  fields of each multi_run_report.json.
- Study 2 sensitivity rows V1 to V4, coverage table and open screen (lock
  section 6): function sensitivity(). Own match rules (case-insensitive,
  whole token of lock 6.2), own V3 and V4 identifier lists, own coverage counts.
- Facts: each named source is read again with own code.
- Keys of sections/extras.py (fact.audit.top_cosine_*, fact.judge.*, may.count.*,
  probe.*, s2.summary.* and others): functions later_*(). They parse the cited
  tables and lines again, recount the raw runs, and take the Study 2 summaries
  from the check's own cell values. doc_line_check() confirms that a cited line
  holds the value (a note, not a key).
- Display strings: own rounding with the decimal module (half to even on the
  exact value, lock section 3.5 and its change line of 14 November 2026).

On screen the script prints only counts. The details go to check_report.md
(sealed). Exit code 1 when a key differs.

Usage (from the workspace root)
  coded_project/secreqgen/.venv/bin/python thesis/numbers/check_numbers.py
"""

from __future__ import annotations

import glob
import hashlib
import itertools
import json
import math
import os
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from decimal import ROUND_HALF_EVEN, Decimal, getcontext
from fractions import Fraction as Fr
from pathlib import Path

getcontext().prec = 80

THESIS = Path("/Users/georgeg/Documents/Uni Docs/Thesis")
HERE = THESIS / "thesis" / "numbers"
CASES = THESIS / "coded_project" / "real_test_cases"
SEC = THESIS / "coded_project" / "secreqgen"
S2 = CASES / "study2"
NUMBERS = HERE / "numbers.json"
REPORT = HERE / "check_report.md"
SEAL = ("SEALED: do not open this file before the 60 review labels are locked "
        "(rule 1 of MASTER_PLAN_2026-11-14.md). It holds Study 2 results.")
EM = "\u2014"
TOL = 1e-9

EXP: dict[str, dict] = {}       # key -> {"value": ..., "display": ...}
NOT_CHECKABLE: dict[str, str] = {}
NOTES: list[str] = []           # cross-checks that are not keys
DECISIONS: list[str] = []       # analyzer and registration disagree


def put(key, value, display):
    assert key not in EXP, f"check: duplicate key {key}"
    EXP[key] = {"value": value, "display": display}


# =========================================================================== #
# Rounding and display (own code, lock 3.5)
# =========================================================================== #
def _dec(x) -> Decimal:
    if isinstance(x, Decimal):
        return x
    if isinstance(x, Fr):
        return Decimal(x.numerator) / Decimal(x.denominator)
    if isinstance(x, int):
        return Decimal(x)
    return Decimal(float(x))  # exact binary value of the float


def rnd(x, places: int) -> str:
    """Round the exact value, half to even, and give the plain text (no -0)."""
    q = _dec(x).quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_EVEN)
    if q == 0:
        q = abs(q)
    return f"{q:f}"


def commas(s: str) -> str:
    neg = s.startswith("-")
    s = s.lstrip("-")
    whole, _, frac = s.partition(".")
    groups = []
    while len(whole) > 3:
        groups.insert(0, whole[-3:])
        whole = whole[:-3]
    groups.insert(0, whole)
    out = ",".join(groups) + ("." + frac if frac else "")
    return ("-" if neg else "") + out


def d_rate(x) -> str:
    return rnd(_dec(x) * 100, 1) + "%"


def d_pp(x_pp) -> str:
    s = rnd(x_pp, 1)
    if Decimal(s) == 0:
        return "0.0 pp"
    return ("+" + s if not s.startswith("-") else s) + " pp"


def d_ptext(p) -> str:
    return "p < 0.0001" if _dec(p) < Decimal("0.0001") else "p = " + rnd(p, 4)


def d_p_full(w, exploratory=False) -> str:
    """Lock 3.3 and 3.5."""
    if w["n_used"] == 0:
        s = "p = 1.0000, all differences are zero"
    elif w["p"] == w["p_min"]:
        if w["n_zero"] == 0:
            what = f"{w['n_used']} stories"
        elif w["n_used"] == 1:
            what = "1 non-zero difference"  # singular form (display rule of 14 November 2026)
        else:
            what = f"{w['n_used']} non-zero differences"
        s = f"{d_ptext(w['p'])}, the smallest value that {what} can give"
    else:
        s = d_ptext(w["p"])
    if exploratory:
        s += " (exploratory, added after the results were read)"
    return s


def d_dz(x) -> str:
    return "not defined" if x is None else rnd(x, 2)


def d_half(x) -> str:
    """A number that is a whole number or ends in .5 (rank sums, medians)."""
    f = Fr(x) if not isinstance(x, Fr) else x
    if f.denominator == 1:
        return str(f.numerator)
    return rnd(f, 1)


def no_em(s: str) -> str:
    return s.replace(f" {EM} ", ": ").replace(EM, ", ")


# =========================================================================== #
# Statistics (own code)
# =========================================================================== #
def wilcoxon_exact_fr(diffs: list[Fr]) -> dict:
    """Exact two-sided signed-rank test on exact fractions."""
    nz = [d for d in diffs if d != 0]
    n = len(nz)
    w = {"n_total": len(diffs), "n_used": n, "n_zero": len(diffs) - n,
         "n_pos": sum(1 for d in nz if d > 0), "n_neg": sum(1 for d in nz if d < 0),
         "w_plus": Fr(0), "w_minus": Fr(0), "p": Fr(1), "p_min": Fr(1) if n == 0 else min(Fr(1), Fr(2, 2 ** n)),
         "ties": False}
    if n == 0:
        return w
    absd = sorted(abs(d) for d in nz)
    rank = {}
    for v in set(absd):
        pos = [i + 1 for i, a in enumerate(absd) if a == v]
        rank[v] = Fr(sum(pos), len(pos))
        if len(pos) > 1:
            w["ties"] = True
    r = [rank[abs(d)] for d in nz]
    wp = sum((ri for ri, d in zip(r, nz) if d > 0), Fr(0))
    wm = sum((ri for ri, d in zip(r, nz) if d < 0), Fr(0))
    total = sum(r, Fr(0))
    center = total / 2
    dev = abs(wp - center)
    r2 = [int(2 * ri) for ri in r]  # doubled ranks are whole numbers
    c2 = int(2 * center)
    dev2 = 2 * dev
    hits = 0
    for signs in itertools.product((0, 1), repeat=n):
        s = sum(x for x, g in zip(r2, signs) if g)
        if abs(s - c2) >= dev2:
            hits += 1
    w.update(w_plus=wp, w_minus=wm, p=Fr(hits, 2 ** n))
    return w


def to_fr_with_tol(xs: list[float]) -> list[Fr]:
    """Floats to fractions; a value within TOL of 0 becomes 0, and absolute values
    within TOL of the first value of their group become that value (lock 3.1)."""
    out = [Fr(0) if abs(x) <= TOL else Fr(x) for x in xs]
    order = sorted(range(len(out)), key=lambda i: abs(out[i]))
    i = 0
    while i < len(order):
        base = abs(out[order[i]])
        j = i
        while j + 1 < len(order) and abs(out[order[j + 1]]) - base <= TOL:
            j += 1
        for k in range(i, j + 1):
            v = out[order[k]]
            if v != 0:
                out[order[k]] = base if v > 0 else -base
        i = j + 1
    return out


def mean_fr(xs):
    xs = list(xs)
    return sum(xs, Fr(0)) / len(xs)


def dz_of(diffs) -> Decimal | None:
    """Mean / sample standard deviation, zeros included. None if not defined."""
    d = [Fr(x) for x in diffs]
    if len(d) < 2:
        return None
    m = mean_fr(d)
    var = sum(((x - m) ** 2 for x in d), Fr(0)) / (len(d) - 1)
    if var == 0 or math.sqrt(float(var)) <= TOL:
        return None
    return _dec(m) / _dec(var).sqrt()


def scipy_exact_p(diffs_float) -> float | None:
    try:
        from scipy.stats import wilcoxon
    except ImportError:
        return None
    return float(wilcoxon(diffs_float, zero_method="wilcox", alternative="two-sided", method="exact").pvalue)


SCIPY_CMP = {"compared": 0, "differ": []}


def contrast_expect(prefix, diffs: list[Fr], labels: list[str], pooled: bool):
    w = wilcoxon_exact_fr(diffs)
    if w["n_zero"] == 0 and not w["ties"] and w["n_used"] > 0:
        sp = scipy_exact_p([float(d) for d in diffs])
        if sp is not None:
            SCIPY_CMP["compared"] += 1
            if abs(sp - float(w["p"])) > 1e-12:
                SCIPY_CMP["differ"].append(prefix)
    dz = dz_of(diffs)
    m = mean_fr(diffs) * 100
    put(f"{prefix}.mean_pp", m, d_pp(m))
    put(f"{prefix}.p", w["p"], d_p_full(w, exploratory=pooled))
    put(f"{prefix}.p_min", w["p_min"], d_ptext(w["p_min"]))
    put(f"{prefix}.dz", dz, d_dz(dz))
    for f in ("n_pos", "n_zero", "n_neg", "n_used"):
        put(f"{prefix}.{f}", w[f], str(w[f]))
    put(f"{prefix}.w_plus", w["w_plus"], d_half(w["w_plus"]))
    put(f"{prefix}.w_minus", w["w_minus"], d_half(w["w_minus"]))
    put(f"{prefix}.per_story", [[s, d * 100] for s, d in zip(labels, diffs)],
        "; ".join(f"{s}: {d_pp(d * 100)}" for s, d in zip(labels, diffs)))
    return w


# =========================================================================== #
# Study 2
# =========================================================================== #
S2_PROJECTS = ["mastodon", "keycloak", "bitwarden"]
S2_MODELS = {"qwen": ("qwen3.8:27b", "qwen3_8_27b"), "gemma": ("gemma4:26b", "gemma4_26b")}
S2_CONTRASTS = [("c_minus_b", "C", "B"), ("b_minus_a", "B", "A"), ("d_minus_b", "D", "B")]


def req_text_own(q: dict) -> str:
    """Lock 4.2: title, description, rationale, implementation_notes, and each item
    of acceptance_criteria and source_references."""
    parts = []
    for f in ("title", "description", "rationale", "implementation_notes"):
        v = q.get(f)
        if v is None:
            continue
        parts.append(v if isinstance(v, str) else "\n".join(map(str, v)) if isinstance(v, list) else str(v))
    for f in ("acceptance_criteria", "source_references"):
        for item in q.get(f) or []:
            parts.append(str(item))
    return "\n".join(parts)


def sha_text(t: str) -> str:
    return hashlib.sha256(t.encode("utf-8")).hexdigest()


def study2():
    all_lines_ts = []
    tot = dict(lines=0, kept=0, err_kept=0, err_lines=0, reqs=0, retries=0, empty=0)
    per_model_arm = {mk: {a: {"gen": 0, "req": 0} for a in "ABCD"} for mk in S2_MODELS}
    pooled = {mk: {c[0]: ([], []) for c in S2_CONTRASTS} for mk in S2_MODELS}
    manifests = {}
    story_ids = set()
    prov_bad = []
    c_join_vs_json = []  # arm C: plain token list vs json.dumps rendering

    for proj in S2_PROJECTS:
        sj = json.loads((S2 / proj / "stories.json").read_text(encoding="utf-8"))
        sheets = {s["id"]: s["fact_sheet"] for s in sj["stories"]}
        story_ids |= {(proj, s) for s in sheets}
        for mk, (mname, slug) in S2_MODELS.items():
            rd = S2 / proj / "results" / slug
            man = json.loads((rd / "manifest.json").read_text(encoding="utf-8"))
            manifests[(mk, proj)] = man
            frozen = json.loads((rd / "retrieval_frozen.json").read_text(encoding="utf-8"))
            corpus = (rd / "corpus_D.txt").read_text(encoding="utf-8") if (rd / "corpus_D.txt").exists() else None
            if corpus is not None and man.get("corpus_sha256") and sha_text(corpus) != man["corpus_sha256"]:
                prov_bad.append(f"{proj}/{slug}: corpus_D.txt hash differs from manifest corpus_sha256")
            raw = [x for x in (rd / "records.jsonl").read_text(encoding="utf-8").split("\n") if x.strip()]
            lines = [json.loads(x) for x in raw]
            kept = {}
            for r in lines:
                kept[(r["story_id"], r["arm"], int(r["run"]))] = r
            tot["lines"] += len(lines)
            tot["kept"] += len(kept)
            tot["err_lines"] += sum(1 for r in lines if r.get("error"))
            tot["err_kept"] += sum(1 for r in kept.values() if r.get("error"))
            all_lines_ts += [r["ts"] for r in lines]

            # score each kept record
            story_vals = {}   # (arm, sid) -> list of dicts
            for (sid, arm, run), r in sorted(kept.items()):
                if r.get("error"):
                    continue
                if arm in ("B", "C") and r.get("doc_context_sha256") != frozen[sid].get("context_sha256"):
                    prov_bad.append(f"{proj}/{slug} {sid} {arm} run {run}: doc_context_sha256 differs from the frozen context")
                if arm in ("B", "C") and sha_text(frozen[sid]["context"]) != frozen[sid].get("context_sha256"):
                    prov_bad.append(f"{proj}/{slug} {sid}: frozen context hash differs")
                ids = [i for i in sheets[sid]["identifiers"] if i]
                given = {i for i in ids if i in r["prompt_system"] or i in r["prompt_user_non_doc"]}
                pool = [i for i in ids if i not in given]
                if arm == "A":
                    doc = ""
                elif arm == "B":
                    doc = frozen[sid]["context"]
                elif arm == "C":
                    toks = r.get("extracted_tokens") or []
                    doc = "\n".join(toks) + "\n" + frozen[sid]["context"]
                    alt = json.dumps(toks) + "\n" + frozen[sid]["context"]
                else:
                    doc = corpus
                reqs = r.get("requirements") or []
                hits, cited = [], set()
                for q in reqs:
                    t = req_text_own(q)
                    c = {i for i in pool if i in t}
                    hits.append(1 if c else 0)
                    cited |= c
                rv = Fr(sum(hits), len(hits)) if hits else Fr(0)
                sup = set() if arm == "A" else {i for i in cited if i in doc}
                if arm == "C":
                    sup_alt = {i for i in cited if i in alt}
                    if sup_alt != sup:
                        c_join_vs_json.append(f"{proj}/{slug} {sid} run {run}")
                story_vals.setdefault((arm, sid), []).append({
                    "v": rv, "sup": len(sup), "abs": len(cited - sup), "n_req": len(reqs),
                    "pt": r["prompt_tokens"], "ct": r["completion_tokens"],
                    "sec": Decimal(repr(r["latency_ms"])) / 1000,
                })

            pre = f"s2.{mk}.{proj}"
            arms_run = sorted({a for a, _ in story_vals})
            per_story = {}  # arm -> {sid: Fr}
            for arm in "ABCD":
                a = arm.lower()
                recs_arm = [r for (s, ar, _), r in kept.items() if ar == arm]
                if arm not in arms_run:
                    reason = man.get("arm_D_skipped_reason")
                    if recs_arm or arm != "D":
                        NOTES.append(f"{pre}: arm {arm} has records but no successful one")
                    put(f"{pre}.rate.{a}", "not run", "not run (corpus too large, as registered)")
                    if not reason:
                        NOTES.append(f"{pre}: arm {arm} not run, but the manifest gives no skip reason")
                    continue
                sids = sorted(s for ar, s in story_vals if ar == arm)
                sv = {s: mean_fr(x["v"] for x in story_vals[(arm, s)]) for s in sids}
                per_story[arm] = sv
                rate = mean_fr(sv.values())
                put(f"{pre}.rate.{a}", rate, d_rate(rate))
                put(f"{pre}.rate_per_story.{a}", [[s, sv[s]] for s in sids],
                    "; ".join(f"{s}: {d_rate(sv[s])}" for s in sids))
                ok = [r for r in recs_arm if not r.get("error")]
                err = [r for r in recs_arm if r.get("error")]
                n_req = sum(len(r.get("requirements") or []) for r in ok)
                n_retry = sum(max(0, len(r.get("llm_calls") or []) - 1) for r in recs_arm)
                tot["reqs"] += n_req
                tot["retries"] += n_retry
                tot["empty"] += sum(1 for r in ok if not (r.get("requirements") or []))
                per_model_arm[mk][arm]["gen"] += len(ok)
                per_model_arm[mk][arm]["req"] += n_req
                put(f"{pre}.n_gen.{a}", len(ok), str(len(ok)))
                put(f"{pre}.n_req.{a}", n_req, str(n_req))
                put(f"{pre}.n_err.{a}", len(err), str(len(err)))
                put(f"{pre}.n_retry.{a}", n_retry, str(n_retry))
                allr = [x for s in sids for x in story_vals[(arm, s)]]
                pt = mean_fr(Fr(x["pt"]) for x in allr)
                ct = mean_fr(Fr(x["ct"]) for x in allr)
                sec = sum((x["sec"] for x in allr), Decimal(0)) / len(allr)
                put(f"{pre}.prompt_tokens.{a}", pt, commas(rnd(pt, 0)))
                put(f"{pre}.completion_tokens.{a}", ct, commas(rnd(ct, 0)))
                put(f"{pre}.seconds.{a}", sec, commas(rnd(sec, 1)))
                pts = {s: mean_fr(Fr(x["pt"]) for x in story_vals[(arm, s)]) for s in sids}
                secs = {s: sum((x["sec"] for x in story_vals[(arm, s)]), Decimal(0)) / len(story_vals[(arm, s)]) for s in sids}
                put(f"{pre}.prompt_tokens_per_story.{a}", [[s, pts[s]] for s in sids],
                    "; ".join(f"{s}: {commas(rnd(pts[s], 0))}" for s in sids))
                put(f"{pre}.seconds_per_story.{a}", [[s, secs[s]] for s in sids],
                    "; ".join(f"{s}: {commas(rnd(secs[s], 1))}" for s in sids))
                sup = mean_fr(mean_fr(Fr(x["sup"]) for x in story_vals[(arm, s)]) for s in sids)
                ab = mean_fr(mean_fr(Fr(x["abs"]) for x in story_vals[(arm, s)]) for s in sids)
                put(f"{pre}.supported.{a}", sup, commas(rnd(sup, 2)))
                put(f"{pre}.absent.{a}", ab, commas(rnd(ab, 2)))

            for ck, x, y in S2_CONTRASTS:
                if x not in per_story or y not in per_story:
                    continue
                common = sorted(set(per_story[x]) & set(per_story[y]))
                diffs = [per_story[x][s] - per_story[y][s] for s in common]
                contrast_expect(f"{pre}.{ck}", diffs, common, pooled=False)
                pooled[mk][ck][0].extend(f"{proj}/{s}" for s in common)
                pooled[mk][ck][1].extend(diffs)

    for mk in S2_MODELS:
        for ck, _x, _y in S2_CONTRASTS:
            labels, diffs = pooled[mk][ck]
            contrast_expect(f"s2.{mk}.pooled.{ck}", diffs, labels, pooled=True)

    def cnt(name, v):
        put(f"s2.count.{name}", v, f"{v:,}")

    cnt("record_lines", tot["lines"])
    cnt("generations", tot["kept"])
    cnt("generations_ok", tot["kept"] - tot["err_kept"])
    cnt("error_records_after_retry", tot["err_kept"])
    cnt("error_lines_superseded", tot["err_lines"] - tot["err_kept"])
    cnt("requirements", tot["reqs"])
    cnt("parse_retries", tot["retries"])
    cnt("empty_records", tot["empty"])
    cnt("stories", len(story_ids))
    cnt("projects", len(S2_PROJECTS))
    cnt("models", len(S2_MODELS))
    for mk in S2_MODELS:
        for arm in "ABCD":
            cnt(f"{mk}.generations.{arm.lower()}", per_model_arm[mk][arm]["gen"])
            cnt(f"{mk}.requirements.{arm.lower()}", per_model_arm[mk][arm]["req"])

    # ---- manifests (run facts) ----
    def one(get, what):
        vals = {json.dumps(get(m), sort_keys=True) for m in manifests.values()}
        if len(vals) != 1:
            NOTES.append(f"manifests differ in {what}")
        return get(manifests[("gemma", "mastodon")])

    def run(name, v, display):
        put(f"s2.run.{name}", v, no_em(display))

    ov = one(lambda m: m["ollama"]["version"], "ollama version")
    run("ollama_version", ov, ov)
    cfg = one(lambda m: m["config"], "config")
    run("num_ctx", cfg["num_ctx"], f"{cfg['num_ctx']:,}")
    run("num_ctx_d", cfg["num_ctx_D"], f"{cfg['num_ctx_D']:,}")
    run("temperature", cfg["temperature"], repr(cfg["temperature"]))
    run("max_tokens", cfg["max_tokens"], f"{cfg['max_tokens']:,}")
    run("top_k", cfg["top_k"], str(cfg["top_k"]))
    run("similarity_threshold", cfg["similarity_threshold"], repr(cfg["similarity_threshold"]))
    run("rerank_candidates", cfg["rerank_candidates"], str(cfg["rerank_candidates"]))
    run("embedding_model", cfg["embedding_model"], cfg["embedding_model"])
    run("reranker", cfg["reranker"], cfg["reranker"])
    run("json_mode", cfg["json_mode"], cfg["json_mode"])
    nr = one(lambda m: m["n_runs"], "n_runs")
    run("repeats", nr, str(nr))
    ph = one(lambda m: m["prompt_sha256"], "prompt hashes")
    run("prompt_sha256", ph, "; ".join(f"{k}: {ph[k]}" for k in sorted(ph)))
    # do the template files still have these hashes? (information only)
    pdir = Path(manifests[("gemma", "mastodon")]["prompts_dir"])
    for fn, h in ph.items():
        fp = pdir / fn
        if not fp.exists():
            NOTES.append(f"prompt template {fn} no longer exists at the recorded prompts_dir")
        elif hashlib.sha256(fp.read_bytes()).hexdigest() != h:
            NOTES.append(f"prompt template {fn}: current file hash differs from the manifest hash")
    for mk, (mname, _s) in S2_MODELS.items():
        dg = one(lambda m, n=mname: m["ollama"]["digests"][n], f"digest {mname}")
        run(f"digest.{mk}", dg, dg)
        run(f"model_name.{mk}", mname, mname)
        ags = {m["agent_model"] for (k, _p), m in manifests.items() if k == mk}
        if len(ags) != 1:
            NOTES.append(f"agent model differs between projects for {mk}")
        ag = sorted(ags)[0]
        run(f"agent_model.{mk}", ag, ag)
        if ag == mname:
            NOTES.append(f"agent model equals the generator for {mk}")
    ld = one(lambda m: m["ollama"]["digests"].get("llama3:8b"), "llama3 digest")
    run("digest.llama3_8b", ld, str(ld))
    st = min((m["started_at"] for m in manifests.values()), key=datetime.fromisoformat)
    fi = max((m["finished_at"] for m in manifests.values()), key=datetime.fromisoformat)
    run("started_at", st, st)
    run("finished_at", fi, fi)
    fr_ = min(all_lines_ts, key=datetime.fromisoformat)
    lr_ = max(all_lines_ts, key=datetime.fromisoformat)
    run("first_record_ts", fr_, fr_)
    run("last_record_ts", lr_, lr_)
    for (mk, proj), m in manifests.items():
        run(f"{mk}.{proj}.started_at", m["started_at"], m["started_at"])
        run(f"{mk}.{proj}.finished_at", m["finished_at"], m["finished_at"])
        run(f"{mk}.{proj}.dataset_status", m["dataset_status"], m["dataset_status"])
        run(f"{mk}.{proj}.dataset_sha256", m["dataset_sha256"], m["dataset_sha256"])
        run(f"{mk}.{proj}.corpus_est_tokens", m["corpus_est_tokens"], f"{m['corpus_est_tokens']:,}")
        run(f"{mk}.{proj}.n_chunks_ingested", m["n_chunks_ingested"], f"{m['n_chunks_ingested']:,}")
        cur = hashlib.sha256((S2 / proj / "stories.json").read_bytes()).hexdigest()
        if cur != m["dataset_sha256"]:
            NOTES.append(f"{proj}/stories.json: the current file hash differs from dataset_sha256 in the {mk} manifest "
                         "(the file changed after the run; the key keeps the run-time hash)")
        if m["model"] != S2_MODELS[mk][0]:
            NOTES.append(f"manifest model differs for {mk} {proj}")
    # registration text against the manifests (information)
    reg = {"num_ctx": 16384, "num_ctx_D": 98304, "temperature": 0.1}
    for k, v in reg.items():
        if cfg[k] != v:
            NOTES.append(f"manifest config {k} differs from the value in notebook section 14")
    if nr != 3:
        NOTES.append("n_runs differs from N = 3 of notebook section 14")

    if prov_bad:
        NOTES.append(f"provenance: {len(prov_bad)} hash problems: " + "; ".join(prov_bad[:10]))
    else:
        NOTES.append("provenance: each B and C record has doc_context_sha256 equal to the hash of its frozen passages, "
                     "and each corpus_D.txt has the corpus_sha256 of its manifest")
    if c_join_vs_json:
        DECISIONS.append(
            "Arm C 'supported' names: the registered analyzer searches the token list as JSON text (json.dumps) plus the "
            "passages; the lock (4.6) says 'token list plus passages'. A plain token list gives a different supported set "
            f"in {len(c_join_vs_json)} arm C records. The check uses the plain list.")
    else:
        NOTES.append("arm C: the plain token list and the analyzer's JSON rendering of the token list give the same supported sets")


# =========================================================================== #
# Study 2: sensitivity rows V1 to V4, coverage table, open screen (lock 6)
# =========================================================================== #
# Own code for the four match rules and the corrected key. It does not import
# sections/sensitivity.py or scripts/analyze_study2.py. The open screen (lock 6.6)
# imports scripts/study2_names.py, because the lock names its functions as the
# definition of that screen (extract_names, requirement_text, ProjectSources.lookup).
TOKEN_CHARS = frozenset("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_-")
SENS_DATE_DISPLAY = "computed on 14 November 2026"


def hit_v2(ident: str, text: str) -> bool:
    """Lock 6.2. Where the identifier starts with a character of [A-Za-z0-9_-], the
    character just before an occurrence must not be one. Where it ends with one, the
    character just after must not be one, except for an identifier that ends in '_'."""
    n = len(ident)
    if n == 0:
        return False
    check_left = ident[0] in TOKEN_CHARS
    check_right = ident[-1] in TOKEN_CHARS and not ident.endswith("_")
    pos = text.find(ident)
    while pos != -1:
        left_ok = not (check_left and pos > 0 and text[pos - 1] in TOKEN_CHARS)
        right_ok = not (check_right and pos + n < len(text) and text[pos + n] in TOKEN_CHARS)
        if left_ok and right_ok:
            return True
        pos = text.find(ident, pos + 1)
    return False


# Each rule: (prepare the text one time, test one identifier against the prepared text)
MATCH_RULES = {
    "registered": (lambda t: t, lambda i, t: i in t),
    "v1": (lambda t: t.lower(), lambda i, t: i.lower() in t),
    "v1_casefold": (lambda t: t.casefold(), lambda i, t: i.casefold() in t),
    "v2": (lambda t: t, hit_v2),
}


def s2_kept_records(proj: str, slug: str) -> dict:
    """Lock 4.1: the last line of records.jsonl for each (story, arm, run)."""
    kept = {}
    for line in (S2 / proj / "results" / slug / "records.jsonl").read_text(encoding="utf-8").split("\n"):
        if line.strip():
            rec = json.loads(line)
            kept[(rec["story_id"], rec["arm"], int(rec["run"]))] = rec
    return kept


def s2_story_values(kept: dict, idlists: dict, rule: str) -> dict:
    """Lock 4.2 to 4.5 under one match rule and one set of identifier lists.
    Returns {arm: {story: Fraction}} (story value = mean over successful runs)."""
    prep, hit = MATCH_RULES[rule]
    runs = {}  # (arm, sid) -> list of record values
    for (sid, arm, _run), rec in sorted(kept.items()):
        if rec.get("error"):
            continue
        ids = [i for i in idlists[sid] if i]
        ps = prep(rec.get("prompt_system") or "")
        pu = prep(rec.get("prompt_user_non_doc") or "")
        free = [i for i in ids if not (hit(i, ps) or hit(i, pu))]
        reqs = rec.get("requirements") or []
        scores = []
        for q in reqs:
            t = prep(req_text_own(q))
            scores.append(1 if any(hit(i, t) for i in free) else 0)
        runs.setdefault((arm, sid), []).append(Fr(sum(scores), len(scores)) if scores else Fr(0))
    out = {}
    for (arm, sid), vals in runs.items():
        out.setdefault(arm, {})[sid] = mean_fr(vals)
    return out


def sensitivity():
    """Keys s2.sens.*, s2.cov.* and s2.open.* (lock section 6, points 1 to 6)."""
    gen = json.loads((HERE / "sensitivity_generic_names.json").read_text(encoding="utf-8"))
    generic = set(gen["names"])
    if len(generic) != 35 or len(gen["names"]) != 35:
        NOTES.append(f"sensitivity_generic_names.json holds {len(gen['names'])} names, lock 6.3 says 35")
    sc_dir = S2 / "story_check"
    key_file = sc_dir / "key_changes_v4.json"
    key_bytes = key_file.read_bytes()
    key_sha = hashlib.sha256(key_bytes).hexdigest()
    changes = json.loads(key_bytes.decode("utf-8"))
    try:
        head = subprocess.run(["git", "-C", str(THESIS), "show",
                               "HEAD:coded_project/real_test_cases/study2/story_check/key_changes_v4.json"],
                              capture_output=True, timeout=60).stdout
        if hashlib.sha256(head).hexdigest() != key_sha:
            NOTES.append("key_changes_v4.json: the file on disk differs from the committed version")
        else:
            NOTES.append("key_changes_v4.json: the file on disk equals the committed version (HEAD)")
    except Exception as exc:  # noqa: BLE001
        NOTES.append(f"key_changes_v4.json: git show failed ({exc})")
    approval = json.loads((sc_dir / "approval.json").read_text(encoding="utf-8"))
    approved = str(approval.get("approved_at", "")).startswith("2026-11-14") and bool(approval.get("his_words"))

    # cross-check of the key changes against the accepted codes of the cross-check (not a key)
    cc = json.loads((sc_dir / "crosscheck_2026-11-14.json").read_text(encoding="utf-8"))
    want_rm = {(st["story_id"], it["target"]) for st in cc["stories"] for it in st["accepted"]
               if it["code"] in ("E1", "E2") and it["target_kind"] == "identifier"}
    want_add = {(st["story_id"], it["target"]) for st in cc["stories"] for it in st["accepted"]
                if it["code"] == "E3"}
    got_rm = {(s, n) for s, e in changes.items() for n in e["remove_identifiers"]}
    got_add = {(s, n) for s, e in changes.items() for n in e["add_identifiers"]}
    NOTES.append("V4 key: the removals equal the accepted E1 and E2 identifiers, and the additions equal the accepted "
                 "E3 terms" if (want_rm == got_rm and want_add == got_add) else
                 f"V4 key: {len(want_rm ^ got_rm)} removals and {len(want_add ^ got_add)} additions differ from the "
                 "accepted E1, E2 and E3 items of the cross-check")

    # identifier lists of each variant
    sheets_all = {}
    for proj in S2_PROJECTS:
        for s in json.loads((S2 / proj / "stories.json").read_text(encoding="utf-8"))["stories"]:
            sheets_all[s["id"]] = s["fact_sheet"]
    as_run = {sid: list(fs["identifiers"]) for sid, fs in sheets_all.items()}
    v3_lists = {sid: [i for i in ids if i not in generic] for sid, ids in as_run.items()}
    v4_lists, rm_missing, add_present = {}, 0, 0
    for sid, ids in as_run.items():
        e = changes.get(sid, {"remove_identifiers": [], "add_identifiers": []})
        rm = set(e["remove_identifiers"])
        rm_missing += len(rm - set(ids))
        new = [i for i in ids if i not in rm]
        for a in e["add_identifiers"]:
            if a in new:
                add_present += 1
            else:
                new.append(a)
        v4_lists[sid] = new
    if set(changes) - set(as_run):
        NOTES.append(f"V4 key: {len(set(changes) - set(as_run))} story ids of key_changes_v4.json are not Study 2 stories")
    NOTES.append(f"V4 key: {rm_missing} removed names are not in the as-run list; {add_present} added names were already there")
    n_v3_removed = sum(len(as_run[s]) - len(v3_lists[s]) for s in as_run)
    n_v3_stories = sum(1 for s in as_run if len(as_run[s]) != len(v3_lists[s]))
    ci_removed = sum(1 for s in as_run for i in as_run[s] if i.lower() in {g.lower() for g in generic})
    NOTES.append("V3: a case-insensitive removal of the 35 names would remove "
                 + ("the same identifiers" if ci_removed == n_v3_removed else "more identifiers")
                 + " as the exact (case-sensitive) removal")
    unused = sorted(g for g in generic if not any(g in as_run[s] for s in as_run))
    NOTES.append(f"V3: {len(unused)} of the 35 generic names are in no as-run identifier list")
    ends_ = sorted({i for ids in as_run.values() for i in ids if i.endswith("_")})
    NOTES.append(f"V2: identifiers that end in '_' (no end check): {ends_}")
    if any("\n" in i for ids in as_run.values() for i in ids):
        NOTES.append("an identifier holds a line break: the separate prompt searches may differ from one joined text")
    dup = sum(len(ids) - len(set(ids)) for ids in as_run.values())
    NOTES.append(f"as-run identifier lists: {dup} duplicate entries in all 15 lists")

    put("s2.sens.status", "computed", SENS_DATE_DISPLAY)
    put("s2.sens.v3.identifiers_removed", n_v3_removed, str(n_v3_removed))
    put("s2.sens.v3.stories_changed", n_v3_stories, str(n_v3_stories))
    put("s2.sens.v4.status", "delivered" if approved else "not delivered", "delivered" if approved else "not delivered")
    put("s2.sens.v4.key_sha256", key_sha, key_sha)

    variants = [("v1", "v1", as_run), ("v2", "v2", as_run), ("v3", "v2", v3_lists), ("v4", "registered", v4_lists)]
    casefold_cells = 0
    superseded_with_reqs = 0
    kept_all = {}
    for proj in S2_PROJECTS:
        for mk, (_mname, slug) in S2_MODELS.items():
            kept = s2_kept_records(proj, slug)
            kept_all[(mk, proj)] = kept
            lines_ = [json.loads(x) for x in (S2 / proj / "results" / slug / "records.jsonl").read_text(
                encoding="utf-8").split("\n") if x.strip()]
            last_at = {}
            for idx, rec in enumerate(lines_):
                last_at[(rec["story_id"], rec["arm"], int(rec["run"]))] = idx
            superseded_with_reqs += sum(
                1 for idx, rec in enumerate(lines_)
                if last_at[(rec["story_id"], rec["arm"], int(rec["run"]))] != idx and (rec.get("requirements") or []))
            for vk, rule, lists in variants:
                sv = s2_story_values(kept, lists, rule)
                pre = f"s2.sens.{vk}.{mk}.{proj}"
                for arm in "ABCD":
                    if arm not in sv:
                        continue
                    sids = sorted(sv[arm])
                    rate = mean_fr(sv[arm].values())
                    put(f"{pre}.rate.{arm.lower()}", rate, d_rate(rate))
                    put(f"{pre}.rate_per_story.{arm.lower()}", [[s, sv[arm][s]] for s in sids],
                        "; ".join(f"{s}: {d_rate(sv[arm][s])}" for s in sids))
                for ck, x, y in S2_CONTRASTS:
                    if x not in sv or y not in sv:
                        continue
                    common = sorted(set(sv[x]) & set(sv[y]))
                    contrast_expect(f"{pre}.{ck}", [sv[x][s] - sv[y][s] for s in common], common, pooled=False)
                if vk == "v1":
                    cf = s2_story_values(kept, lists, "v1_casefold")
                    casefold_cells += 0 if cf == sv else 1
    NOTES.append("V1: str.casefold() in place of str.lower() gives "
                 + ("the same story values in each cell" if casefold_cells == 0 else f"other story values in {casefold_cells} cells"))
    NOTES.append(f"records: {superseded_with_reqs} superseded record lines hold requirements")

    # ---- coverage table (lock 6.5): as-run lists, registered match ----
    for proj in S2_PROJECTS:
        sids = sorted(x["id"] for x in json.loads((S2 / proj / "stories.json").read_text(encoding="utf-8"))["stories"])
        total = sum(len(set(i for i in as_run[s] if i)) for s in sids)
        put(f"s2.cov.{proj}.n_identifiers", total, str(total))
        for mk, (_mname, slug) in S2_MODELS.items():
            rd = S2 / proj / "results" / slug
            frozen = json.loads((rd / "retrieval_frozen.json").read_text(encoding="utf-8"))
            nb, none = 0, []
            for s in sids:
                ids = set(i for i in as_run[s] if i)
                found_b = {i for i in ids if i in frozen[s]["context"]}
                nb += len(found_b)
                if not found_b:
                    none.append(s)
            pre = f"s2.cov.{mk}.{proj}"
            put(f"{pre}.b.n_found", nb, str(nb))
            put(f"{pre}.b.share", Fr(nb, total), d_rate(Fr(nb, total)))
            put(f"{pre}.b.n_stories_none", len(none), str(len(none)))
            put(f"{pre}.b.stories_none", none, ", ".join(none) if none else "none")
            d_ran = any(k[1] == "D" and not r.get("error") for k, r in kept_all[(mk, proj)].items())
            corpus_p = rd / "corpus_D.txt"
            if d_ran:
                corpus = corpus_p.read_text(encoding="utf-8")
                nd = sum(len({i for i in set(as_run[s]) if i and i in corpus}) for s in sids)
                put(f"{pre}.d.n_found", nd, str(nd))
                put(f"{pre}.d.share", Fr(nd, total), d_rate(Fr(nd, total)))
            elif corpus_p.exists():
                NOTES.append(f"{pre}: corpus_D.txt exists but arm D has no successful record")

    # ---- open screen (lock 6.6) ----
    sys.path.insert(0, str(SEC / "scripts"))
    old_flag = sys.dont_write_bytecode
    sys.dont_write_bytecode = True  # write no bytecode file under coded_project/
    try:
        import study2_names as s2n  # the registered definition of the screen (lock 6.6)
    finally:
        sys.dont_write_bytecode = old_flag

    pooled_total = 0
    rule_all_differs = 0
    rule_substring_differs = 0
    for proj in S2_PROJECTS:
        src = s2n.ProjectSources(proj)
        commit = subprocess.run(["git", "-C", str(src.repo_dir), "rev-parse", "HEAD"], capture_output=True,
                                text=True, timeout=60).stdout.strip()
        put(f"s2.open.{proj}.repo_commit", commit, commit)
        status_cache: dict = {}
        screened: set = set()
        pooled: set = set()
        for mk, (_mname, slug) in S2_MODELS.items():
            any_nf: dict = {}   # arm -> names with one or more "not found" occurrences
            all_nf: dict = {}   # arm -> name -> [occurrences, not found occurrences]
            sub_nf: dict = {}   # arm -> names, with a plain substring test of the prompt
            for (sid, arm, _run), rec in sorted(kept_all[(mk, proj)].items()):
                if rec.get("error"):
                    continue
                p_sys = rec.get("prompt_system") or ""
                p_user = rec.get("prompt_user_non_doc") or ""
                any_nf.setdefault(arm, set())
                all_nf.setdefault(arm, {})
                sub_nf.setdefault(arm, set())
                for q in rec.get("requirements") or []:
                    for nm in s2n.extract_names(s2n.requirement_text(q), src.vocab):
                        screened.add(nm)
                        if (nm, sid) not in status_cache:
                            status_cache[(nm, sid)] = src.lookup(nm, sid, use_frozen=True)["status"]
                        lost = status_cache[(nm, sid)] == "not found"
                        rx = s2n.whole_rx(nm)
                        in_prompt = bool(rx.search(p_sys) or rx.search(p_user))
                        nf = lost and not in_prompt
                        cnt_ = all_nf[arm].setdefault(nm, [0, 0])
                        cnt_[0] += 1
                        cnt_[1] += 1 if nf else 0
                        if nf:
                            any_nf[arm].add(nm)
                        if lost and not (nm in p_sys or nm in p_user):
                            sub_nf[arm].add(nm)
            for arm in sorted(any_nf):
                put(f"s2.open.{mk}.{proj}.not_found.{arm.lower()}", len(any_nf[arm]), str(len(any_nf[arm])))
                pooled |= any_nf[arm]
                n_all = sum(1 for c in all_nf[arm].values() if c[1] == c[0] and c[0] > 0)
                rule_all_differs += 0 if n_all == len(any_nf[arm]) else 1
                rule_substring_differs += 0 if sub_nf[arm] == any_nf[arm] else 1
        put(f"s2.open.{proj}.names_screened", len(screened), str(len(screened)))
        put(f"s2.open.{proj}.pooled_not_found", len(pooled), str(len(pooled)))
        pooled_total += len(pooled)
    put("s2.open.pooled_not_found", pooled_total, str(pooled_total))
    NOTES.append(f"open screen: the rule 'all occurrences not found' gives another count in {rule_all_differs} of 22 cells; "
                 f"a plain substring test of the prompt gives another name set in {rule_substring_differs} of 22 cells")


def sensitivity_status_check(got: dict) -> None:
    """Status field of the lock 6 keys (README): 'sensitivity' for the rows V1 to V4, 'descriptive'
    for the coverage table and the open screen, 'fact' for facts. A note, not a key."""
    fact_keys = {"s2.sens.status", "s2.sens.v3.identifiers_removed", "s2.sens.v3.stories_changed",
                 "s2.sens.v4.status", "s2.sens.v4.key_sha256"}
    bad = []
    for k, e in got.items():
        if not k.startswith(("s2.sens.", "s2.cov.", "s2.open.")):
            continue
        if k in fact_keys or k.endswith((".repo_commit", ".n_identifiers")):
            want = "fact"
        elif k.startswith("s2.sens."):
            want = "sensitivity"
        else:
            want = "descriptive"
        if e.get("status") != want:
            bad.append(k)
    NOTES.append("lock 6 keys: each status field is as expected" if not bad else
                 f"lock 6 keys: {len(bad)} status fields differ from the expected status: " + ", ".join(bad[:10]))


# =========================================================================== #
# May matrix
# =========================================================================== #
MAY_MODELS = {"qwen3": "qwen3_30b-a3b-instruct-2507-q4_K_M", "qwen36": "qwen3_6_latest",
              "gemma4": "gemma4_26b", "mistral": "mistral-small3_2_24b"}
MAY_PROJECTS = ["mastodon", "keycloak", "bitwarden", "gitlab", "mattermost"]
MET = [("f1", "f1_score"), ("recall", "recall"), ("precision", "precision")]


RAT_FAIL = []


def rat(x: float) -> Fr:
    """The exact small fraction behind a metric value (a ratio of match counts).
    Falls back to the exact binary value when no fraction with denominator up to 10^6 is close."""
    f = Fr(x).limit_denominator(10 ** 6)
    if abs(float(f) - x) > 1e-13:
        RAT_FAIL.append(x)
        return Fr(x)
    return f


def median_own(xs):
    s = sorted(xs)
    n = len(s)
    if n == 0:
        return None
    if n % 2:
        return Fr(s[n // 2])
    return Fr(s[n // 2 - 1] + s[n // 2], 2)


def may():
    cells = {}
    n_ok = n_fail = 0
    rep_dz_bad = []
    rep_story_bad = []
    for mk, slug in MAY_MODELS.items():
        for proj in MAY_PROJECTS:
            pre = f"may.{mk}.{proj}"
            base = CASES / proj / f"results_compare_runs_winning_{slug}_n10"
            rcs = sorted(base.glob("run_comparison_*"))
            if len(rcs) != 1:
                NOTES.append(f"{pre}: {len(rcs)} run_comparison folders (lock 10.1 says one)")
            if not rcs:
                put(pre + ".note", "cell folder not found", "cell folder not found")
                continue
            d = rcs[-1]
            rep = json.loads((d / "multi_run_report.json").read_text())
            files = sorted((d / "raw_runs").glob("run_*.json"))
            runs = [json.loads(f.read_text()) for f in files]
            lens = []
            vals = {}
            sids = set()
            missing = 0
            agg = {("zs", k): [] for _m, k in MET} | {("rag", k): [] for _m, k in MET}
            for r in runs:
                for arm, fld in (("zs", "aggregate_baseline_metrics"), ("rag", "aggregate_rag_metrics")):
                    for _m, k in MET:
                        agg[(arm, k)].append(r[fld][k])
                for s in r["per_story_results"]:
                    sids.add(s["story_id"])
                    rr = s.get("rag_result") or {}
                    ctx = rr.get("retrieval_context")
                    lens.append(len(ctx) if isinstance(ctx, str) else 0)
                    if not s.get("baseline_metrics") or not s.get("rag_metrics"):
                        missing += 1
                        continue
                    v = vals.setdefault(s["story_id"], {"n": 0})
                    v["n"] += 1
                    for met, k in MET:
                        v.setdefault(("zs", met), []).append(rat(s["baseline_metrics"][k]))
                        v.setdefault(("rag", met), []).append(rat(s["rag_metrics"][k]))
            nruns, nst = len(runs), len(sids)
            notes = []
            if nruns != 10 or nst != 8 or missing:
                notes.append(f"The cell has {nruns} raw runs and {nst} stories; {missing} story-runs lack the metrics of one arm.")
            if rep.get("n_runs") != nruns:
                notes.append(f"The report says n_runs = {rep.get('n_runs')}, but {nruns} raw run files exist.")
            if notes:
                t = " ".join(notes)
                put(pre + ".note", t, t)
            else:
                n_ok += 1
            nfb = sum(1 for x in lens if x == 41)
            put(pre + ".retrieval_min_len", min(lens), str(min(lens)))
            med = median_own(lens)
            put(pre + ".retrieval_median_len", med, d_half(med))
            put(pre + ".retrieval_fallback_count", nfb, str(nfb))
            put(pre + ".n_runs", nruns, str(nruns))
            put(pre + ".n_stories", nst, str(nst))
            used = min(v["n"] for v in vals.values()) if vals else 0
            put(pre + ".n_runs_used", used, str(used))
            fail = nfb > 0
            n_fail += fail

            for arm, fld, ak in (("zero_shot", "baseline_aggregate", "zs"), ("rag", "rag_aggregate", "rag")):
                for met, k in MET:
                    own = sum(agg[(ak, k)]) / len(agg[(ak, k)])
                    rv = rep[fld][k]["mean"]
                    if abs(float(own) - rv) > TOL:
                        NOTES.append(f"{pre}.{arm}.{met}: report mean differs from the mean of the raw run aggregates")
                    if rep[fld][k].get("values") is not None and any(abs(a - float(b)) > TOL for a, b in zip(rep[fld][k]["values"], agg[(ak, k)])):
                        NOTES.append(f"{pre}.{arm}.{met}: report values differ from the raw run aggregates")
                    put(f"{pre}.{arm}.{met}", own, d_rate(own))

            ids = sorted(vals)
            res = {}
            for met, k in MET:
                zs = {i: sum(vals[i][("zs", met)]) / len(vals[i][("zs", met)]) for i in ids}
                rg = {i: sum(vals[i][("rag", met)]) / len(vals[i][("rag", met)]) for i in ids}
                df = [rg[i] - zs[i] for i in ids]
                put(f"{pre}.{'zero_shot'}.{met}_story_mean", sum(zs.values()) / len(zs), d_rate(sum(zs.values()) / len(zs)))
                put(f"{pre}.{'rag'}.{met}_story_mean", sum(rg.values()) / len(rg), d_rate(sum(rg.values()) / len(rg)))
                if met == "f1":
                    for i in ids:
                        kk = f"{pre}.story.{i.lower()}"
                        put(kk + ".f1_zero_shot", zs[i], d_rate(zs[i]))
                        put(kk + ".f1_rag", rg[i], d_rate(rg[i]))
                        put(kk + ".f1_diff", (rg[i] - zs[i]) * 100, d_pp((rg[i] - zs[i]) * 100))
                    # report: per_run_per_story_f1 story means
                    pr = rep.get("per_run_per_story_f1") or {}
                    for i in ids:
                        try:
                            b = pr["baseline"][i]
                            g = pr["rag"][i]
                            if abs(sum(b) / len(b) - float(zs[i])) > TOL or abs(sum(g) / len(g) - float(rg[i])) > TOL:
                                rep_story_bad.append(f"{pre} {i}")
                        except (KeyError, ZeroDivisionError):
                            rep_story_bad.append(f"{pre} {i} (missing)")
                dfr = to_fr_with_tol(df)
                w = wilcoxon_exact_fr(dfr)
                if w["n_zero"] == 0 and not w["ties"] and w["n_used"] > 0:
                    sp = scipy_exact_p([float(x) for x in df])
                    if sp is not None:
                        SCIPY_CMP["compared"] += 1
                        if abs(sp - float(w["p"])) > 1e-12:
                            SCIPY_CMP["differ"].append(f"{pre}.{met}")
                dz = dz_of(df)
                rdz = (rep.get(f"paired_test_per_story_{met}") or {}).get("d_z")
                if rdz is not None and dz is not None and abs(float(dz) - rdz) > 1e-6:
                    rep_dz_bad.append(f"{pre}.{met}")
                md = sum(df) / len(df) * 100
                put(f"{pre}.{met}.diff_mean", md, d_pp(md))
                put(f"{pre}.{met}.wilcoxon_p", w["p"], d_p_full(w))
                put(f"{pre}.{met}.wilcoxon_p_min", w["p_min"], ("p < 0.0001" if w["p_min"] < Fr(1, 10000) else rnd(w["p_min"], 4)))
                put(f"{pre}.{met}.d_z", dz, d_dz(dz))
                for f in ("n_pos", "n_zero", "n_neg"):
                    put(f"{pre}.{met}.{f}", w[f], str(w[f]))
                res[met] = (md, w)
            # own version of the report comparison key
            put(pre + ".check.per_story_matches_report",
                "yes" if not any(x.startswith(pre + " ") for x in rep_story_bad) else "no", None)
            cells[(mk, proj)] = {"fail": fail, "res": res,
                                 "zs_recall": sum(sum(vals[i][("zs", "recall")]) / len(vals[i][("zs", "recall")]) for i in ids) / len(ids),
                                 "rag_recall": sum(sum(vals[i][("rag", "recall")]) / len(vals[i][("rag", "recall")]) for i in ids) / len(ids)}

    put("may.n_cells", len(cells), str(len(cells)))
    put("may.n_cells_as_registered", n_ok, str(n_ok))
    put("may.n_cells_retrieval_failure", n_fail, str(n_fail))
    good = [c for c in cells.values() if not c["fail"]]
    for met, _k in MET:
        pos = sum(1 for c in good if c["res"][met][0] > 0)
        neg = sum(1 for c in good if c["res"][met][0] < 0)
        sig = sum(1 for c in good if c["res"][met][1]["p"] < Fr(5, 100))
        sigp = sum(1 for c in good if c["res"][met][1]["p"] < Fr(5, 100) and c["res"][met][0] > 0)
        for nm, v in (("n_cells_diff_positive", pos), ("n_cells_diff_zero", len(good) - pos - neg),
                      ("n_cells_diff_negative", neg), ("n_cells_p_below_0_05", sig),
                      ("n_cells_p_below_0_05_and_positive", sigp)):
            put(f"may.summary.{met}.{nm}", v, str(v))
    npass = sum(1 for c in cells.values() if not c["fail"] and c["res"]["recall"][0] > 0 and c["res"]["recall"][1]["p"] < Fr(5, 100))
    put("may.ee1.n_cells_pass", npass, str(npass))
    v = "shown" if npass >= 11 else "not shown"
    put("may.ee1.verdict", v, v)
    for arm, key in (("zero_shot", "zs_recall"), ("rag", "rag_recall")):
        xs = [c[key] for c in cells.values()]
        put(f"may.ee1.{arm}.recall_min", min(xs), d_rate(min(xs)))
        put(f"may.ee1.{arm}.recall_max", max(xs), d_rate(max(xs)))
    ds = [c["res"]["recall"][0] for c in cells.values()]
    put("may.ee1.diff.recall_min", min(ds), d_pp(min(ds)))
    put("may.ee1.diff.recall_max", max(ds), d_pp(max(ds)))
    NOTES.append(f"May: report d_z (paired_test_per_story_<metric>) differs from the own d_z in {len(rep_dz_bad)} of 60 tests"
                 + (": " + ", ".join(rep_dz_bad[:10]) if rep_dz_bad else ""))
    NOTES.append(f"May: report per_run_per_story_f1 story means differ from the raw runs in {len(rep_story_bad)} stories")
    NOTES.append(f"May: {len(RAT_FAIL)} metric values had no small exact fraction (their binary value was used)")


# =========================================================================== #
# Facts
# =========================================================================== #
def line_of(path: Path, pattern: str, nth: int = 0):
    k = 0
    for i, ln in enumerate(path.read_text(encoding="utf-8").split("\n"), 1):
        m = re.search(pattern, ln)
        if m:
            if k == nth:
                return i, m
            k += 1
    return None, None


def key_of(s):
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")


def cnt_disp(v):
    return f"{v:,}" if v >= 1000 else str(v)


def facts():
    rp = SEC / "src/secreqgen/retrieval/retriever.py"
    _, m = line_of(rp, r'return "(No relevant security documentation found\.)"')
    fb = m.group(1)
    put("fact.retriever.fallback_string", fb, fb)
    put("fact.retriever.fallback_length", len(fb), str(len(fb)))
    cp = SEC / "src/secreqgen/config.py"
    # RetrievalConfig default: the line inside class RetrievalConfig
    txt = cp.read_text().split("\n")
    in_rc = False
    thr = None
    for ln in txt:
        if ln.startswith("class "):
            in_rc = ln.startswith("class RetrievalConfig")
        if in_rc:
            mm = re.match(r"\s+similarity_threshold: float = ([0-9.]+)", ln)
            if mm:
                thr = mm.group(1)
    put("fact.threshold.locked", float(thr), thr)
    hp = SEC / "docs/HANDOFF.md"
    _, m2 = line_of(hp, r"^- Similarity threshold: `([0-9.]+)`")
    put("fact.threshold.locked_handoff", float(m2.group(1)), m2.group(1))
    _, m3 = line_of(hp, r"`similarity_threshold = ([0-9.]+)`")
    put("fact.threshold.old", float(m3.group(1)), m3.group(1))
    # SimpleRetriever.__init__ default
    rtxt = rp.read_text()
    mm = re.search(r"class SimpleRetriever\b.*?def __init__\((.*?)\)\s*(->[^:]*)?:", rtxt, re.S)
    m4 = re.search(r"similarity_threshold: float = ([0-9.]+)", mm.group(1)) if mm else None
    if m4:
        put("fact.threshold.retriever_class_default", float(m4.group(1)), m4.group(1))
    else:
        NOT_CHECKABLE["fact.threshold.retriever_class_default"] = "could not find SimpleRetriever.__init__ in retriever.py"
    # The same default in the code of the experiments (commit 41c56d0 of the code repository, "Study 2 complete").
    old = subprocess.run(["git", "-C", str(SEC), "show", "41c56d0:src/secreqgen/retrieval/retriever.py"],
                         capture_output=True, text=True)
    mo = re.search(r"class SimpleRetriever\b.*?def __init__\((.*?)\)\s*(->[^:]*)?:", old.stdout, re.S) if old.returncode == 0 else None
    m5 = re.search(r"similarity_threshold: float = ([0-9.]+)", mo.group(1)) if mo else None
    if m5:
        put("fact.threshold.retriever_class_default_at_experiments", float(m5.group(1)), m5.group(1))
    else:
        NOT_CHECKABLE["fact.threshold.retriever_class_default_at_experiments"] = "could not read retriever.py of commit 41c56d0"

    ap = SEC / "docs/RAG_RETRIEVAL_AUDIT_2026-05-19.md"
    _, m = line_of(ap, r"All ([0-9,]+) RAG queries")
    doc_n = int(m.group(1).replace(",", ""))
    put("fact.audit.queries_documented", doc_n, cnt_disp(doc_n))
    total = fbn = ncell = 0
    for model in ("gemma4", "mistral_small_32", "qwen3", "qwen36"):
        for proj in ("bitwarden", "keycloak", "mastodon", "mattermost"):
            fs = list(CASES.glob(f"{proj}/results_compare_runs_{model}_n10/run_comparison_*/raw_runs/run_*.json"))
            ncell += bool(fs)
            for f in fs:
                for s in json.loads(f.read_text())["per_story_results"]:
                    if s.get("rag_result") is None:
                        continue
                    total += 1
                    fbn += s["rag_result"].get("retrieval_context") == fb
    put("fact.audit.cells_recounted", ncell, cnt_disp(ncell))
    put("fact.audit.queries_recounted", total, cnt_disp(total))
    put("fact.audit.fallback_recounted", fbn, cnt_disp(fbn))
    agree = "yes" if doc_n == total == fbn else f"no: documented {doc_n}, recounted {total}, fallback {fbn}"
    put("fact.audit.recount_agrees", agree, agree)

    nst, gtt = {}, {}
    for p in MAY_PROJECTS:
        u = json.loads((CASES / p / "user_stories.json").read_text())["user_stories"]
        g = json.loads((CASES / p / "ground_truth.json").read_text())["ground_truth"]
        per = [len(x["requirements"]) for x in g]
        nst[p], gtt[p] = len(u), sum(per)
        put(f"fact.may.{p}.n_stories", len(u), cnt_disp(len(u)))
        put(f"fact.may.{p}.n_ground_truth", sum(per), cnt_disp(sum(per)))
        put(f"fact.may.{p}.n_ground_truth_stories", len(g), cnt_disp(len(g)))
        put(f"fact.may.{p}.ground_truth_per_story_min", min(per), str(min(per)))
        put(f"fact.may.{p}.ground_truth_per_story_max", max(per), str(max(per)))
        if {x["id"] for x in u} != {x.get("story_id", x.get("user_story_id")) for x in g}:
            NOTES.append(f"May {p}: the story ids of user_stories.json and ground_truth.json differ")
    put("fact.may.n_projects", len(MAY_PROJECTS), str(len(MAY_PROJECTS)))
    put("fact.may.n_stories", sum(nst.values()), cnt_disp(sum(nst.values())))
    put("fact.may.n_ground_truth", sum(gtt.values()), cnt_disp(sum(gtt.values())))
    mp = THESIS / "MASTER_PLAN_2026-11-14.md"
    ln, _ = line_of(mp, r"ground truth for the 40 May stories was written by AI")
    if ln and sum(nst.values()) == 40:
        put("fact.may.ground_truth_author", "The ground truth of the 40 May stories was written by AI.",
            "The ground truth of the 40 May stories was written by AI.")
    else:
        NOT_CHECKABLE["fact.may.ground_truth_author"] = "the statement is not in MASTER_PLAN_2026-11-14.md"

    gt = {"identifiers": 0, "generic_terms": 0, "facts": 0}
    nall = 0
    rec_ts, man_ts = [], []
    for p in S2_PROJECTS:
        sj = json.loads((S2 / p / "stories.json").read_text())
        pt = {"identifiers": 0, "generic_terms": 0, "facts": 0}
        for s in sj["stories"]:
            for f in pt:
                n = len(s["fact_sheet"][f])
                pt[f] += n
                put(f"fact.study2.{p}.{key_of(s['id'])}.n_{f}", n, cnt_disp(n))
        nall += len(sj["stories"])
        put(f"fact.study2.{p}.n_stories", len(sj["stories"]), cnt_disp(len(sj["stories"])))
        for f in pt:
            gt[f] += pt[f]
            put(f"fact.study2.{p}.n_{f}", pt[f], cnt_disp(pt[f]))
        dd = CASES / sj["docs_dir"]
        files = [x for x in dd.rglob("*") if x.is_file()]
        md = [x for x in files if x.name.endswith(".md")]
        nb = sum(x.stat().st_size for x in files)
        mb = sum(x.stat().st_size for x in md)
        put(f"fact.study2.{p}.docs_files", len(files), cnt_disp(len(files)))
        put(f"fact.study2.{p}.docs_bytes", nb, f"{nb:,}")
        put(f"fact.study2.{p}.docs_md_files", len(md), cnt_disp(len(md)))
        put(f"fact.study2.{p}.docs_md_bytes", mb, f"{mb:,}")
        for slug in ("gemma4_26b", "qwen3_8_27b"):
            man_ts.append(json.loads((S2 / p / "results" / slug / "manifest.json").read_text())["started_at"])
            for x in (S2 / p / "results" / slug / "records.jsonl").read_text().split("\n"):
                if x.strip():
                    rec_ts.append(json.loads(x)["ts"])
        ce = json.loads((S2 / p / "results/qwen3_8_27b/manifest.json").read_text())["corpus_est_tokens"]
        ce2 = json.loads((S2 / p / "results/gemma4_26b/manifest.json").read_text())["corpus_est_tokens"]
        if ce != ce2:
            NOTES.append(f"{p}: corpus_est_tokens differs between the two manifests")
        put(f"fact.study2.{p}.corpus_est_tokens", ce, cnt_disp(ce))
    put("fact.study2.n_stories", nall, cnt_disp(nall))
    put("fact.study2.n_projects", 3, "3")
    for f in gt:
        put(f"fact.study2.n_{f}", gt[f], cnt_disp(gt[f]))

    # registration commit: walk the history of the notebook, first commit whose file has the heading
    head = "## §14 — Study 2 pre-registration"
    hs = subprocess.run(["git", "-C", str(SEC), "log", "--reverse", "--format=%H", "--",
                         "docs/RAG_ABLATION_LAB_NOTEBOOK.md"], capture_output=True, text=True, check=True).stdout.split()
    first = None
    for h in hs:
        body = subprocess.run(["git", "-C", str(SEC), "show", f"{h}:docs/RAG_ABLATION_LAB_NOTEBOOK.md"],
                              capture_output=True, text=True).stdout
        if head in body:
            first = h
            break
    if first:
        meta = subprocess.run(["git", "-C", str(SEC), "show", "-s", "--format=%aI%n%s", first],
                              capture_output=True, text=True, check=True).stdout.split("\n")
        t, subj = meta[0], meta[1]
        put("fact.registration.commit_hash", first, first)
        put("fact.registration.commit_time", t, t)
        put("fact.registration.commit_subject", subj, subj)
        ct = datetime.fromisoformat(t)
        tz = timezone(ct.utcoffset())
        fr_ = min(rec_ts, key=datetime.fromisoformat)
        fm_ = min(man_ts, key=datetime.fromisoformat)
        put("fact.registration.first_record_time", fr_, fr_)
        put("fact.registration.first_manifest_start", fm_, fm_)
        for nm, tt in (("first_record", fr_), ("first_manifest", fm_)):
            mins = Fr(int((datetime.fromisoformat(tt).replace(tzinfo=tz) - ct).total_seconds()), 60)
            put(f"fact.registration.minutes_commit_to_{nm}", Decimal(rnd(mins, 1)), rnd(mins, 0) + " minutes")
    else:
        for k in ("commit_hash", "commit_time", "commit_subject", "first_record_time", "first_manifest_start",
                  "minutes_commit_to_first_record", "minutes_commit_to_first_manifest"):
            NOT_CHECKABLE[f"fact.registration.{k}"] = "no commit of the notebook has the section 14 heading"

    def summary(path: Path):
        lines = [x for x in path.read_text(encoding="utf-8").split("\n") if x.strip()]
        last = lines[-1]
        res = {"passed": 0, "failed": 0, "skipped": 0, "deselected": 0, "error": 0}
        for n, word in re.findall(r"(\d+) ([a-z]+)", last):
            w = "error" if word in ("error", "errors") else word
            if w in res:
                res[w] = int(n)
        return res
    u = summary(THESIS / "thesis/evidence/T1_T2_unit_tests_2026-11-14.log")
    c = summary(THESIS / "thesis/evidence/T2_cli_tests_2026-11-14.log")
    for k in ("passed", "failed", "skipped", "deselected", "error"):
        put(f"fact.tests.unit.{k}", u[k], cnt_disp(u[k]))
        put(f"fact.tests.cli.{k}", c[k], cnt_disp(c[k]))

    lj = json.loads((THESIS / "final_week/reports/_sealed/literature_sources.json").read_text())
    n_all = 0
    uniq = set()
    verdicts = {}
    for a in lj["angles"]:
        n_all += len(a["sources"])
        put(f"fact.literature.angle.{key_of(a['angle'])}", len(a["sources"]), cnt_disp(len(a["sources"])))
        for s in a["sources"]:
            uniq.add((s.get("identifier") or s.get("title") or "").strip().lower())
        for v in a.get("verification") or []:
            verdicts[v["verdict"]] = verdicts.get(v["verdict"], 0) + 1
    put("fact.literature.n_sources", n_all, cnt_disp(n_all))
    put("fact.literature.n_unique_sources", len(uniq), cnt_disp(len(uniq)))
    put("fact.literature.n_angles", len(lj["angles"]), cnt_disp(len(lj["angles"])))
    for v, n in verdicts.items():
        put(f"fact.literature.verdict.{key_of(v)}", n, cnt_disp(n))

    # parameters
    models = []
    for slug in MAY_MODELS.values():
        for p in MAY_PROJECTS:
            fs = sorted(CASES.glob(f"{p}/results_compare_runs_winning_{slug}_n10/run_comparison_*/multi_run_report.json"))
            ms = {json.loads(f.read_text())["config"]["model"] for f in fs}
            for mname in sorted(ms):
                if mname not in models:
                    models.append(mname)
    # each cell should have the same model for one slug
    put("fact.params.may_models", ", ".join(models), ", ".join(models))
    s2m = sorted(json.loads((S2 / "mastodon/results" / s / "manifest.json").read_text())["model"] for s in ("gemma4_26b", "qwen3_8_27b"))
    put("fact.params.study2_models", ", ".join(s2m), ", ".join(s2m))
    cfgs = [json.loads((S2 / p / "results" / s / "manifest.json").read_text())["config"]
            for p in S2_PROJECTS for s in ("gemma4_26b", "qwen3_8_27b")]
    if any(json.dumps(x, sort_keys=True) != json.dumps(cfgs[0], sort_keys=True) for x in cfgs):
        NOTES.append("the six Study 2 manifest configs are not all equal")
    mc = cfgs[0]
    put("fact.params.embedding_model", mc["embedding_model"], mc["embedding_model"])
    put("fact.params.reranker", mc["reranker"], mc["reranker"])
    put("fact.params.retrieval_threshold", mc["similarity_threshold"], repr(mc["similarity_threshold"]))
    tk = f"top_k {mc['top_k']}, rerank candidates {mc['rerank_candidates']}"
    put("fact.params.top_k_and_candidates", tk, tk)
    rcs = []
    for slug in MAY_MODELS.values():
        for p in MAY_PROJECTS:
            for f in CASES.glob(f"{p}/results_compare_runs_winning_{slug}_n10/run_comparison_*/multi_run_report.json"):
                rcs.append(json.loads(f.read_text())["config"])
    mt = {str(c["match_threshold"]) for c in rcs}
    pt_ = {str(c["partial_threshold"]) for c in rcs}
    nr = {str(c["n_runs"]) for c in rcs}
    if len(mt) != 1 or len(pt_) != 1 or len(nr) != 1:
        NOTES.append("May report configs differ in match_threshold, partial_threshold or n_runs between cells")
    _v = mt.pop()
    put("fact.params.match_threshold", _v, _v)
    _v = pt_.pop()
    put("fact.params.partial_threshold", _v, _v)
    _v = nr.pop()
    put("fact.params.repeats_may", _v, _v)
    _v = str(mc["temperature"])
    put("fact.params.temperature_study2", _v, _v)
    in_llm = False
    tmay = None
    for ln in cp.read_text().split("\n"):
        if ln.startswith("class "):
            in_llm = ln.startswith("class LLMConfig")
        if in_llm:
            mm = re.match(r"\s+temperature: float = ([0-9.]+)", ln)
            if mm:
                tmay = mm.group(1)
    _v = tmay
    put("fact.params.temperature_may", _v, _v)
    l361 = (SEC / "scripts/run_cross_family_winning_config.py").read_text().split("\n")[360]
    if "cfg.llm.temperature" not in l361:
        NOTES.append("run_cross_family_winning_config.py line 361 does not pass cfg.llm.temperature (the source of fact.params.temperature_may)")
    _v = str(json.loads((S2 / "mastodon/results/gemma4_26b/manifest.json").read_text())["n_runs"])
    put("fact.params.repeats_study2", _v, _v)
    gem_mast = sorted(CASES.glob("mastodon/results_compare_runs_winning_gemma4_26b_n10/run_comparison_*/multi_run_report.json"))[-1]
    _v = str(json.loads(gem_mast.read_text())["config"].get("agent_model"))
    put("fact.params.agent_model_may", _v, _v)
    ags = {(c["model"], c.get("agent_model")) for c in rcs}
    NOTES.append("May agent models by generator: " + "; ".join(f"{a} -> {b}" for a, b in sorted(ags, key=str)))


# =========================================================================== #
# Keys of the later section (fact.audit.*, fact.judge.*, may.count.*, probe.*,
# s2.summary.*). Own code: it reads the raw files and documents again and does
# not use sections/extras.py. Added 14 November 2026.
# =========================================================================== #
def _md_table(lines: list[str], start: int) -> list[list[str]]:
    """Rows of the first Markdown table at or after 0-based index `start`
    (header row included, separator row dropped). Each row is its stripped cells."""
    i = start
    while i < len(lines) and not lines[i].lstrip().startswith("|"):
        i += 1
    rows = []
    while i < len(lines) and lines[i].lstrip().startswith("|"):
        cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
        if not all(re.fullmatch(r":?-+:?", c) for c in cells):
            rows.append(cells)
        i += 1
    return rows


def _unbold(s: str) -> str:
    return s.replace("*", "").strip()


def later_facts():
    # ---- audit report: top cosine scores after the fix ----
    ap = SEC / "docs/RAG_RETRIEVAL_AUDIT_2026-05-19.md"
    al = ap.read_text(encoding="utf-8").split("\n")
    scores = []
    # (a) table "Empirical validation of the fix": cell "**5 chunks**, top sim 0.586"
    hv = next(i for i, ln in enumerate(al) if ln.startswith("### Empirical validation of the fix"))
    for row in _md_table(al, hv)[1:]:
        m = re.search(r"top sim ([0-9]+\.[0-9]+)", row[-1])
        if m:
            scores.append(Decimal(m.group(1)))
    n_a = len(scores)
    # (b) the Keycloak table whose last header cell is "Similarity"
    hk = next(i for i, ln in enumerate(al) if re.match(r"\|\s*Story\s*\|.*\|\s*Similarity\s*\|\s*$", ln))
    for row in _md_table(al, hk)[1:]:
        scores.append(Decimal(row[-1]))
    if n_a != 3 or len(scores) - n_a != 6:
        NOTES.append(f"audit top cosine: found {n_a} validation rows and {len(scores) - n_a} Keycloak rows (expected 3 and 6)")
    put("fact.audit.top_cosine_min", min(scores), rnd(min(scores), 2))
    put("fact.audit.top_cosine_max", max(scores), rnd(max(scores), 2))
    to = [i for i, ln in enumerate(al, 1) if "0.55-0.60" in ln]
    NOTES.append(f"audit: the phrase '0.55-0.60' (highest similarities) is on line(s) {to}")
    # PKCE example: the line after 'Baseline generated: ... Enforce PKCE ...'
    ib = next(i for i, ln in enumerate(al) if "Baseline generated" in ln and "Enforce PKCE for Public Clients" in ln)
    mp_ = re.search(r"Cosine similarity: \*\*([0-9.]+)\*\*", al[ib + 1])
    pk = mp_.group(1)
    put("fact.audit.pkce_similarity", Decimal(pk), pk)
    other = [i for i, ln in enumerate(al, 1) if pk in ln]
    NOTES.append(f"audit: the PKCE similarity {pk} is on lines {other}")

    # ---- pre-audit story-runs: every per_story_results entry of the 16 cells ----
    n_sr = 0
    for model in ("gemma4", "mistral_small_32", "qwen3", "qwen36"):
        for proj in ("bitwarden", "keycloak", "mastodon", "mattermost"):
            for f in CASES.glob(f"{proj}/results_compare_runs_{model}_n10/run_comparison_*/raw_runs/run_*.json"):
                n_sr += len(json.loads(f.read_text())["per_story_results"])
    put("fact.audit.story_runs_archived", n_sr, f"{n_sr:,}")
    if n_sr != 16 * 10 * 8:
        NOTES.append(f"pre-audit story-runs: {n_sr}, not 16 x 10 x 8")

    # ---- lab notebook, section 6 Phase C: top-1 sum of idea 19 ----
    nb = SEC / "docs/RAG_ABLATION_LAB_NOTEBOOK.md"
    nl = nb.read_text(encoding="utf-8").split("\n")
    hc = next(i for i, ln in enumerate(nl) if ln.startswith("### Phase C"))
    tab = _md_table(nl, hc)
    col = [_unbold(c) for c in tab[0]].index("top-1 sum")
    r19 = next(r for r in tab[1:] if _unbold(r[0]).startswith("19 "))
    v19 = int(_unbold(r19[col]))
    put("fact.config_search.idea19_top1", v19, str(v19))
    if not any(f"{v19}/40 top-1 relevant" in ln for ln in nl[hc:hc + 40]):
        NOTES.append("notebook Phase C: the text line 'N/40 top-1 relevant' does not repeat the table value of idea 19")

    # ---- content judge: per-cell relevance rates ----
    jp = SEC / "docs/CROSS_FAMILY_CONTENT_QUALITY_2026-05-23.md"
    jl = jp.read_text(encoding="utf-8").split("\n")
    hj = next(i for i, ln in enumerate(jl) if ln.startswith("## Per-cell content-quality table"))
    tab = _md_table(jl, hj)
    head = tab[0]
    cb, cr = head.index("bl relevance"), head.index("rg relevance")
    rv = []
    for r in tab[1:]:
        rv += [Fr(r[cb]), Fr(r[cr])]
    if len(tab) - 1 != 20:
        NOTES.append(f"content judge: the per-cell table has {len(tab) - 1} rows, not 20")
    put("fact.judge.relevance_min", min(rv), d_rate(min(rv)))
    put("fact.judge.relevance_max", max(rv), d_rate(max(rv)))
    if not any("run_001 of each of the 20 cells" in ln for ln in jl[:12]):
        NOTES.append("content judge: the header does not say 'run_001 of each of the 20 cells'")

    # ---- master plan: rated sample of the threat step ----
    mpl = THESIS / "MASTER_PLAN_2026-11-14.md"
    _, m1 = line_of(mpl, r"Rated sample: (\d+) entries")
    _, m2 = line_of(mpl, r"rated threat sample shrinks from (\d+) to (\d+) entries")
    put("fact.threat.rated_entries", int(m1.group(1)), m1.group(1))
    put("fact.threat.rated_entries_cut", int(m2.group(2)), m2.group(2))
    if m2.group(1) != m1.group(1):
        NOTES.append("master plan: the cut-list line starts from a different sample size than the 'Rated sample' line")

    # ---- May data: documentation folders (from the PROJECTS dict of the script) and ground truth ----
    sc = (SEC / "scripts/run_cross_family_winning_config.py").read_text(encoding="utf-8")
    dirs = dict(re.findall(r'"(\w+)":\s*\(REAL_TEST_CASES / "[^"]+",\s*REAL_TEST_CASES / "([^"]+)"\)', sc))
    per = []
    for p in MAY_PROJECTS:
        dd = CASES / dirs[p]
        n_md = sum(1 for x in dd.rglob("*.md") if x.is_file())
        put(f"fact.may.{p}.docs_md_files", n_md, str(n_md))
        g = json.loads((CASES / p / "ground_truth.json").read_text())["ground_truth"]
        per += [len(x["requirements"]) for x in g]
    put("fact.may.gt_per_story_min", min(per), str(min(per)))
    put("fact.may.gt_per_story_max", max(per), str(max(per)))
    if len(per) != 40:
        NOTES.append(f"May ground truth: {len(per)} stories, not 40")


def later_may():
    """May counts from the check's own story values (EXP keys of may()) and from the raw runs."""
    zs, rg = {}, {}
    for k, e in EXP.items():
        m = re.match(r"may\.(\w+)\.(\w+)\.story\.([\w-]+)\.f1_(zero_shot|rag)$", k)
        if m:
            (zs if m.group(4) == "zero_shot" else rg)[m.groups()[:3]] = Fr(e["value"])
    assert set(zs) == set(rg)
    n = len(zs)
    put("may.count.story_pairs", n, str(n))
    v = sum(1 for x in zs.values() if x == 0)
    put("may.count.zs_f1_zero", v, str(v))
    v = sum(1 for x in rg.values() if x == 0)
    put("may.count.rag_f1_zero", v, str(v))
    v = sum(1 for k in zs if zs[k] == 0 and rg[k] == 0)
    put("may.count.both_zero", v, str(v))
    v = sum(1 for k in zs if zs[k] == rg[k])
    put("may.count.diff_zero", v, str(v))

    # generations with no requirement (analysed folder of each cell = the one may() uses)
    n_gen = 0
    where = []
    per_cell = {}
    for mk, slug in MAY_MODELS.items():
        for proj in MAY_PROJECTS:
            d = sorted((CASES / proj / f"results_compare_runs_winning_{slug}_n10").glob("run_comparison_*"))[-1]
            for f in sorted((d / "raw_runs").glob("run_*.json")):
                run_no = int(re.search(r"run_(\d+)\.json$", f.name).group(1))
                for s in json.loads(f.read_text())["per_story_results"]:
                    for arm in ("baseline", "rag"):
                        n_gen += 1
                        res = s.get(f"{arm}_result")
                        if res is None or len(res.get("requirements") or []) == 0:
                            per_cell[(mk, proj)] = per_cell.get((mk, proj), 0) + 1
                            where.append(f"{mk} {proj} run {run_no} {s['story_id']} {arm}")
    put("may.count.generations_total", n_gen, f"{n_gen:,}")
    tot = sum(per_cell.values())
    put("may.count.no_requirement", tot, str(tot))
    v = per_cell.get(("mistral", "keycloak"), 0)
    put("may.count.no_requirement_mistral_keycloak", v, str(v))
    put("may.count.no_requirement_where", "; ".join(where), "; ".join(where) if where else "none")

    # hours of the archived timers (exact sums of the float milliseconds)
    def secs(folders):
        ms = Fr(0)
        nruns = 0
        for d in folders:
            for f in sorted((d / "raw_runs").glob("run_*.json")):
                c = json.loads(f.read_text())["comparative_results"]
                ms += Fr(c["baseline_time_ms"]) + Fr(c["rag_time_ms"])
                nruns += 1
        return ms / 1000, nruns

    orig, rerun = [], []
    for slug in MAY_MODELS.values():
        for proj in MAY_PROJECTS:
            main_ = sorted((CASES / proj / f"results_compare_runs_winning_{slug}_n10").glob("run_comparison_*"))
            rerun += main_
            if proj == "bitwarden":
                orig += sorted((CASES / proj / f"results_compare_runs_winning_{slug}_n10_bug_pure_doc_only").glob("run_comparison_*"))
            else:
                orig += main_
    so, no = secs(orig)
    sr, nr = secs(rerun)
    put("may.count.hours_original", so, rnd(so / 3600, 1) + " hours")
    put("may.count.hours_with_reruns", sr, rnd(sr / 3600, 1) + " hours")
    NOTES.append(f"May timers: {no} raw runs in the original matrix, {nr} raw runs with the Bitwarden reruns (both should be 200)")


def later_probe():
    """The Mastodon adversarial probe (notebook sections 11 and 13), recounted with own code."""
    import ast
    src = (SEC / "scripts/analyze_adversarial_probe.py").read_text(encoding="utf-8")
    terms = None
    for node in ast.parse(src).body:
        if isinstance(node, ast.Assign) and any(getattr(t, "id", None) == "DOC_TERMS" for t in node.targets):
            terms = ast.literal_eval(node.value)
    assert terms and len(terms) == 19, "DOC_TERMS must have 19 terms"
    root = CASES / "mastodon_adversarial"
    stories = json.loads((root / "user_stories.json").read_text())["user_stories"]
    named = {}
    for s in stories:
        t = "\n".join([s["title"], s["story"]] + list(s.get("acceptance_criteria", [])))
        named[s["id"]] = {x for x in terms if x in t}
    # the template files of the winning prompts: are the counted strings in them? (information)
    tmpl = "\n".join(p.read_text(encoding="utf-8", errors="replace") for p in (SEC / "data/winning_prompts").rglob("*") if p.is_file())
    in_tmpl = sorted(x for x in terms if x in tmpl)
    NOTES.append(f"probe: DOC_TERMS found in data/winning_prompts templates: {in_tmpl or 'none'}")
    docs = "\n".join(p.read_text(encoding="utf-8", errors="replace") for p in (CASES / "mastodon/docs").rglob("*.md"))
    not_in_docs = sorted(x for x in terms if x not in docs)
    NOTES.append(f"probe: DOC_TERMS not found in the .md files of mastodon/docs: {not_in_docs or 'none'}")
    means = {}
    td_only = {}
    for pk, slug in (("qwen3", "qwen3_30b-a3b-instruct-2507-q4_K_M"), ("qwen36", "qwen3_6_latest")):
        rc = sorted((root / f"results_compare_runs_adversarial_{slug}_n5").glob("run_comparison_*"))[-1]
        files = sorted((rc / "raw_runs").glob("run_*.json"))
        if len(files) != 5:
            NOTES.append(f"probe {pk}: {len(files)} run files, not 5")
        runs = [json.loads(f.read_text()) for f in files]
        for mode in ("baseline", "rag"):
            per, per_td = [], []
            for r in runs:
                got, got_td = set(), set()
                for s in r["per_story_results"]:
                    pool = [x for x in terms if x not in named[s["story_id"]]]
                    for q in (s.get(f"{mode}_result") or {}).get("requirements") or []:
                        parts = []
                        for fld in ("title", "description", "acceptance_criteria", "implementation_notes"):
                            val = q.get(fld)
                            if isinstance(val, list):
                                parts += [str(x) for x in val]
                            elif val:
                                parts.append(str(val))
                        txt = "\n".join(parts)
                        got |= {x for x in pool if x in txt}
                        td = (q.get("title") or "") + " " + (q.get("description") or "")
                        got_td |= {x for x in pool if x in td}
                per.append(len(got))
                per_td.append(len(got_td))
            m = mean_fr(Fr(x) for x in per)
            means[(pk, mode)] = m
            td_only[(pk, mode)] = mean_fr(Fr(x) for x in per_td)
            put(f"probe.{pk}.{mode}.docs_only_per_run", per, ", ".join(map(str, per)))
            put(f"probe.{pk}.{mode}.docs_only_mean", m, rnd(m, 1))
    NOTES.append("probe, title and description only (the fields of analyze_adversarial_probe.py): means "
                 + "; ".join(f"{k[0]} {k[1]} {rnd(v, 1)}" for k, v in td_only.items()))
    nbt = re.sub(r"\s+", " ", (SEC / "docs/RAG_ABLATION_LAB_NOTEBOOK.md").read_text(encoding="utf-8"))
    m13 = re.search(r"([0-9.]+) / ([0-9.]+) \(baseline\) vs ([0-9.]+) / ([0-9.]+) \(RAG\) distinct docs-only terms", nbt)
    if not m13:
        put("probe.check.matches_notebook_s13", "not checked: the line of section 13 was not found", "not checked")
        return
    nbv = [Decimal(x) for x in m13.groups()]
    own = [Decimal(rnd(means[k], 1)) for k in (("qwen3", "baseline"), ("qwen36", "baseline"), ("qwen3", "rag"), ("qwen36", "rag"))]
    res = "yes" if nbv == own else f"no: notebook {[str(x) for x in nbv]}, recount {[str(x) for x in own]}"
    put("probe.check.matches_notebook_s13", res, res.split(":")[0])


def later_study2():
    """Study 2 summaries over the 6 cells, from the check's own cell values (EXP) and the stored files."""
    cells = [(mk, p) for mk in S2_MODELS for p in S2_PROJECTS]
    label = {(mk, p): f"{S2_MODELS[mk][0]} on {p.capitalize()}" for mk, p in cells}
    put("s2.summary.n_cells", len(cells), str(len(cells)))

    def extremes(pattern, key, disp):
        vals = []
        for c in cells:
            v = EXP[pattern.format(m=c[0], p=c[1])]["value"]
            if isinstance(v, (int, Fr, Decimal)) and not isinstance(v, bool):
                vals.append((v, c))
        lo = min(v for v, _ in vals)
        hi = max(v for v, _ in vals)
        lo_c = [c for v, c in vals if v == lo]
        hi_c = [c for v, c in vals if v == hi]
        put(f"s2.summary.{key}_min", lo, disp(lo))
        put(f"s2.summary.{key}_max", hi, disp(hi))
        put(f"s2.summary.{key}_min_cell", label[lo_c[0]], label[lo_c[0]])
        put(f"s2.summary.{key}_max_cell", label[hi_c[0]], label[hi_c[0]])
        for nm, cs in (("min", lo_c), ("max", hi_c)):
            if len(cs) > 1:
                NOTES.append(f"s2.summary.{key}_{nm}_cell: {len(cs)} cells share the extreme; the key names the first in model then project order")
        return vals

    for ck in ("c_minus_b", "b_minus_a"):
        vals = extremes("s2.{m}.{p}." + ck + ".mean_pp", f"{ck}.cell_mean", d_pp)
        npos = sum(1 for v, _ in vals if v > 0)
        put(f"s2.summary.{ck}.n_cells_positive", npos, str(npos))
    dzs = [EXP[f"s2.{m}.{p}.b_minus_a.dz"]["value"] for m, p in cells]
    dzs = [x for x in dzs if x is not None]
    put("s2.summary.b_minus_a.dz_min", min(dzs), d_dz(min(dzs)))
    put("s2.summary.b_minus_a.dz_max", max(dzs), d_dz(max(dzs)))
    if len(dzs) != len(cells):
        NOTES.append(f"s2.summary.b_minus_a.dz: d_z is defined in {len(dzs)} of {len(cells)} cells")
    extremes("s2.{m}.{p}.rate.a", "rate_a", d_rate)
    av = [(EXP[f"s2.{m}.{p}.absent.a"]["value"], (m, p)) for m, p in cells]
    hi = max(v for v, _ in av)
    hc = [c for v, c in av if v == hi]
    put("s2.summary.absent_a_max", hi, commas(rnd(hi, 2)))
    put("s2.summary.absent_a_max_cell", label[hc[0]], label[hc[0]])
    if len(hc) > 1:
        NOTES.append(f"s2.summary.absent_a_max_cell: {len(hc)} cells share the highest value")

    # stored arm B passages: fact-sheet coverage and code passages
    code_n = []
    max_passages = 0
    for mk, (mname, slug) in S2_MODELS.items():
        for p in S2_PROJECTS:
            sheets = {s["id"]: s["fact_sheet"] for s in json.loads((S2 / p / "stories.json").read_text())["stories"]}
            frozen = json.loads((S2 / p / "results" / slug / "retrieval_frozen.json").read_text())
            nf = nt = nn = 0
            for sid in sorted(frozen):
                ctx = frozen[sid]["context"]
                ids = {i for i in sheets[sid]["identifiers"] if i}
                hit = {i for i in ids if i in ctx}
                nf += len(hit)
                nt += len(ids)
                nn += 0 if hit else 1
                cl = ctx.split("\n")
                heads = [j for j, ln in enumerate(cl) if re.match(r"### \[\d+\]", ln)]
                max_passages = max(max_passages, len(heads))
                code_n.append(sum(1 for j in heads if j + 1 < len(cl) and cl[j + 1].startswith("### code search hit")))
            pre = f"s2.summary.coverage_b.{mk}.{p}"
            put(pre + ".n_found", nf, str(nf))
            put(pre + ".n_total", nt, str(nt))
            put(pre + ".share", Fr(nf, nt), d_rate(Fr(nf, nt)))
            put(pre + ".n_stories_none", nn, str(nn))
    if len(code_n) != 30:
        NOTES.append(f"s2 stored passages: {len(code_n)} story contexts, not 30")
    put("s2.summary.code_passages_min", min(code_n), str(min(code_n)))
    put("s2.summary.code_passages_max", max(code_n), str(max(code_n)))
    NOTES.append(f"s2 stored passages: the largest number of numbered passages in one story context is {max_passages} (SW-23 says at most 8)")

    # threat mappings in the kept (last) successful records
    ntm = 0
    nlist = 0
    for mk, (mname, slug) in S2_MODELS.items():
        for p in S2_PROJECTS:
            kept = {}
            for x in (S2 / p / "results" / slug / "records.jsonl").read_text(encoding="utf-8").split("\n"):
                if x.strip():
                    r = json.loads(x)
                    kept[(r["story_id"], r["arm"], int(r["run"]))] = r
            for r in kept.values():
                if r.get("error"):
                    continue
                ntm += int(r.get("n_threat_mappings") or 0)
                nlist += len(r.get("threat_mappings") or [])
                nlist += sum(len(q.get("threat_mappings") or []) for q in r.get("requirements") or [] if isinstance(q, dict))
    put("s2.summary.n_threat_mappings", ntm, str(ntm))
    NOTES.append(f"s2 threat mappings: {nlist} entries in any threat_mappings list of the kept successful records "
                 "(cross-check of the field n_threat_mappings)")


def later_storycheck():
    cc = json.loads((S2 / "story_check/crosscheck_2026-11-14.json").read_text(encoding="utf-8"))
    ids = {s["story_id"] for s in cc["stories"] for it in s["accepted"] if str(it["code"]).strip().upper() == "E6"}
    put("fact.storycheck.e6_stories", len(ids), str(len(ids)))


def doc_line_check(got: dict) -> None:
    """For the keys whose value is a statement in a document: does a line that the
    source field names hold the value? (information, goes to NOTES)"""
    files = {"RAG_RETRIEVAL_AUDIT_2026-05-19.md": SEC / "docs/RAG_RETRIEVAL_AUDIT_2026-05-19.md",
             "RAG_ABLATION_LAB_NOTEBOOK.md": SEC / "docs/RAG_ABLATION_LAB_NOTEBOOK.md",
             "CROSS_FAMILY_CONTENT_QUALITY_2026-05-23.md": SEC / "docs/CROSS_FAMILY_CONTENT_QUALITY_2026-05-23.md",
             "MASTER_PLAN_2026-11-14.md": THESIS / "MASTER_PLAN_2026-11-14.md"}
    keys = ["fact.audit.top_cosine_min", "fact.audit.top_cosine_max", "fact.audit.pkce_similarity",
            "fact.config_search.idea19_top1", "fact.judge.relevance_min", "fact.judge.relevance_max",
            "fact.threat.rated_entries", "fact.threat.rated_entries_cut"]
    bad = []
    for k in keys:
        e = got.get(k)
        if not e:
            continue
        src = e.get("source", "")
        fn = next((n for n in files if n in src), None)
        if fn is None:
            bad.append(f"{k}: no known file in the source field")
            continue
        lines = files[fn].read_text(encoding="utf-8").split("\n")
        nums = set()
        for a, b in re.findall(r"lines? (\d+)(?: to (\d+))?", src):
            nums |= set(range(int(a), int(b) + 1)) if b else {int(a)}
        for grp in re.findall(r"lines ((?:\d+, )+\d+)", src):
            nums |= {int(x) for x in grp.split(", ")}
        v = e["value"]
        forms = {str(v)}
        if isinstance(v, float):
            forms |= {f"{v:.3f}", f"{v:.2f}"}
        if not any(any(f in lines[n - 1] for f in forms) for n in nums if 0 < n <= len(lines)):
            bad.append(f"{k}: no cited line of {fn} holds the value")
    NOTES.append("document facts: each cited source line holds the value" if not bad else
                 "document facts, cited lines that do not hold the value: " + "; ".join(bad))


# =========================================================================== #
# Compare
# =========================================================================== #
def story_check():
    """Independent recount of the cross-check of the fact sheets (keys fact.storycheck.*).
    Own code: it does not import sections/story_check.py."""
    folder = Path("/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/study2/story_check")
    cc = json.loads((folder / "crosscheck_2026-11-14.json").read_text(encoding="utf-8"))
    acc_n = rej_n = prop_acc = prop_rej = new_acc = 0
    codes = {"e1": 0, "e2": 0, "e3": 0, "e4": 0, "e5": 0, "e6": 0}
    per_project = {"mastodon": 0, "keycloak": 0, "bitwarden": 0}
    for story in cc["stories"]:
        for item in story["accepted"]:
            acc_n += 1
            codes[item["code"].lower()] += 1
            per_project[story["project"]] += 1
            if item.get("origin") == "proposed":
                prop_acc += 1
            else:
                new_acc += 1
        for item in story["rejected"]:
            rej_n += 1
            if item.get("origin") == "proposed":
                prop_rej += 1
    pre = "fact.storycheck."
    for key, value in [("stories", len(cc["stories"])), ("accepted", acc_n), ("rejected", rej_n),
                       ("proposed_accepted", prop_acc), ("proposed_rejected", prop_rej), ("new_accepted", new_acc)]:
        put(pre + key, value, str(value))
    for code, value in codes.items():
        put(pre + code, value, str(value))
    for project, value in per_project.items():
        put(pre + "accepted." + project, value, str(value))
    v4 = json.loads((folder / "key_changes_v4.json").read_text(encoding="utf-8"))
    removed = added = changed = 0
    for entry in v4.values():
        removed += len(entry["remove_identifiers"])
        added += len(entry["add_identifiers"])
        if entry["remove_identifiers"] or entry["add_identifiers"]:
            changed += 1
    put(pre + "key.identifiers_removed", removed, str(removed))
    put(pre + "key.identifiers_added", added, str(added))
    put(pre + "key.stories_changed", changed, str(changed))
    approval = folder / "approval.json"
    if approval.exists():
        when = json.loads(approval.read_text(encoding="utf-8"))["approved_at"]
        put(pre + "approved_at", when, when[:10])
    # cross-check that is not a key: the scoring-key changes must equal the accepted E1, E2 and E3 identifiers
    want_removed = sum(1 for st in cc["stories"] for it in st["accepted"]
                       if it["code"] in ("E1", "E2") and it["target_kind"] == "identifier")
    NOTES.append(f"story check: identifiers removed in key_changes_v4.json = {removed}; accepted E1 and E2 identifiers in the cross-check = {want_removed}"
                 + ("" if removed == want_removed else "  <-- THESE DIFFER"))


def same(exp, got) -> bool:
    if isinstance(exp, list):
        return isinstance(got, list) and len(exp) == len(got) and all(same(a, b) for a, b in zip(exp, got))
    if exp is None or got is None:
        return exp is None and got is None
    if isinstance(exp, bool) or isinstance(got, bool):
        return exp == got
    if isinstance(exp, str) or isinstance(got, str):
        return isinstance(exp, str) and isinstance(got, str) and exp == got
    if isinstance(exp, dict):
        return isinstance(got, dict) and json.dumps(exp, sort_keys=True) == json.dumps(got, sort_keys=True)
    if isinstance(exp, int) and isinstance(got, int):
        return exp == got
    try:
        return abs(_dec(exp) - _dec(got)) <= Decimal(repr(TOL))
    except Exception:  # noqa: BLE001
        return False


def show(v) -> str:
    if isinstance(v, Fr):
        return repr(float(v))
    if isinstance(v, Decimal):
        return str(v.normalize()) if abs(v) < Decimal("1e12") else str(v)
    if isinstance(v, list):
        return "[" + ", ".join(show(x) for x in v) + "]"
    if isinstance(v, float):
        return repr(v)
    return json.dumps(v, ensure_ascii=False) if isinstance(v, (dict, str)) else str(v)


def cell(s: str) -> str:
    # The report is Markdown for the author: no em-dash character (his writing rule).
    s = s.replace("|", "\\|").replace("\n", " ").replace(EM, "[em-dash]")
    return s if len(s) <= 400 else s[:400] + " ...(cut)"


def self_test() -> None:
    """Hand values for the own test and the rounding (fails loudly)."""
    w = wilcoxon_exact_fr([Fr(1, 10) * k for k in range(1, 6)])
    assert w["p"] == Fr(2, 32) and w["w_plus"] == 15 and w["p_min"] == Fr(2, 32)
    w = wilcoxon_exact_fr([Fr(3), Fr(1), Fr(-2)])
    assert w["p"] == Fr(6, 8)
    w = wilcoxon_exact_fr([Fr(1, 5)] * 4 + [Fr(0)])
    assert w["p"] == Fr(2, 16) and w["n_used"] == 4 and w["n_zero"] == 1
    w = wilcoxon_exact_fr([Fr(0)] * 3)
    assert w["p"] == 1 and w["n_used"] == 0
    w = wilcoxon_exact_fr([Fr(1), Fr(-1)])
    assert w["p"] == 1
    w = wilcoxon_exact_fr([Fr(1, 6), Fr(-1, 6), Fr(1, 3), Fr(1, 2), Fr(2, 3)])  # one tie: ranks 1.5, 1.5, 3, 4, 5
    # doubled ranks 3, 3, 6, 8, 10 (sum 30); tails: sum <= 3 ({}, {3}, {3}) and sum >= 27 (their complements)
    assert w["w_minus"] == Fr(3, 2) and w["p"] == Fr(6, 32)
    assert dz_of([1, 1, 1]) is None and abs(float(dz_of([1, 2, 3])) - 2.0) < 1e-15
    assert rnd(Fr(625, 100), 1) == "6.2" and rnd(Fr(675, 100), 1) == "6.8" and rnd(Fr(-1, 100), 1) == "0.0"
    assert d_pp(Fr(-4, 100)) == "0.0 pp" and d_pp(Fr(104, 10)) == "+10.4 pp" and d_dz(Fr(-1, 1000)) == "0.00"
    assert d_ptext(Fr(2, 2 ** 15)) == "p < 0.0001" and d_ptext(Fr(1, 16)) == "p = 0.0625"
    w1 = wilcoxon_exact_fr([Fr(0)] * 7 + [Fr(1, 4)])
    assert d_p_full(w1) == "p = 1.0000, the smallest value that 1 non-zero difference can give"
    w2 = wilcoxon_exact_fr([Fr(0)] * 6 + [Fr(1, 4), Fr(1, 2)])
    assert d_p_full(w2) == "p = 0.5000, the smallest value that 2 non-zero differences can give"
    assert commas("1234567.5") == "1,234,567.5" and commas("-1234") == "-1,234"
    # whole token of lock 6.2 (hand cases)
    assert not hit_v2("strict", "restricted") and not hit_v2("strict", "non-strict") and hit_v2("strict", "a strict.")
    assert hit_v2("strict", "restricted, then strict") and not hit_v2("--import", "--import-realm")
    assert hit_v2("OIDC_", "OIDC_CLIENT_ID") and not hit_v2("OIDC_", "XOIDC_CLIENT_ID")
    assert not hit_v2("keycloak.conf", "keycloak.config") and hit_v2("keycloak.conf", "in keycloak.conf.")
    assert hit_v2("/api/v1", "x/api/v1 y") and not hit_v2("/api/v1", "/api/v12")
    assert MATCH_RULES["v1"][1]("BCFKS", MATCH_RULES["v1"][0]("use bcfks")) and not ("BCFKS" in "use bcfks")


def main() -> int:
    self_test()
    got = json.loads(NUMBERS.read_text())
    study2()
    sensitivity()
    may()
    facts()
    story_check()
    later_facts()
    later_may()
    later_probe()
    later_study2()
    later_storycheck()
    doc_line_check(got)
    sensitivity_status_check(got)
    NOTES.append(f"scipy exact comparison (tests with no zero and no tie): {SCIPY_CMP['compared']} Study 2 and May tests "
                 f"compared, {len(SCIPY_CMP['differ'])} differ"
                 + (": " + ", ".join(SCIPY_CMP["differ"]) if SCIPY_CMP["differ"] else ""))

    rows = []
    n_ok = n_diff = n_nc = 0
    differ = []
    for key in sorted(got):
        g = got[key]
        if key in NOT_CHECKABLE:
            n_nc += 1
            rows.append((key, show(g.get("value")), "", "not checkable: " + NOT_CHECKABLE[key]))
            continue
        if key not in EXP:
            n_nc += 1
            rows.append((key, show(g.get("value")), "", "not checkable: the check has no definition for this key"))
            continue
        e = EXP[key]
        problems = []
        if not same(e["value"], g.get("value")):
            problems.append("value")
        if e["display"] is not None and e["display"] != g.get("display"):
            problems.append("display")
        if EM in str(g.get("display")):
            problems.append("em-dash in display")
        if problems:
            n_diff += 1
            differ.append(key)
            rows.append((key, f"{show(g.get('value'))} / display {g.get('display')!r}",
                         f"{show(e['value'])} / display {e['display']!r}", "DIFFERS (" + ", ".join(problems) + ")"))
        else:
            n_ok += 1
            rows.append((key, show(g.get("value")), "same", "ok"))
    only_check = sorted(set(EXP) - set(got))

    out = [SEAL, "", "# Check of numbers.json", "",
           "Made by `thesis/numbers/check_numbers.py`, an independent recomputation (it does not import "
           "`stats.py`, the section modules or `analyze_study2.py`; for the open screen of lock 6.6 it imports "
           "`scripts/study2_names.py`, which the lock names as its definition). Do not edit by hand.", "",
           f"Checked {len(got)} keys: {n_ok} ok, {n_diff} differ, {n_nc} not checkable.", "",
           "Rules: tolerance 1e-9 for numbers; counts and text must be equal; the display must equal the "
           "check's own display, made with the rounding rules of `thesis/analysis_lock.md` section 3 "
           "(half to even on the exact value).", ""]
    out += ["## Keys that differ", ""]
    out += [f"- `{k}`" for k in differ] or ["None."]
    out += ["", "## Points for a decision (analyzer and registration disagree)", ""]
    out += [f"- {x}" for x in DECISIONS] or ["None."]
    out += ["", "## Keys that only the check computes (not in numbers.json)", ""]
    out += [f"- `{k}`: {cell(show(EXP[k]['value']))}" for k in only_check] or ["None."]
    out += ["", "## Other cross-checks (not keys)", ""]
    out += [f"- {cell(x)}" for x in NOTES]
    out += ["", "## All keys", "", "| Key | numbers.json | check | Verdict |", "|---|---|---|---|"]
    out += [f"| `{k}` | {cell(a)} | {cell(b)} | {v} |" for k, a, b, v in rows]
    REPORT.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"checked {len(got)} keys: {n_ok} ok, {n_diff} differ, {n_nc} not checkable")
    return 1 if n_diff else 0


if __name__ == "__main__":
    sys.exit(main())
