"""Section module: numbers that the first chapter drafts and the wording file still missed.

build() returns dict KEY -> entry (value, unit, display, definition, source, status).
It only reads files and prints nothing. It runs no model.

Key groups (prefix: where the value comes from)
  fact.audit.*, fact.judge.*, fact.config_search.*, fact.threat.*, fact.storycheck.e6_stories,
  fact.may.*.docs_md_files, fact.may.gt_per_story_*
        facts that code reads from a data file, or statements in a document (file and line in "source").
  may.count.*      counts and hours from the raw runs of the May matrix.
  probe.*          the Mastodon adversarial probe (lab notebook sections 11 and 13), recomputed from the raw runs.
  s2.summary.*     summaries of Study 2 over its cells. They take their values from the entries of
                   sections/study2.py and from the stored passages, and keep the status of their inputs.

Rounding follows analysis lock 3.5 and the forms of may_matrix.py and study2.py:
rates one decimal with "%", differences one decimal with sign and "pp", d_z two decimals.
"""

from __future__ import annotations

import glob
import importlib.util
import json
import os
import re
import statistics
import sys

THESIS = "/Users/georgeg/Documents/Uni Docs/Thesis"
CASES = THESIS + "/coded_project/real_test_cases"
SEC = THESIS + "/coded_project/secreqgen"
DOCS = SEC + "/docs"
S2 = CASES + "/study2"
sys.path.insert(0, THESIS + "/thesis/numbers")
sys.path.insert(0, SEC + "/scripts")

PROJECTS5 = ["mastodon", "keycloak", "bitwarden", "gitlab", "mattermost"]
# Documentation folder of each May project (the PROJECTS dict of scripts/run_cross_family_winning_config.py).
DOCS_DIR = {
    "mastodon": "mastodon/docs",
    "keycloak": "extracted_docs_md/keycloak",
    "bitwarden": "bitwarden-test-data",
    "gitlab": "gitlab/docs",
    "mattermost": "mattermost/docs",
}
S2_PROJECTS = ["mastodon", "keycloak", "bitwarden"]
ZERO_PP = 100 * 1e-9  # lock 3.1: a difference below 1e-9 is a zero (in pp)


def _rel(p: str) -> str:
    return p.replace(THESIS + "/", "")


