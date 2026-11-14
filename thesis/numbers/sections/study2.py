"""Section module: Study 2 (lab notebook section 14 design, section 15 run).

build() returns a dict KEY -> entry. It reads files only. It writes nothing and
prints nothing.

Method: thesis/analysis_lock.md, sections 3, 4 and 5.
- The outcome comes from the registered analyzer
  coded_project/secreqgen/scripts/analyze_study2.py (function analyze), imported
  by its path. Its logic is not copied here. Its p-values (scipy) are NOT used.
- Each test and effect size comes from thesis/numbers/stats.py.
- The cell rates, the per-story values and the contrast means must equal
  coded_project/real_test_cases/study2/analysis_2026-11-02.json (tolerance 1e-9).
  The pooled means must equal analysis_pooled_exploratory_2026-11-02.json.
  If they differ, build() raises AssertionError. Do not weaken the assertions.
- Not computed here (job for later, after the story check exists): the
  sensitivity rows V1 to V4, the coverage table and the open screen of lock
  section 6. Their keys are reserved under s2.sens.<variant>.
"""

from __future__ import annotations

import importlib.util
import json
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve()
THESIS = HERE.parents[3]  # .../Thesis
sys.path.insert(0, str(HERE.parents[1]))  # thesis/numbers
import stats  # noqa: E402

STUDY2 = THESIS / "coded_project" / "real_test_cases" / "study2"
ANALYZER = THESIS / "coded_project" / "secreqgen" / "scripts" / "analyze_study2.py"
ANALYSIS_JSON = STUDY2 / "analysis_2026-11-02.json"
POOLED_JSON = STUDY2 / "analysis_pooled_exploratory_2026-11-02.json"
TOL = 1e-9

# key name -> (model name in the records, result folder)
MODELS = {"qwen": ("qwen3.8:27b", "qwen3_8_27b"), "gemma": ("gemma4:26b", "gemma4_26b")}
PROJECTS = ["mastodon", "keycloak", "bitwarden"]
ARMS = ["A", "B", "C", "D"]
ARM_TEXT = {
    "A": "arm A (no project documents)",
    "B": "arm B (frozen retrieved passages)",
    "C": "arm C (the same passages plus the extract-then-cite token list)",
    "D": "arm D (the whole documentation corpus in the prompt)",
}
# Registered order: C minus B is primary and always first (lock 5.1, 5.2).
CONTRASTS = [
    ("c_minus_b", "C", "B", "C-B (primary)", "the primary contrast C minus B"),
    ("b_minus_a", "B", "A", "B-A", "the secondary contrast B minus A"),
    ("d_minus_b", "D", "B", "D-B", "the secondary contrast D minus B"),
]
DZ_WARNING = " Warning: d_z is not stable with 5 stories, because one story can change the spread a lot."
EXPLORATORY = "exploratory, added after the results were read"


def _rel(p: Path) -> str:
    return str(p.relative_to(THESIS))


def _load_analyzer():
    spec = importlib.util.spec_from_file_location("analyze_study2_registered", ANALYZER)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


# --------------------------------------------------------------------------- #
# Display strings (lock 3.5 and decision D11). Rounding happens only here.
# --------------------------------------------------------------------------- #
def fmt_rate(x: float) -> str:
    return f"{100 * x:.1f}%"


def fmt_pp(x_pp: float) -> str:
    r = round(x_pp, 1)
    if r == 0:
        return "0.0 pp"
    return f"{r:+.1f} pp"


def _p_text(p: float) -> str:
    return "p < 0.0001" if p < 0.0001 else f"p = {p:.4f}"


