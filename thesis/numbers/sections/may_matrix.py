"""Section module: the post-audit May 2026 matrix (4 models x 5 projects).

Method: thesis/analysis_lock.md, section 10 (unit = story, 8 per cell; value =
mean over the 10 runs; exact Wilcoxon from stats.py; no pooled test) and
section 11.2 (EE1 description).
build() returns dict KEY -> entry. It only reads files and prints nothing.
Rounding (lock 3.5): rates and differences one decimal; p four decimals;
d_z two decimals; "not defined" when a function gives no value.
"""

from __future__ import annotations

import glob
import json
import statistics
import sys

THESIS = "/Users/georgeg/Documents/Uni Docs/Thesis"
CASES = THESIS + "/coded_project/real_test_cases"
sys.path.insert(0, THESIS + "/thesis/numbers")
import stats  # noqa: E402

MODELS = {
    "qwen3": "qwen3_30b-a3b-instruct-2507-q4_K_M",
    "qwen36": "qwen3_6_latest",
    "gemma4": "gemma4_26b",
    "mistral": "mistral-small3_2_24b",
}
PROJECTS = ["mastodon", "keycloak", "bitwarden", "gitlab", "mattermost"]
METRICS = (("f1", "f1_score"), ("recall", "recall"), ("precision", "precision"))
GT = " The ground truth was written by AI."
FALLBACK_LEN = 41
# Lock 3.1: a difference below 1e-9 is a zero. The mean differences here are in
# percentage points (100 times the fraction), so the limit is 100 * 1e-9.
ZERO_PP = 100 * stats.TOL


# ---- display rules, in one place ------------------------------------------
def d_rate(x):
    return f"{100 * x:.1f}%"


def d_pp(x):
    s = f"{x:+.1f}"
    return "0.0 pp" if float(s) == 0 else s + " pp"


def d_p(w):
    p = w["p"]
    if w["n_used"] == 0:
        return "p = 1.0000, all differences are zero"
    s = "p < 0.0001" if p < 0.0001 else f"p = {p:.4f}"
    if abs(p - w["p_min"]) < 1e-12:
        # lock 3.3: "N stories" when no zero difference, else "N non-zero differences"
        what = f"{w['n_used']} stories" if w["n_zero"] == 0 else f"{w['n_used']} non-zero difference" + ("" if w["n_used"] == 1 else "s")
        s += f", the smallest value that {what} can give"
    return s


def d_dz(x):
    if x is None:
        return "not defined"
    s = f"{x:.2f}"
    return "0.00" if s == "-0.00" else s


def _cell_dir(project, slug):
    base = f"{CASES}/{project}/results_compare_runs_winning_{slug}_n10"
    runs = sorted(glob.glob(base + "/run_comparison_*"))
    return runs[-1] if runs else None