def _load(path: str, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def _lines(path: str) -> list[str]:
    with open(path, encoding="utf-8") as f:
        return f.read().split("\n")


def _find(path: str, pattern: str, start: int = 1):
    """First line (1-based) at or after `start` that matches the pattern; returns (line number, match)."""
    rx = re.compile(pattern)
    for i, ln in enumerate(_lines(path), 1):
        if i >= start:
            m = rx.search(ln)
            if m:
                return i, m
    raise AssertionError(f"pattern not found in {path}: {pattern}")


# ---- display rules (same forms as may_matrix.py and study2.py) ---------------------
def d_rate(x: float) -> str:
    return f"{100 * x:.1f}%"


def d_pp(x_pp: float) -> str:
    s = f"{x_pp:+.1f}"
    return "0.0 pp" if float(s) == 0 else s + " pp"


def d_dz(x) -> str:
    if x is None:
        return "not defined"
    s = f"{x:.2f}"
    return "0.00" if s == "-0.00" else s


def build() -> dict:
    out: dict[str, dict] = {}

    def add(key, value, unit, display, definition, source, status):
        assert key not in out, f"duplicate key {key}"
        out[key] = {"value": value, "unit": unit, "display": display,
                    "definition": definition, "source": source, "status": status}

    # =====================================================================================
    # 1. The audit report (statements in a document, status "fact")
    # =====================================================================================
    ap = DOCS + "/RAG_RETRIEVAL_AUDIT_2026-05-19.md"
    arel = _rel(ap)
    alines = _lines(ap)
    tops: list[tuple[float, int]] = []
    for i, ln in enumerate(alines, 1):
        m = re.search(r"top sim ([0-9.]+)", ln)
        if m:
            tops.append((float(m.group(1)), i))
        m = re.match(r"\| KC-US-\d+ \|.*\| ([0-9.]+) \|\s*$", ln)
        if m:
            tops.append((float(m.group(1)), i))
    assert len(tops) >= 6, "audit table of top cosine scores not found"
    lo = min(tops)
    hi = max(tops)
    lo_lines = sorted({i for v, i in tops if v == lo[0]})
    hi_lines = sorted({i for v, i in tops if v == hi[0]})
    tsrc = (f"{arel}, the top cosine scores of the validation queries (lines {', '.join(str(i) for i in sorted({i for _, i in tops}))}); "
            f"lowest at line {lo_lines[0]}, highest at line {hi_lines[0]}")
    add("fact.audit.top_cosine_min", lo[0], "fraction", f"{lo[0]:.2f}",
        "Lowest of the real top cosine scores that the audit report lists after the fix (all-mpnet-base-v2 on these documents). Cosine similarity, not a percentage.",
        tsrc, "fact")
    add("fact.audit.top_cosine_max", hi[0], "fraction", f"{hi[0]:.2f}",
        "Highest of the real top cosine scores that the audit report lists after the fix. The audit text also says that the highest scores 'top out around 0.55-0.60' (line "
        f"{_find(ap, r'top out')[0] + 1}). Cosine similarity, not a percentage.",
        tsrc, "fact")
    ln_p, m_p = _find(ap, r"Cosine similarity: \*\*([0-9.]+)\*\*")
    add("fact.audit.pkce_similarity", float(m_p.group(1)), "fraction", m_p.group(1),
        "Cosine similarity of the PKCE example in the audit report: the baseline requirement 'Enforce PKCE for Public Clients' against the ground truth "
        "'Authorization Code PKCE Enforcement' (keycloak, qwen3, run 1, story 1). It is below the match threshold 0.85, so it counted as partial and as zero.",
        f"{arel} line {ln_p} (also lines 27 and 514)", "fact")

    # pre-audit story-runs: each story-run entry in the raw files of the 16 pre-audit cells (same files as facts.py)
    n_sr = 0
    n_cells = 0
    for model in ("gemma4", "mistral_small_32", "qwen3", "qwen36"):
        for proj in ("bitwarden", "keycloak", "mastodon", "mattermost"):
            fs = sorted(glob.glob(f"{CASES}/{proj}/results_compare_runs_{model}_n10/run_comparison_*/raw_runs/run_*.json"))
            if fs:
                n_cells += 1
            for f in fs:
                n_sr += len(json.load(open(f))["per_story_results"])
    add("fact.audit.story_runs_archived", n_sr, "count", f"{n_sr:,}",
        "Number of story-runs archived in the raw run files of the 16 pre-audit cells (entries of per_story_results, whether or not a retrieval was logged). "
        "The audit matrix has 16 cells, 10 runs and 8 stories.",
        f"{_rel(CASES)}/<project>/results_compare_runs_<model>_n10/run_comparison_*/raw_runs/run_*.json, length of per_story_results; "
        "see also presentation/council/recount-1278.md", "fact")
    assert n_cells == 16, "the pre-audit matrix must have 16 cells"

    # =====================================================================================
    # 2. Lab notebook and other documents
    # =====================================================================================
    nb = DOCS + "/RAG_ABLATION_LAB_NOTEBOOK.md"
    nrel = _rel(nb)
    ln19, m19 = _find(nb, r"\| \*\*19 hybrid_doc_code_agent\*\* \| \*\*([0-9]+)\*\*")
    ln19b, _ = _find(nb, r"18/40 top-1 relevant", ln19)
    add("fact.config_search.idea19_top1", int(m19.group(1)), "count", m19.group(1),
        "Number of stories (of the 40 May stories) for which idea 19 (combined document and code search) put a relevant passage first, in the "
        "configuration search of lab notebook section 6, Phase C.",
        f"{nrel} line {ln19} (the table of Phase C) and line {ln19b}", "fact")

    # judge: relevance rate of the content judge, range over the 20 cells and both arms
    jp = DOCS + "/CROSS_FAMILY_CONTENT_QUALITY_2026-05-23.md"
    jrows = []
    for i, ln in enumerate(_lines(jp), 1):
        m = re.match(r"\| (mastodon|keycloak|bitwarden|gitlab|mattermost) \| ([^|]+) \| ([0-9.]+) \| ([0-9.]+) \|", ln)
        if m:
            jrows.append((float(m.group(3)), float(m.group(4)), i))
    assert len(jrows) == 20, "the per-cell table of the content judge must have 20 rows"
    jv = [v for r in jrows for v in r[:2]]
    jsrc = f"{_rel(jp)}, per-cell table, columns bl relevance and rg relevance, lines {jrows[0][2]} to {jrows[-1][2]}"
    jdef = ("{what} of the content judge (llama3:8b) over the 20 May cells and both arms, on run_001 of each cell. "
            "Relevance rate = (relevant + 0.5 x partial) / requirements.")
    add("fact.judge.relevance_min", min(jv), "fraction", d_rate(min(jv)), jdef.format(what="Lowest relevance rate"), jsrc, "fact")
    add("fact.judge.relevance_max", max(jv), "fraction", d_rate(max(jv)), jdef.format(what="Highest relevance rate"), jsrc, "fact")

    # threat step sample size, from the master plan
    mp = THESIS + "/MASTER_PLAN_2026-11-14.md"
    l72, m72 = _find(mp, r"Rated sample: ([0-9]+) entries")
    l48, m48 = _find(mp, r"shrinks from [0-9]+ to ([0-9]+) entries")
    add("fact.threat.rated_entries", int(m72.group(1)), "count", m72.group(1),
        "Number of threat entries in the rated sample of the threat agent mapping step (plan).",
        f"{_rel(mp)} line {l72}", "fact")
    add("fact.threat.rated_entries_cut", int(m48.group(1)), "count", m48.group(1),
        "Number of threat entries in the rated sample if the cut list applies (the rating of the links is dropped).",
        f"{_rel(mp)} line {l48}", "fact")

    # =====================================================================================
    # 3. May data files
    # =====================================================================================
    gts = []
    for p in PROJECTS5:
        g = json.load(open(f"{CASES}/{p}/ground_truth.json"))["ground_truth"]
        gts += [len(x["requirements"]) for x in g]
        dd = f"{CASES}/{DOCS_DIR[p]}"
        files = [os.path.join(a, f) for a, _, fs_ in os.walk(dd) for f in fs_]
        md = [f for f in files if f.endswith(".md")]
        add(f"fact.may.{p}.docs_md_files", len(md), "count", str(len(md)),
            f"Number of .md files in the documentation folder of the May project {p}.",
            f"files walked recursively under {_rel(dd)}; the folder is the one in PROJECTS of scripts/run_cross_family_winning_config.py", "fact")
    gsrc = f"{_rel(CASES)}/<project>/ground_truth.json, the five projects, length of requirements for each story"
    add("fact.may.gt_per_story_min", min(gts), "count", str(min(gts)),
        "Smallest number of ground-truth requirements of one May story, over the 40 stories of the five projects.", gsrc, "fact")
    add("fact.may.gt_per_story_max", max(gts), "count", str(max(gts)),
        "Largest number of ground-truth requirements of one May story, over the 40 stories of the five projects.", gsrc, "fact")

    # story check: stories with an accepted E6 correction
    cc = json.load(open(S2 + "/story_check/crosscheck_2026-11-14.json"))
    e6 = sorted(s["story_id"] for s in cc["stories"] if any(x["code"].upper() == "E6" for x in s["accepted"]))
    add("fact.storycheck.e6_stories", len(e6), "count", str(len(e6)),
        "Number of Study 2 stories that the cross-check of 14 November 2026 marked with code E6 (a story that needs the documentation only in part): "
        "stories with at least one accepted correction of code E6.",
        "coded_project/real_test_cases/study2/story_check/crosscheck_2026-11-14.json, field stories[].accepted[].code", "fact")

    # =====================================================================================
    # 4. May matrix counts from the raw runs
    # =====================================================================================
    mm = _load(THESIS + "/thesis/numbers/sections/may_matrix.py", "thesis_numbers_extras_may_matrix").build()
    f1z, f1r = {}, {}
    for k, e in mm.items():
        m = re.match(r"may\.(\w+)\.(\w+)\.story\.([\w-]+)\.f1_(zero_shot|rag)$", k)
        if m:
            (f1z if m.group(4) == "zero_shot" else f1r)[(m.group(1), m.group(2), m.group(3))] = e["value"]
    assert set(f1z) == set(f1r) and len(f1z) == 160, "the May matrix must have 160 story pairs"
    msrc = ("sections/may_matrix.py entries may.<model>.<project>.story.<id>.f1_zero_shot and .f1_rag "
            "(story value = mean over the runs of the raw story F1; coded_project/real_test_cases/<project>/results_compare_runs_winning_<model>_n10)")
    tol = 1e-12
    n_pairs = len(f1z)
    n_zs0 = sum(1 for v in f1z.values() if abs(v) < tol)
    n_rg0 = sum(1 for v in f1r.values() if abs(v) < tol)
    n_both0 = sum(1 for k in f1z if abs(f1z[k]) < tol and abs(f1r[k]) < tol)
    n_diff0 = sum(1 for k in f1z if abs(f1r[k] - f1z[k]) < tol)
    add("may.count.story_pairs", n_pairs, "count", str(n_pairs),
        "Number of May story pairs: 8 stories in each of the 20 cells (40 stories by 4 models). Each pair is the story F1 of the two arms.", msrc, "descriptive")
    add("may.count.zs_f1_zero", n_zs0, "count", str(n_zs0),
        "Number of the 160 May story values of the zero-shot arm with a mean F1 of exactly zero (no run of the story produced a match).", msrc, "descriptive")
    add("may.count.rag_f1_zero", n_rg0, "count", str(n_rg0),
        "Number of the 160 May story values of the RAG arm with a mean F1 of exactly zero.", msrc, "descriptive")
    add("may.count.both_zero", n_both0, "count", str(n_both0),
        "Number of the 160 May story pairs where both arms have a mean F1 of exactly zero.", msrc, "descriptive")
    add("may.count.diff_zero", n_diff0, "count", str(n_diff0),
        "Number of the 160 May story pairs where the mean F1 difference (RAG minus zero-shot) is zero (below 1e-9 in the lock; here equal to within 1e-12). It includes the pairs where both arms are zero.",
        msrc, "descriptive")

    # generations that returned no requirement (result missing or an empty list), latest run folder of each cell
    slugs = {"qwen3": "qwen3_30b-a3b-instruct-2507-q4_K_M", "qwen36": "qwen3_6_latest",
             "gemma4": "gemma4_26b", "mistral": "mistral-small3_2_24b"}
    nreq = {}
    where = []
    n_gen = 0
    for mk, slug in slugs.items():
        for p in PROJECTS5:
            base = f"{CASES}/{p}/results_compare_runs_winning_{slug}_n10"
            runs = sorted(glob.glob(base + "/run_comparison_*"))
            d = runs[-1]
            for f in sorted(glob.glob(d + "/raw_runs/run_*.json")):
                run_id = os.path.basename(f)[4:7]
                for s in json.load(open(f))["per_story_results"]:
                    for arm in ("baseline", "rag"):
                        n_gen += 1
                        r = s.get(arm + "_result")
                        if not r or not (r.get("requirements") or []):
                            nreq[(mk, p)] = nreq.get((mk, p), 0) + 1
                            where.append(f"{mk} {p} run {int(run_id)} {s['story_id']} {arm}")
    tot_nr = sum(nreq.values())
    nsrc = "coded_project/real_test_cases/<project>/results_compare_runs_winning_<model>_n10/run_comparison_*/raw_runs/run_NNN.json, fields per_story_results[].baseline_result and rag_result"
    add("may.count.generations_total", n_gen, "count", f"{n_gen:,}",
        "Number of generations (story-runs by arm) in the 20 May cells: 20 cells, 10 runs, 8 stories, 2 arms.", nsrc, "fact")
    add("may.count.no_requirement", tot_nr, "count", str(tot_nr),
        "Number of generations in the 20 May cells whose result is missing or has no requirement. The pipeline scores each as an F1 of zero.", nsrc, "fact")
    add("may.count.no_requirement_mistral_keycloak", nreq.get(("mistral", "keycloak"), 0), "count", str(nreq.get(("mistral", "keycloak"), 0)),
        "Number of generations with no requirement in the cell of mistral-small3.2:24b on Keycloak.", nsrc, "fact")
    add("may.count.no_requirement_where", "; ".join(where), "text", "; ".join(where) if where else "none",
        "Where the generations with no requirement are: model, project, run, story, arm.", nsrc, "fact")

    # hours of generation from the archived timers
    def hours(dirs):
        ms = 0
        for d in dirs:
            for f in sorted(glob.glob(d + "/raw_runs/run_*.json")):
                c = json.load(open(f))["comparative_results"]
                ms += c["baseline_time_ms"] + c["rag_time_ms"]
        return ms / 1000 / 3600

    alld = sorted(glob.glob(CASES + "/*/results_compare_runs_winning_*/run_comparison_*"))
    alld = [d for d in alld if d.split("/")[-3] in PROJECTS5]
    bug = [d for d in alld if d.split("/")[-2].endswith("_bug_pure_doc_only")]
    orig = [d for d in alld if d.split("/")[-3] != "bitwarden" or d in bug]
    fixed = [d for d in alld if d not in bug]
    hsrc = ("coded_project/real_test_cases/<project>/results_compare_runs_winning_*/run_comparison_*/raw_runs/run_NNN.json, "
            "sum of comparative_results.baseline_time_ms + rag_time_ms; timer definition in src/secreqgen/evaluation/baseline.py")
    h_o, h_f = hours(orig), hours(fixed)
    add("may.count.hours_original", h_o * 3600, "seconds", f"{h_o:.1f} hours",
        "Hours of recorded arm execution of the original May matrix (200 raw runs: the four Bitwarden cells in the folders marked bug_pure_doc_only, "
        "20 to 22 May 2026), from the archived timers of both arms. The value is in seconds.", hsrc, "fact")
    add("may.count.hours_with_reruns", h_f * 3600, "seconds", f"{h_f:.1f} hours",
        "The same sum when the four Bitwarden cells are the later reruns of 23 May (the folders the May matrix analysis uses). The value is in seconds.", hsrc, "fact")

    # =====================================================================================
    # 5. The adversarial probe (lab notebook section 11, recount of section 13)
    # =====================================================================================
    ap_mod = _load(SEC + "/scripts/analyze_adversarial_probe.py", "thesis_numbers_extras_probe")
    root = ap_mod.ROOT
    stories = json.load(open(root / "user_stories.json"))["user_stories"]
    in_prompt = {}
    for s in stories:
        t = s["title"] + " " + s["story"] + " " + " ".join(s.get("acceptance_criteria", []))
        in_prompt[s["id"]] = ap_mod.find_terms(t, ap_mod.DOC_TERMS)
    probe_models = {"qwen3": "qwen3_30b-a3b-instruct-2507-q4_K_M", "qwen36": "qwen3_6_latest"}
    fields = ("title", "description", "acceptance_criteria", "implementation_notes")
    probe_vals = {}
    for pk, slug in probe_models.items():
        d = root / f"results_compare_runs_adversarial_{slug}_n5"
        rc = sorted(d.glob("run_comparison_*"))[-1]
        files = sorted((rc / "raw_runs").glob("run_*.json"))
        assert len(files) == 5, "the probe has 5 runs for each model"
        for mode in ("baseline", "rag"):
            per = []
            for f in files:
                terms = set()
                for s in json.load(open(f))["per_story_results"]:
                    pool = set(ap_mod.DOC_TERMS) - in_prompt[s["story_id"]]
                    for q in (s.get(mode + "_result") or {}).get("requirements", []) or []:
                        tx = " ".join(" ".join(map(str, q[k])) if isinstance(q.get(k), list) else str(q.get(k) or "") for k in fields)
                        terms |= ap_mod.find_terms(tx, ap_mod.DOC_TERMS) & pool
                per.append(len(terms))
            probe_vals[(pk, mode)] = per
            m = statistics.fmean(per)
            arm = "no-documentation" if mode == "baseline" else "RAG"
            psrc = (f"{_rel(str(rc))}/raw_runs/run_001.json to run_005.json; DOC_TERMS and find_terms of scripts/analyze_adversarial_probe.py; "
                    "text = title, description, acceptance_criteria and implementation_notes of each requirement; "
                    "terms in the story title, story text and acceptance criteria are subtracted; union over the 5 stories")
            add(f"probe.{pk}.{mode}.docs_only_per_run", per, "count", ", ".join(map(str, per)),
                f"Number of distinct Mastodon names that only the documentation contains, in the {arm} arm, {pk}, for each of the 5 runs (fixed list of 19 terms; "
                "'only the documentation' means the story did not name it).", psrc, "descriptive")
            add(f"probe.{pk}.{mode}.docs_only_mean", m, "count", f"{m:.1f}",
                f"Mean over the 5 runs of the number of distinct names that only the documentation contains, in the {arm} arm, {pk} (probe of lab notebook section 11).",
                psrc, "descriptive")
    # compare with the value in lab notebook section 13
    txt = re.sub(r"\s+", " ", open(nb, encoding="utf-8").read())
    m13 = re.search(r"0\.0 / ([0-9.]+) \(baseline\) vs ([0-9.]+) / ([0-9.]+) \(RAG\)", txt)
    if m13:
        want = (0.0, float(m13.group(1)), float(m13.group(2)), float(m13.group(3)))
        got = tuple(round(statistics.fmean(probe_vals[k]), 1) for k in
                    (("qwen3", "baseline"), ("qwen36", "baseline"), ("qwen3", "rag"), ("qwen36", "rag")))
        res = "yes" if want == got else f"no: notebook {want}, recount {got}"
    else:
        res = "not checked: the line of section 13 was not found"
    add("probe.check.matches_notebook_s13", res, "text", res.split(":")[0],
        "Whether the four recounted means equal the values of lab notebook section 13 (0.0 and 0.2 for the no-documentation arm; 7.2 and 6.6 for the RAG arm, qwen3 and qwen3.6).",
        f"{nrel}, section 13 (Codex recount); this module", "fact")

    # =====================================================================================
    # 6. Study 2 summaries
    # =====================================================================================
    s2m = _load(THESIS + "/thesis/numbers/sections/study2.py", "thesis_numbers_extras_study2")
    s2 = s2m.build()
    MODELS = s2m.MODELS  # key -> (name, folder)
    cells = [(mk, p) for mk in MODELS for p in S2_PROJECTS]  # 6 cells
    label = {(mk, p): f"{MODELS[mk][0]} on {p.capitalize()}" for mk, p in cells}
    ssrc = "sections/study2.py entries s2.<model>.<project>.<field> (6 cells)"
    add("s2.summary.n_cells", len(cells), "count", str(len(cells)),
        "Number of Study 2 cells (2 models by 3 projects).", "MODELS and PROJECTS of sections/study2.py", "fact")

    def span(prefix_fmt, ckey_text, field, fmt, unit, status, defn_what, key):
        """Min and max of one field over the cells; also the cell of each."""
        vals = []
        for c in cells:
            e = s2.get(prefix_fmt.format(m=c[0], p=c[1]))
            assert e is not None, f"missing entry {prefix_fmt.format(m=c[0], p=c[1])}"
            if isinstance(e["value"], (int, float)):
                vals.append((e["value"], c))
        lo_, hi_ = min(vals, key=lambda x: x[0]), max(vals, key=lambda x: x[0])
        src = f"{ssrc}; key pattern {prefix_fmt}"
        add(f"s2.summary.{key}_min", lo_[0], unit, fmt(lo_[0]), f"Lowest {defn_what} over the cells that have a value.", src, status)
        add(f"s2.summary.{key}_max", hi_[0], unit, fmt(hi_[0]), f"Highest {defn_what} over the cells that have a value.", src, status)
        add(f"s2.summary.{key}_min_cell", label[lo_[1]], "text", label[lo_[1]], f"The cell with the lowest {defn_what}.", src, status)
        add(f"s2.summary.{key}_max_cell", label[hi_[1]], "text", label[hi_[1]], f"The cell with the highest {defn_what}.", src, status)
        return vals

    for ck, ctext in (("c_minus_b", "C minus B (primary)"), ("b_minus_a", "B minus A")):
        vals = span("s2.{m}.{p}." + ck + ".mean_pp", ctext, "mean_pp", d_pp, "percentage points", "registered",
                    f"cell mean difference of the story values, {ctext}", f"{ck}.cell_mean")
        n_pos = sum(1 for v, _ in vals if v > ZERO_PP)
        add(f"s2.summary.{ck}.n_cells_positive", n_pos, "count", str(n_pos),
            f"Number of the {len(cells)} cells where the mean difference of {ctext} is above zero (a difference below 1e-9 is a zero).",
            f"{ssrc}; key pattern s2.<model>.<project>.{ck}.mean_pp", "registered")
    # d_z of B minus A
    dzs = []
    for c in cells:
        e = s2[f"s2.{c[0]}.{c[1]}.b_minus_a.dz"]
        if isinstance(e["value"], (int, float)):
            dzs.append((e["value"], c))
    add("s2.summary.b_minus_a.dz_min", min(dzs)[0], "d_z", d_dz(min(dzs)[0]),
        "Lowest cell d_z of B minus A, over the cells where d_z is defined. Warning: d_z is not stable with 5 stories.", ssrc + "; key pattern s2.<model>.<project>.b_minus_a.dz", "registered")
    add("s2.summary.b_minus_a.dz_max", max(dzs)[0], "d_z", d_dz(max(dzs)[0]),
        "Highest cell d_z of B minus A, over the cells where d_z is defined. Warning: d_z is not stable with 5 stories.", ssrc + "; key pattern s2.<model>.<project>.b_minus_a.dz", "registered")
    # rate of arm A and absent names of arm A
    span("s2.{m}.{p}.rate.a", "arm A", "rate", d_rate, "fraction", "registered", "cell rate of the registered outcome in arm A", "rate_a")
    avals = [(s2[f"s2.{c[0]}.{c[1]}.absent.a"]["value"], c) for c in cells]
    amax = max(avals, key=lambda x: x[0])
    add("s2.summary.absent_a_max", amax[0], "count", f"{amax[0]:,.2f}",
        "Highest cell mean, in arm A, of the distinct documented names that are absent from the supplied documentation (for each story; mean over runs, then over stories). "
        "The counter only sees names on the fact sheet, so it cannot measure invented names.", ssrc + "; key pattern s2.<model>.<project>.absent.a", "descriptive")
    add("s2.summary.absent_a_max_cell", label[amax[1]], "text", label[amax[1]],
        "The cell with the highest mean of distinct documented names absent from the supplied documentation in arm A.", ssrc, "descriptive")

    # stored passages: code passages for each story, and the coverage of the fact-sheet identifiers
    an = s2m._load_analyzer()
    code_counts = []
    for mk, (mname, slug) in MODELS.items():
        for p in S2_PROJECTS:
            frozen = json.load(open(f"{S2}/{p}/results/{slug}/retrieval_frozen.json"))
            _data, sheets = an.load_project(p)
            n_found = n_tot = n_none = 0
            for sid, v in frozen.items():
                ctx = v["context"]
                code_counts.append(len(re.findall(r"^### \[\d+\][^\n]*\n### code search hit", ctx, re.M)))
                ids = sorted(set(sheets[sid]["identifiers"]))
                f_ = an.found(ctx, ids)
                n_found += len(f_)
                n_tot += len(ids)
                n_none += 0 if f_ else 1
            csrc = (f"coded_project/real_test_cases/study2/{p}/results/{slug}/retrieval_frozen.json (context) and {p}/stories.json (fact_sheet.identifiers); "
                    "match as registered: case-sensitive substring (analyze_study2.found)")
            kk = f"s2.summary.coverage_b.{mk}.{p}"
            add(kk + ".n_found", n_found, "count", str(n_found),
                f"Number of fact-sheet identifiers (summed over the 5 stories of {p}) that the stored arm B passages of their story contain, for {mname}.", csrc, "descriptive")
            add(kk + ".n_total", n_tot, "count", str(n_tot),
                f"Number of distinct fact-sheet identifiers, summed over the 5 stories of {p}.", csrc, "descriptive")
            add(kk + ".share", n_found / n_tot, "fraction", d_rate(n_found / n_tot),
                f"Share of the fact-sheet identifiers of the 5 {p} stories that the stored arm B passages contain, for {mname} (lock 6.5; no test).", csrc, "descriptive")
            add(kk + ".n_stories_none", n_none, "count", str(n_none),
                f"Number of the 5 {p} stories whose stored arm B passages contain no fact-sheet identifier, for {mname}.", csrc, "descriptive")
    assert len(code_counts) == 30
    cpsrc = ("coded_project/real_test_cases/study2/<project>/results/<model>/retrieval_frozen.json, field context: "
             "passages whose numbered header line is followed by '### code search hit'; 15 stories by 2 models")
    add("s2.summary.code_passages_min", min(code_counts), "count", str(min(code_counts)),
        "Smallest number of code-file passages among the stored passages of one story (15 stories, both models).", cpsrc, "descriptive")
    add("s2.summary.code_passages_max", max(code_counts), "count", str(max(code_counts)),
        "Largest number of code-file passages among the stored passages of one story (15 stories, both models).", cpsrc, "descriptive")

    # threat mappings in the Study 2 records
    n_tm = 0
    for mk, (mname, slug) in MODELS.items():
        for p in S2_PROJECTS:
            _lines_, latest = s2m._read_records(__import__("pathlib").Path(f"{S2}/{p}/results/{slug}/records.jsonl"))
            n_tm += sum(int(r.get("n_threat_mappings") or 0) for r in latest.values() if not r.get("error"))
    add("s2.summary.n_threat_mappings", n_tm, "count", str(n_tm),
        "Sum of the field n_threat_mappings over the successful Study 2 records (last line for each story, arm and run). "
        "It counts threat mappings in the generated requirements; the output format had a field for them that no prompt filled.",
        "coded_project/real_test_cases/study2/<project>/results/<model>/records.jsonl, field n_threat_mappings", "fact")
    return out


if __name__ == "__main__":
    sys.stderr.write(f"{len(build())} entries\n")