def fmt_p(w: dict, exploratory: bool = False) -> str:
    if w["n_used"] == 0:
        txt = "p = 1.0000, all differences are zero"
    elif abs(w["p"] - w["p_min"]) < 1e-12:
        if w["n_zero"] == 0:
            what = f"{w['n_used']} stories"
        else:
            what = f"{w['n_used']} non-zero difference" + ("" if w["n_used"] == 1 else "s")
        txt = f"{_p_text(w['p'])}, the smallest value that {what} can give"
    else:
        txt = _p_text(w["p"])
    if exploratory:
        txt += f" ({EXPLORATORY})"
    return txt


def fmt_dz(x) -> str:
    if x is None:
        return "not defined"
    s = f"{x:.2f}"
    return "0.00" if s == "-0.00" else s


def fmt_num(x: float, decimals: int = 0) -> str:
    return f"{x:,.{decimals}f}"


# --------------------------------------------------------------------------- #
# Raw records (only loading and counting; the outcome comes from the analyzer)
# --------------------------------------------------------------------------- #
def _read_records(path: Path):
    lines = [json.loads(x) for x in path.read_text().splitlines() if x.strip()]
    latest: dict[tuple, dict] = {}
    for r in lines:  # keep the last line for each (story, arm, run): lock 4.1
        latest[(r["story_id"], r["arm"], r["run"])] = r
    return lines, latest