def build():
    out = {}

    def add(key, value, unit, display, definition, source, status="descriptive"):
        out[key] = {"value": value, "unit": unit, "display": display,
                    "definition": definition, "source": source, "status": status}

    n_cells = n_ok = n_fail = 0
    cell = {}  # (model, project) -> dict of per-cell results for the summary
    for mkey, slug in MODELS.items():
        for proj in PROJECTS:
            n_cells += 1
            pre = f"may.{mkey}.{proj}"
            d = _cell_dir(proj, slug)
            if d is None:
                add(pre + ".note", "cell folder not found", "text", "cell folder not found",
                    f"Fact about the cell {mkey} {proj}.",
                    f"{CASES}/{proj}/results_compare_runs_winning_{slug}_n10", "fact")
                continue
            rel = d.replace(THESIS + "/", "")
            rep = json.load(open(d + "/multi_run_report.json"))
            runs = [json.load(open(f)) for f in sorted(glob.glob(d + "/raw_runs/run_*.json"))]
            src = (f"{rel}/multi_run_report.json (arm means) and {rel}/raw_runs/run_NNN.json "
                   f"(per-story values, mean over the runs)")

            sids, vals, rlen = [], {}, []
            runs_ok = {}
            n_missing = 0
            for run in runs:
                for s in run["per_story_results"]:
                    sid = s["story_id"]
                    if sid not in sids:
                        sids.append(sid)
                    rr = s.get("rag_result")
                    c = rr.get("retrieval_context") if rr else None
                    rlen.append(len(c) if isinstance(c, str) else 0)
                    bm, rm = s.get("baseline_metrics"), s.get("rag_metrics")
                    if not bm or not rm:
                        n_missing += 1
                        continue
                    v = vals.setdefault(sid, {})
                    for met, k in METRICS:
                        v.setdefault(("zs", met), []).append(bm[k])
                        v.setdefault(("rag", met), []).append(rm[k])
                    runs_ok[sid] = runs_ok.get(sid, 0) + 1
            n_runs, n_stories = len(runs), len(sids)
            notes = []
            if n_runs != 10 or n_stories != 8 or n_missing:
                notes.append(f"The cell has {n_runs} raw runs and {n_stories} stories; "
                             f"{n_missing} story-runs lack the metrics of one arm.")
            if rep.get("n_runs") != n_runs:
                notes.append(f"The report says n_runs = {rep.get('n_runs')}, but {n_runs} raw run files exist.")
            if notes:
                t = " ".join(notes)
                add(pre + ".note", t, "text", t,
                    f"Fact about the cell {mkey} {proj}: it differs from 8 stories and 10 runs.", src, "fact")
            else:
                n_ok += 1

            fail = sum(1 for x in rlen if x == FALLBACK_LEN)
            mn = min(rlen) if rlen else None
            med = statistics.median(rlen) if rlen else None
            rsrc = f"{rel}/raw_runs/run_NNN.json: length of rag_result.retrieval_context over all story-runs"
            add(pre + ".retrieval_min_len", mn, "characters", str(mn),
                "Smallest length of the retrieved context over all stories and runs of the cell. 41 means the audit bug.", rsrc, "fact")
            add(pre + ".retrieval_median_len", med, "characters", f"{med:g}" if med is not None else "none",
                "Median length of the retrieved context over all stories and runs of the cell.", rsrc, "fact")
            add(pre + ".retrieval_fallback_count", fail, "count", str(fail),
                "Number of story-runs of the cell whose retrieved context has 41 characters (the fallback string). One or more makes the cell a retrieval failure (lock 10.1).", rsrc, "fact")
            if fail:
                n_fail += 1

            add(pre + ".n_runs", n_runs, "count", str(n_runs), "Number of raw paired runs found in the cell.", src, "fact")
            add(pre + ".n_stories", n_stories, "count", str(n_stories), "Number of stories in the cell.", src, "fact")
            used = min(runs_ok.values()) if runs_ok else 0
            add(pre + ".n_runs_used", used, "count", str(used),
                "Smallest number of runs, over the stories, that have the metrics of both arms and so enter the story values.", src, "fact")

            # arm means (report), checked against the raw runs
            for arm, agg, ak in (("zero_shot", "baseline_aggregate", "zs"), ("rag", "rag_aggregate", "rag")):
                for met, k in METRICS:
                    m = rep[agg][k]["mean"]
                    extra = GT if met == "f1" else ""
                    add(f"{pre}.{arm}.{met}", m, "fraction", d_rate(m),
                        f"Mean {met} of the {arm.replace('_', '-')} arm over the {n_runs} runs, by semantic matching "
                        f"(match threshold 0.85, partial threshold 0.70) against the ground truth. Each run value is the "
                        f"pipeline aggregate over all stories of that run (field {agg}), not a mean of story values; "
                        f"for the lock unit (the story) see {pre}.{arm}.{met}_story_mean." + extra, src)

            ids = sorted(vals)
            cres = {}
            for met, k in METRICS:
                zs = [statistics.fmean(vals[i][("zs", met)]) for i in ids]
                rg = [statistics.fmean(vals[i][("rag", met)]) for i in ids]
                df = [r - z for r, z in zip(rg, zs)]
                e = GT if met == "f1" else ""
                for arm, xs in (("zero_shot", zs), ("rag", rg)):
                    sm = statistics.fmean(xs)
                    add(f"{pre}.{arm}.{met}_story_mean", sm, "fraction", d_rate(sm),
                        f"Mean over the {len(ids)} stories of the per-story {met} of the {arm.replace('_', '-')} arm "
                        f"(each story value is the mean over its runs; lock 10.2 and 11.2a)." + e,
                        f"{rel}/raw_runs/run_NNN.json (per-story values, mean over the runs, then over the stories)")
                cres.setdefault("story_mean", {})[met] = (statistics.fmean(zs), statistics.fmean(rg))
                if met == "f1":
                    for i, z, r, x in zip(ids, zs, rg, df):
                        kk = f"{pre}.story.{i.lower()}"
                        add(kk + ".f1_zero_shot", z, "fraction", d_rate(z),
                            f"Mean F1 over the runs of the zero-shot arm for story {i}." + GT, src)
                        add(kk + ".f1_rag", r, "fraction", d_rate(r),
                            f"Mean F1 over the runs of the RAG arm for story {i}." + GT, src)
                        add(kk + ".f1_diff", x * 100, "percentage points", d_pp(x * 100),
                            f"Mean F1 of RAG minus mean F1 of zero-shot for story {i}, in percentage points." + GT, src)
                w = stats.wilcoxon_exact(df)
                dz = stats.cohen_dz(df)
                md = statistics.fmean(df) * 100 if df else 0.0
                cres[met] = (md, w)
                ts = src + "; stats.wilcoxon_exact and stats.cohen_dz over the per-story mean differences"
                e = GT if met == "f1" else ""
                add(f"{pre}.{met}.diff_mean", md, "percentage points", d_pp(md),
                    f"Mean over stories of (RAG {met} minus zero-shot {met}), in percentage points." + e, ts, "post_hoc")
                add(f"{pre}.{met}.wilcoxon_p", w["p"], "p", d_p(w),
                    f"Exact two-sided Wilcoxon signed-rank p over the per-story {met} differences (RAG minus zero-shot); zero differences are dropped." + e, ts, "post_hoc")
                add(f"{pre}.{met}.wilcoxon_p_min", w["p_min"], "p", f"{w['p_min']:.4f}",
                    "Smallest two-sided p that the number of non-zero differences can give." + e, ts, "post_hoc")
                add(f"{pre}.{met}.d_z", dz, "d_z", d_dz(dz),
                    f"Cohen's d_z of the per-story {met} differences (mean over sample standard deviation, zeros included)." + e, ts, "post_hoc")
                for nm, kk, txt in (("n_pos", "n_pos", "above"), ("n_zero", "n_zero", "equal to"), ("n_neg", "n_neg", "below")):
                    add(f"{pre}.{met}.{nm}", w[kk], "count", str(w[kk]),
                        f"Number of stories where the RAG {met} is {txt} the zero-shot {met}." + e, ts, "post_hoc")
            # check: raw-run story means vs report block, and exact vs report p
            try:
                rb = rep["per_run_per_story_f1"]
                bad = [i for i in ids
                       if abs(statistics.fmean(rb["baseline"][i]) - statistics.fmean(vals[i][("zs", "f1")])) > 1e-9
                       or abs(statistics.fmean(rb["rag"][i]) - statistics.fmean(vals[i][("rag", "f1")])) > 1e-9]
                res = "yes" if not bad else "no: " + ",".join(bad)
            except Exception as ex:  # record the fact, keep going
                res = f"not checked: {type(ex).__name__}"
            add(pre + ".check.per_story_matches_report", res, "text", res.split(":")[0],
                "Whether the per-story F1 means from the raw runs equal the per_run_per_story_f1 block of the report.", src, "fact")
            cell[(mkey, proj)] = dict(
                fail=bool(fail), res=cres,
                # lock 11.2a: the mean PER-STORY recall of each arm (not the run-level aggregate of the report)
                zs_recall=cres["story_mean"]["recall"][0],
                rag_recall=cres["story_mean"]["recall"][1])

    assert n_cells == 20, "the May matrix must have 20 cells"

    # ---- summary (lock 10.5 and 11.2) -------------------------------------
    ssrc = "all 20 cells of this module (see the may.<model>.<project>.* entries)"
    add("may.n_cells", n_cells, "count", str(n_cells), "Number of cells (model by project) in the May matrix.", ssrc, "fact")
    add("may.n_cells_as_registered", n_ok, "count", str(n_ok),
        "Number of cells with exactly 8 stories, 10 runs and no missing result.", ssrc, "fact")
    add("may.n_cells_retrieval_failure", n_fail, "count", str(n_fail),
        "Number of cells with one or more story-runs that have a 41-character retrieved context (lock 10.1).", ssrc, "fact")
    ok = [c for c in cell.values() if not c["fail"]]
    for met in ("f1", "recall", "precision"):
        pos = sum(1 for c in ok if c["res"][met][0] > ZERO_PP)
        neg = sum(1 for c in ok if c["res"][met][0] < -ZERO_PP)
        zer = len(ok) - pos - neg
        sig = sum(1 for c in ok if c["res"][met][1]["p"] < 0.05)
        sigpos = sum(1 for c in ok if c["res"][met][1]["p"] < 0.05 and c["res"][met][0] > ZERO_PP)
        for nm, v, t in (("n_cells_diff_positive", pos, "a mean difference above zero"),
                         ("n_cells_diff_zero", zer, "a mean difference of zero"),
                         ("n_cells_diff_negative", neg, "a mean difference below zero"),
                         ("n_cells_p_below_0_05", sig, "an exact p below 0.05"),
                         ("n_cells_p_below_0_05_and_positive", sigpos, "an exact p below 0.05 and a mean difference above zero")):
            add(f"may.summary.{met}.{nm}", v, "count", str(v),
                f"Number of cells (out of those that left no retrieval failure) with {t}, for the per-story {met} of RAG minus zero-shot. No Bonferroni level (lock 10.5)."
                + (GT if met == "f1" else ""), ssrc, "post_hoc")
    # EE1 (lock 11.2): failed cells count as not passing
    n_pass = sum(1 for c in cell.values() if (not c["fail"]) and c["res"]["recall"][0] > ZERO_PP and c["res"]["recall"][1]["p"] < 0.05)
    add("may.ee1.n_cells_pass", n_pass, "count", str(n_pass),
        "EE1 rule (lock 11.2b): number of cells where the mean per-story recall difference (RAG minus zero-shot) is above zero with p below 0.05. A cell with a retrieval failure counts as not passing.",
        ssrc, "post_hoc")
    verdict = "shown" if n_pass >= 11 else "not shown"
    add("may.ee1.verdict", verdict, "text", verdict,
        "EE1 claim 'RAG gives a higher recall than zero-shot': shown only if 11 or more of the 20 cells pass (lock 11.2b). The rule was set after the May values were read. The ground truth was written by AI. No measure checks coverage of OWASP ASVS.",
        ssrc, "post_hoc")
    for arm, key in (("zero_shot", "zs_recall"), ("rag", "rag_recall")):
        xs = [c[key] for c in cell.values()]
        add(f"may.ee1.{arm}.recall_min", min(xs), "fraction", d_rate(min(xs)),
            f"Lowest cell value, over the 20 cells, of the mean per-story recall of the {arm.replace('_', '-')} arm (lock 11.2a; key may.<model>.<project>.{arm}.recall_story_mean).", ssrc)
        add(f"may.ee1.{arm}.recall_max", max(xs), "fraction", d_rate(max(xs)),
            f"Highest cell value, over the 20 cells, of the mean per-story recall of the {arm.replace('_', '-')} arm (lock 11.2a; key may.<model>.<project>.{arm}.recall_story_mean).", ssrc)
    ds = [c["res"]["recall"][0] for c in cell.values()]
    add("may.ee1.diff.recall_min", min(ds), "percentage points", d_pp(min(ds)),
        "Lowest cell mean per-story recall difference (RAG minus zero-shot) over the 20 cells (lock 11.2a).", ssrc)
    add("may.ee1.diff.recall_max", max(ds), "percentage points", d_pp(max(ds)),
        "Highest cell mean per-story recall difference (RAG minus zero-shot) over the 20 cells (lock 11.2a).", ssrc)
    return out


if __name__ == "__main__":
    sys.stderr.write(f"{len(build())} entries\n")