def build() -> dict:
    out: dict[str, dict] = {}

    def add(key, value, unit, display, definition, source, status):
        assert key not in out, f"duplicate key {key}"
        assert status in ("registered", "exploratory", "descriptive", "corrected", "fact"), status
        out[key] = {
            "value": value,
            "unit": unit,
            "display": display,
            "definition": definition,
            "source": source,
            "status": status,
        }

    an = _load_analyzer()
    reg = {r["project"]: r for r in json.loads(ANALYSIS_JSON.read_text())}
    pooled_reg = json.loads(POOLED_JSON.read_text())
    an_src = f"{_rel(ANALYZER)}, function analyze()"
    reg_src = _rel(ANALYSIS_JSON)

    # pooled[model][contrast] -> list of (project/story, diff)
    pooled: dict[str, dict[str, list]] = {m: {c[0]: [] for c in CONTRASTS} for m in MODELS}
    tot = {"lines": 0, "kept": 0, "err_kept": 0, "err_lines": 0, "reqs": 0, "retries": 0, "empty": 0}
    tot_arm = {m: {a: {"gen": 0, "req": 0} for a in ARMS} for m in MODELS}
    manifests = {}
    all_ts = []
    story_ids = set()

    for proj in PROJECTS:
        rep = an.analyze(proj)
        regp = reg[proj]
        assert "error" not in rep, f"analyzer gives no result for {proj}"
        assert rep["n_records"] == regp["n_records"], f"record count differs from the analysis JSON: {proj}"
        assert rep["n_errors"] == regp["n_errors"], f"error count differs from the analysis JSON: {proj}"
        sheets = {s["id"] for s in json.loads((STUDY2 / proj / "stories.json").read_text())["stories"]}
        story_ids |= {f"{proj}/{s}" for s in sheets}

        for mk, (mname, slug) in MODELS.items():
            pre = f"s2.{mk}.{proj}"
            rdir = STUDY2 / proj / "results" / slug
            rec_path, man_path = rdir / "records.jsonl", rdir / "manifest.json"
            rec_src = _rel(rec_path)
            man = json.loads(man_path.read_text())
            manifests[(mk, proj)] = man
            assert man["model"] == mname, f"manifest model differs: {mk} {proj}"
            lines, latest = _read_records(rec_path)
            assert all(r["model"] == mname for r in lines), f"record model differs: {mk} {proj}"
            m_rep = rep["models"][mname]
            m_reg = regp["models"][mname]

            # ---- assertions against the analysis JSON (tolerance 1e-9) ----
            assert set(m_rep["arms"]) == set(m_reg["arms"]), f"arm set differs: {mk} {proj}"
            for arm in m_rep["arms"]:
                for fld in ("frac_reqs_citing", "distinct_supported", "distinct_unsupported"):
                    a_, b_ = m_rep["arms"][arm][fld], m_reg["arms"][arm][fld]
                    assert abs(a_ - b_) <= TOL, f"cell value {fld} differs from the analysis JSON: {mk} {proj} {arm}"
                assert set(m_rep["per_story"][arm]) == set(m_reg["per_story"][arm]), f"story set differs: {mk} {proj} {arm}"
                for sid, v in m_rep["per_story"][arm].items():
                    a_, b_ = v["frac_reqs_citing"], m_reg["per_story"][arm][sid]["frac_reqs_citing"]
                    assert abs(a_ - b_) <= TOL, f"story value differs from the analysis JSON: {mk} {proj} {arm} {sid}"

            # ---- per arm: rate, counts, cost ----
            kept_by_arm = {a: [r for r in latest.values() if r["arm"] == a] for a in ARMS}
            for arm in ARMS:
                a = arm.lower()
                if arm not in m_rep["arms"]:
                    assert arm == "D" and proj == "keycloak", f"arm {arm} missing in {mk} {proj}"
                    assert not kept_by_arm[arm], "arm D records exist for keycloak"
                    reason = man.get("arm_D_skipped_reason")
                    add(f"{pre}.rate.{a}", "not run", "text", "not run (corpus too large, as registered)",
                        f"Arm D did not run for {proj} with {mname}: the manifest gives the reason \"{reason}\", as section 14 registered.",
                        f"{_rel(man_path)}, field arm_D_skipped_reason", "fact")
                    continue
                t = m_rep["arms"][arm]
                ps = m_rep["per_story"][arm]
                add(f"{pre}.rate.{a}", t["frac_reqs_citing"], "fraction", fmt_rate(t["frac_reqs_citing"]),
                    f"Cell rate of {ARM_TEXT[arm]} for {mname} on {proj}: the share of requirements that cite at least one "
                    "fact-sheet identifier not given by the non-documentation prompt, mean over runs, then over the "
                    f"{t['stories']} stories (lock 4.1 to 4.5).",
                    f"{rec_src}; {an_src}, field arms.{arm}.frac_reqs_citing; equal to {reg_src} (asserted)", "registered")
                add(f"{pre}.rate_per_story.{a}", [[s, ps[s]["frac_reqs_citing"]] for s in sorted(ps)], "fraction",
                    "; ".join(f"{s}: {fmt_rate(ps[s]['frac_reqs_citing'])}" for s in sorted(ps)),
                    f"Story values (mean over the successful runs) of the registered outcome in {ARM_TEXT[arm]}, {mname}, {proj}.",
                    f"{an_src}, field per_story.{arm}", "registered")

                recs = kept_by_arm[arm]
                ok = [r for r in recs if not r.get("error")]
                errs = [r for r in recs if r.get("error")]
                n_req = sum(len(r.get("requirements") or []) for r in ok)
                n_retry = sum(max(0, len(r.get("llm_calls") or []) - 1) for r in recs)
                assert len(ok) == sum(v["n_runs"] for v in ps.values()), f"run count differs from analyzer: {mk} {proj} {arm}"
                tot_arm[mk][arm]["gen"] += len(ok)
                tot_arm[mk][arm]["req"] += n_req
                tot["empty"] += sum(1 for r in ok if not r.get("requirements"))
                add(f"{pre}.n_gen.{a}", len(ok), "count", str(len(ok)),
                    f"Number of successful generations (records kept after the last-line rule, without error) in {ARM_TEXT[arm]}, {mname}, {proj}.",
                    f"{rec_src}, last line for each (story, arm, run)", "fact")
                add(f"{pre}.n_req.{a}", n_req, "count", str(n_req),
                    f"Number of generated requirements in the successful records of {ARM_TEXT[arm]}, {mname}, {proj}.",
                    f"{rec_src}, length of field requirements", "descriptive")
                add(f"{pre}.n_err.{a}", len(errs), "count", str(len(errs)),
                    f"Number of error records left after the single registered retry (hard failures) in {ARM_TEXT[arm]}, {mname}, {proj}.",
                    f"{rec_src}, field error of the kept records", "fact")
                add(f"{pre}.n_retry.{a}", n_retry, "count", str(n_retry),
                    f"Number of JSON parse retries in {ARM_TEXT[arm]}, {mname}, {proj}: for each kept record, the number of entries in llm_calls minus 1 (lock 4.7).",
                    f"{rec_src}, field llm_calls", "descriptive")

                pt = statistics.fmean(r["prompt_tokens"] for r in ok)
                ct = statistics.fmean(r["completion_tokens"] for r in ok)
                sec = statistics.fmean(r["latency_ms"] / 1000 for r in ok)
                add(f"{pre}.prompt_tokens.{a}", pt, "tokens", fmt_num(pt),
                    f"Mean prompt tokens of one generator call, over the {len(ok)} successful generations of {ARM_TEXT[arm]}, {mname}, {proj} (the Stage-A extractor call of arm C is not included).",
                    f"{rec_src}, field prompt_tokens", "descriptive")
                add(f"{pre}.completion_tokens.{a}", ct, "tokens", fmt_num(ct),
                    f"Mean completion tokens for one generation (summed over its parse attempts), over the {len(ok)} successful generations of {ARM_TEXT[arm]}, {mname}, {proj}.",
                    f"{rec_src}, field completion_tokens", "descriptive")
                add(f"{pre}.seconds.{a}", sec, "seconds", fmt_num(sec, 1),
                    f"Mean wall time in seconds for one generation, over the {len(ok)} successful generations of {ARM_TEXT[arm]}, {mname}, {proj} (for arm C it includes the Stage-A extractor call).",
                    f"{rec_src}, field latency_ms", "descriptive")
                add(f"{pre}.prompt_tokens_per_story.{a}", [[s, ps[s]["prompt_tokens"]] for s in sorted(ps)], "tokens",
                    "; ".join(f"{s}: {fmt_num(ps[s]['prompt_tokens'])}" for s in sorted(ps)),
                    f"Mean prompt tokens for each story (mean over its runs) in {ARM_TEXT[arm]}, {mname}, {proj}; section 14 puts these beside D minus B.",
                    f"{an_src}, field per_story.{arm}.prompt_tokens", "descriptive")
                add(f"{pre}.seconds_per_story.{a}", [[s, ps[s]["latency_s"]] for s in sorted(ps)], "seconds",
                    "; ".join(f"{s}: {fmt_num(ps[s]['latency_s'], 1)}" for s in sorted(ps)),
                    f"Mean wall time in seconds for each story (mean over its runs) in {ARM_TEXT[arm]}, {mname}, {proj}; section 14 puts these beside D minus B.",
                    f"{an_src}, field per_story.{arm}.latency_s", "descriptive")

                sup, uns = t["distinct_supported"], t["distinct_unsupported"]
                if arm == "A":
                    sup_def = ("Arm A gets no documentation, so this value is 0 by construction.")
                else:
                    sup_def = ("Mean number of distinct attributable fact-sheet identifiers in one record that occur in the documentation "
                               "that the model got (lock 4.6), mean over runs, then over stories.")
                add(f"{pre}.supported.{a}", sup, "count", fmt_num(sup, 2),
                    f"{ARM_TEXT[arm]}, {mname}, {proj}: " + sup_def,
                    f"{an_src}, field arms.{arm}.distinct_supported; equal to {reg_src} (asserted)", "descriptive")
                add(f"{pre}.absent.{a}", uns, "count", fmt_num(uns, 2),
                    f"{ARM_TEXT[arm]}, {mname}, {proj}: mean number of distinct documented names absent from the supplied documentation "
                    "(the analyzer field distinct_unsupported; for arm A every attributable name), mean over runs, then over stories; "
                    "warning: the counter can only see names that are on the fact sheet, so it cannot measure invented names.",
                    f"{an_src}, field arms.{arm}.distinct_unsupported; equal to {reg_src} (asserted)", "descriptive")

            # ---- registered contrasts, C minus B first ----
            for ckey, x, y, an_name, c_text in CONTRASTS:
                if x not in m_rep["arms"] or y not in m_rep["arms"]:
                    continue
                common = sorted(set(m_rep["per_story"][x]) & set(m_rep["per_story"][y]))
                diffs = [m_rep["per_story"][x][s]["frac_reqs_citing"] - m_rep["per_story"][y][s]["frac_reqs_citing"] for s in common]
                creg = m_reg["contrasts"][an_name]
                assert common == creg["stories"], f"contrast stories differ from the analysis JSON: {mk} {proj} {ckey}"
                mean_d = statistics.fmean(diffs)
                assert abs(mean_d - creg["mean_diff"]) <= TOL, f"contrast mean differs from the analysis JSON: {mk} {proj} {ckey}"
                for s, d in zip(common, diffs):
                    pooled[mk][ckey].append((f"{proj}/{s}", d))
                _contrast_entries(add, pre, ckey, c_text, diffs, common, mname, proj,
                                  f"{an_src} (per_story); stats.wilcoxon_exact and stats.cohen_dz", "registered",
                                  scipy_p=creg["p"])

            # ---- totals ----
            tot["lines"] += len(lines)
            tot["kept"] += len(latest)
            tot["err_lines"] += sum(1 for r in lines if r.get("error"))
            tot["err_kept"] += sum(1 for r in latest.values() if r.get("error"))
            tot["reqs"] += sum(len(r.get("requirements") or []) for r in latest.values() if not r.get("error"))
            tot["retries"] += sum(max(0, len(r.get("llm_calls") or []) - 1) for r in latest.values())
            all_ts += [r["ts"] for r in lines]

    # ---- exploratory pooled tests (D3, lock 5.3) ----
    for mk, (mname, _slug) in MODELS.items():
        preg = pooled_reg[mname]
        for ckey, _x, _y, an_name, c_text in CONTRASTS:
            pairs = pooled[mk][ckey]
            labels = [p for p, _ in pairs]
            diffs = [d for _, d in pairs]
            jkey = an_name.split(" ")[0]
            assert sorted(labels) == sorted(preg[jkey]["pairs"]), f"pooled stories differ from the pooled JSON: {mk} {ckey}"
            assert abs(statistics.fmean(diffs) - preg[jkey]["mean_diff"]) <= TOL, f"pooled mean differs from the pooled JSON: {mk} {ckey}"
            _contrast_entries(add, f"s2.{mk}.pooled", ckey, c_text, diffs, labels, mname, "the three projects pooled",
                              f"{an_src} (per_story of each project); stats.wilcoxon_exact and stats.cohen_dz",
                              "exploratory", scipy_p=preg[jkey]["p"], pooled=True)

    # ---- counts ----
    def count(name, v, definition, source, status="fact"):
        add(f"s2.count.{name}", v, "count", f"{v:,}", definition, source, status)

    rec_glob = "coded_project/real_test_cases/study2/<project>/results/<model>/records.jsonl"
    count("record_lines", tot["lines"], "Number of lines in the six records.jsonl files of Study 2, including superseded lines.", rec_glob)
    count("generations", tot["kept"], "Number of generations: records kept after the last-line rule for each (story, arm, run), over both models, three projects and all arms.", rec_glob)
    count("generations_ok", tot["kept"] - tot["err_kept"], "Number of successful generations (kept records without error).", rec_glob)
    count("error_records_after_retry", tot["err_kept"], "Number of error records left after the single registered retry (hard failures), over all of Study 2.", rec_glob)
    count("error_lines_superseded", tot["err_lines"] - tot["err_kept"], "Number of error lines that a later successful retry of the same (story, arm, run) replaced.", rec_glob)
    count("requirements", tot["reqs"], "Number of generated requirements in the successful generations of Study 2.", rec_glob, "descriptive")
    count("parse_retries", tot["retries"], "Number of JSON parse retries over all kept records: for each record, the number of entries in llm_calls minus 1.", rec_glob, "descriptive")
    count("empty_records", tot["empty"], "Number of successful generations with no requirement (such a record scores 0 by lock 4.5).", rec_glob, "descriptive")
    count("stories", len(story_ids), "Number of distinct documentation-dependent stories in Study 2 (5 for each project).", "coded_project/real_test_cases/study2/<project>/stories.json")
    count("projects", len(PROJECTS), "Number of projects in Study 2.", "PROJECTS in thesis/numbers/sections/study2.py")
    count("models", len(MODELS), "Number of generator models in Study 2; models are never pooled.", "MODELS in thesis/numbers/sections/study2.py")
    for mk, (mname, _s) in MODELS.items():
        for arm in ARMS:
            count(f"{mk}.generations.{arm.lower()}", tot_arm[mk][arm]["gen"], f"Number of successful generations of {mname} in {ARM_TEXT[arm]}, over the projects where the arm ran.", rec_glob)
            count(f"{mk}.requirements.{arm.lower()}", tot_arm[mk][arm]["req"], f"Number of generated requirements of {mname} in {ARM_TEXT[arm]}, over the projects where the arm ran.", rec_glob, "descriptive")

    # ---- run facts from the manifests ----
    man_glob = "coded_project/real_test_cases/study2/<project>/results/<model>/manifest.json"

    def same(getter, what):
        vals = {json.dumps(getter(m), sort_keys=True) for m in manifests.values()}
        assert len(vals) == 1, f"manifests differ in {what}"
        return getter(next(iter(manifests.values())))

    def run(name, v, unit, display, definition, source=man_glob):
        # The value keeps the text as recorded. The display has no em-dash (the author's writing rule).
        em = chr(0x2014)
        display = display.replace(f" {em} ", ": ").replace(em, ", ")
        add(f"s2.run.{name}", v, unit, display, definition, source, "fact")

    ov = same(lambda m: m["ollama"]["version"], "ollama version")
    run("ollama_version", ov, "text", ov, "Ollama version recorded in each of the six Study 2 manifests.")
    cfg = same(lambda m: m["config"], "config")
    run("num_ctx", cfg["num_ctx"], "tokens", f"{cfg['num_ctx']:,}", "Context window (num_ctx) of arms A, B and C, from each manifest.")
    run("num_ctx_d", cfg["num_ctx_D"], "tokens", f"{cfg['num_ctx_D']:,}", "Context window (num_ctx) of arm D, from each manifest.")
    run("temperature", cfg["temperature"], "text", str(cfg["temperature"]), "Sampling temperature of the generator, from each manifest.")
    run("max_tokens", cfg["max_tokens"], "tokens", f"{cfg['max_tokens']:,}", "Largest number of completion tokens for one call, from each manifest.")
    run("top_k", cfg["top_k"], "count", str(cfg["top_k"]), "Number of passages kept by retrieval (top_k), from each manifest.")
    run("similarity_threshold", cfg["similarity_threshold"], "text", str(cfg["similarity_threshold"]), "Cosine similarity threshold of retrieval, from each manifest.")
    run("rerank_candidates", cfg["rerank_candidates"], "count", str(cfg["rerank_candidates"]), "Number of candidates given to the cross-encoder reranker, from each manifest.")
    run("embedding_model", cfg["embedding_model"], "text", cfg["embedding_model"], "Embedding model of retrieval, from each manifest.")
    run("reranker", cfg["reranker"], "text", cfg["reranker"], "Cross-encoder reranker of retrieval, from each manifest.")
    run("json_mode", cfg["json_mode"], "text", cfg["json_mode"], "How JSON output was obtained (no format=json option was sent), as each manifest records it.")
    reps = same(lambda m: m["n_runs"], "n_runs")
    run("repeats", reps, "count", str(reps), "Number of runs (repeats) for each (model, story, arm), from each manifest.")
    ps_ = same(lambda m: m["prompt_sha256"], "prompt hashes")
    run("prompt_sha256", ps_, "text", "; ".join(f"{k}: {v}" for k, v in sorted(ps_.items())), "SHA-256 hash of each prompt template file, the same in each manifest.")
    for mk, (mname, _s) in MODELS.items():
        dg = same(lambda m, mname=mname: m["ollama"]["digests"][mname], f"digest of {mname}")
        run(f"digest.{mk}", dg, "text", dg, f"Ollama digest of the generator {mname}, the same in each manifest.")
        run(f"model_name.{mk}", mname, "text", mname, f"Ollama name of the generator called {mk} in the keys.")
        ag = {m["agent_model"] for (k, _p), m in manifests.items() if k == mk}
        assert len(ag) == 1, f"agent model differs between projects: {mk}"
        ag = ag.pop()
        run(f"agent_model.{mk}", ag, "text", ag, f"Model of the code-search agent and of the Stage-A extractor when {mname} generates (the other family).")
    ldig = same(lambda m: m["ollama"]["digests"].get("llama3:8b"), "llama3 digest")
    run("digest.llama3_8b", ldig, "text", str(ldig), "Ollama digest of llama3:8b recorded in each manifest (not a Study 2 generator).")

    starts = sorted(m["started_at"] for m in manifests.values())
    ends = sorted(m["finished_at"] for m in manifests.values())
    run("started_at", starts[0], "text", starts[0], "Earliest started_at time over the six Study 2 manifests (local time).")
    run("finished_at", ends[-1], "text", ends[-1], "Latest finished_at time over the six Study 2 manifests (local time); the Keycloak gemma4 manifest was rewritten by the retry run.")
    all_ts.sort()
    run("first_record_ts", all_ts[0], "text", all_ts[0], "Earliest ts field over all Study 2 record lines (start time of a generation).", rec_glob)
    run("last_record_ts", all_ts[-1], "text", all_ts[-1], "Latest ts field over all Study 2 record lines (start time of a generation; this is the retried record).", rec_glob)
    for (mk, proj), m in sorted(manifests.items()):
        src = f"coded_project/real_test_cases/study2/{proj}/results/{MODELS[mk][1]}/manifest.json"
        run(f"{mk}.{proj}.started_at", m["started_at"], "text", m["started_at"], f"started_at in the manifest of {m['model']} on {proj} (local time).", src)
        run(f"{mk}.{proj}.finished_at", m["finished_at"], "text", m["finished_at"], f"finished_at in the manifest of {m['model']} on {proj} (local time).", src)
        run(f"{mk}.{proj}.dataset_status", m["dataset_status"], "text", m["dataset_status"], f"Status of {proj}/stories.json at run time, as the manifest of {m['model']} records it.", src)
        run(f"{mk}.{proj}.dataset_sha256", m["dataset_sha256"], "text", m["dataset_sha256"], f"SHA-256 hash of {proj}/stories.json at run time, as the manifest of {m['model']} records it.", src)
        run(f"{mk}.{proj}.corpus_est_tokens", m["corpus_est_tokens"], "tokens", f"{m['corpus_est_tokens']:,}", f"Estimated size in tokens of the {proj} documentation corpus, as the manifest of {m['model']} records it.", src)
        run(f"{mk}.{proj}.n_chunks_ingested", m["n_chunks_ingested"], "count", f"{m['n_chunks_ingested']:,}", f"Number of chunks ingested for {proj}, as the manifest of {m['model']} records it.", src)

    # ---- reserved place for tomorrow (lock section 6) ----
    add("s2.sens.status", "not computed", "text", "not computed yet",
        "The sensitivity rows V1 to V4, the coverage table and the open screen of lock section 6 are not computed yet; "
        "they will use keys s2.sens.<variant>.<model>.<project>.<contrast>.<field> after the story check is complete.",
        "thesis/analysis_lock.md, section 6", "fact")
    return out


def _contrast_entries(add, pre, ckey, c_text, diffs, labels, mname, where, src, status, scipy_p, pooled=False):
    w = stats.wilcoxon_exact(diffs)
    dz = stats.cohen_dz(diffs)
    n = len(diffs)
    mean_pp = 100 * statistics.fmean(diffs)
    k = f"{pre}.{ckey}"
    tag = f" This test is {EXPLORATORY}." if pooled else ""
    unit_txt = f"{n} stories" if not pooled else f"{n} stories of {mname} (three projects pooled; 10 for D minus B, because Keycloak has no arm D)"
    p_corr = ""
    if abs(w["p"] - scipy_p) > TOL:
        p_corr = (" It replaces the scipy value stored in the analysis JSON, which used a normal approximation or broken float ties; "
                  "see corrections_to_earlier_documents.md.")
    floor = (" With 5 stories the smallest possible two-sided p is 0.0625, so no single project can pass 0.05."
             if not pooled else "")
    add(f"{k}.mean_pp", mean_pp, "percentage points", fmt_pp(mean_pp),
        f"Mean paired story difference of the registered outcome for {c_text}, {mname}, {where}, over {unit_txt}, in percentage points.{tag}",
        src, status)
    add(f"{k}.p", w["p"], "p", fmt_p(w, exploratory=pooled),
        f"Exact two-sided Wilcoxon signed-rank p for {c_text}, {mname}, {where}, over {unit_txt}: zero differences dropped, mean ranks for ties, all sign patterns.{floor}{p_corr}{tag}",
        src, status)
    add(f"{k}.p_min", w["p_min"], "p", _p_text(w["p_min"]),
        f"Smallest two-sided p that the {w['n_used']} non-zero differences of {c_text}, {mname}, {where}, can give (2 / 2^n_used).{tag}",
        src, status)
    add(f"{k}.dz", dz, "d_z", fmt_dz(dz),
        f"Cohen's d_z for {c_text}, {mname}, {where}: mean of the story differences divided by their sample standard deviation, zeros included.{DZ_WARNING if not pooled else ''}{tag}",
        src, status)
    for fld, what in (("n_pos", "positive"), ("n_zero", "zero"), ("n_neg", "negative")):
        add(f"{k}.{fld}", w[fld], "count", str(w[fld]),
            f"Number of stories with a {what} difference for {c_text}, {mname}, {where} (a difference below 1e-9 is zero).{tag}",
            src, status)
    add(f"{k}.n_used", w["n_used"], "count", str(w["n_used"]),
        f"Number of non-zero story differences that the exact test of {c_text}, {mname}, {where}, uses.{tag}", src, status)
    add(f"{k}.w_plus", w["w_plus"], "count", f"{w['w_plus']:g}",
        f"Sum of the ranks of the positive differences (W+) for {c_text}, {mname}, {where}.{tag}", src, status)
    add(f"{k}.w_minus", w["w_minus"], "count", f"{w['w_minus']:g}",
        f"Sum of the ranks of the negative differences (W-) for {c_text}, {mname}, {where}.{tag}", src, status)
    add(f"{k}.per_story", [[s, 100 * d] for s, d in zip(labels, diffs)], "percentage points",
        "; ".join(f"{s}: {fmt_pp(100 * d)}" for s, d in zip(labels, diffs)),
        f"The story differences for {c_text}, {mname}, {where}, in percentage points.{tag}", src, status)


if __name__ == "__main__":
    e = build()
    sys.stderr.write(f"{len(e)} entries\n")
