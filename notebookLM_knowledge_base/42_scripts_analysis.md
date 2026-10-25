# Scripts: Analysis and Synthesis

Cross-project synthesis, meta-analysis, and figure generation.

- `synthesize_pilot_v2.py` — reads all per-project `multi_run_report.json` files and produces the cross-project tables for v2 / v3.
- `meta_analysis.py` — pooled cross-project meta-analysis for the N=20 Path A data (n=79 stories).
- `generate_figures.py` — produces all 7 figures (`fig1–fig7`) in the docs/figures folder.
- `cross_model_comparison.py` — comparison analyser for the qwen3.6 sub-test.
- `threshold_analysis.py` — sensitivity analysis on the 0.85 similarity threshold.

---

## scripts/synthesize_pilot_v2.py

```python
"""Cross-project synthesis of pilot results.

Aggregates the multi_run_report.json from each project's
results dir and prints a single comparison table suitable for
the thesis.

Default looks in results_compare_runs_pilot_v3/ (the GitHub-bootstrap
pipeline). Pass --version v2 to look at the original 4-project pilot.

Run from the secreqgen project root:
    PYTHONPATH=src poetry run python scripts/synthesize_pilot_v2.py
    PYTHONPATH=src poetry run python scripts/synthesize_pilot_v2.py --version v2
"""
import argparse
import glob
import json
from pathlib import Path

TEST_CASES = Path("/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases")

VERSION_DIR = {
    "v2": "results_compare_runs_pilot_v2_kb_fixed",
    "v3": "results_compare_runs_pilot_v3",
}


def projects_with_reports(version_dir: str) -> list[str]:
    """All project subdirs of TEST_CASES that have a v2 or v3 report."""
    out: list[str] = []
    for d in sorted(TEST_CASES.iterdir()):
        if not d.is_dir():
            continue
        if d.name.endswith("-test-data") or d.name in {"extracted_docs", "extracted_docs_md", "repos"}:
            continue
        if list((d / version_dir).glob("run_comparison_*/multi_run_report.json")):
            out.append(d.name)
    return out


def latest_report(proj: str, version_dir: str) -> dict | None:
    pattern = str(TEST_CASES / proj / version_dir / "run_comparison_*" / "multi_run_report.json")
    hits = sorted(glob.glob(pattern))
    if not hits:
        return None
    with open(hits[-1]) as fh:
        return json.load(fh)


def num_chunks(proj: str) -> str:
    """Read the ingest count from the pilot output if available."""
    return {"bitwarden": "133", "keycloak": "548", "nextcloud": "9", "strapi": "?"}.get(proj, "?")


def get_kb_chunks(proj: str, version_dir: str) -> str:
    """Best-effort chunk count from the report's config.kb_chunks if present;
    else the hard-coded v2 lookup; else '?'."""
    d = latest_report(proj, version_dir)
    if d is not None:
        ck = d.get("config", {}).get("kb_chunks") or d.get("config", {}).get("vectorstore_chunks")
        if ck is not None:
            return str(ck)
    return num_chunks(proj)


def fmt(x: float, places: int = 3) -> str:
    return f"{x:.{places}f}"


def fmt_signed(x: float, places: int = 3) -> str:
    return f"{x:+.{places}f}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--version", choices=list(VERSION_DIR.keys()), default="v3",
                    help="which results dir to read (default: v3)")
    args = ap.parse_args()
    version_dir = VERSION_DIR[args.version]

    project_list = projects_with_reports(version_dir)
    if not project_list:
        print(f"no {args.version} reports found yet under {TEST_CASES}/*/{version_dir}")
        return

    rows = []
    for proj in project_list:
        d = latest_report(proj, version_dir)
        if d is None:
            rows.append({"project": proj, "status": "no report (pilot not finished)"})
            continue
        b = d["baseline_aggregate"]
        r = d["rag_aggregate"]
        ps = d["paired_test_per_story_f1"]
        pr = d["paired_test_per_run_f1"]
        rows.append({
            "project": proj,
            "n_runs": d["n_runs"],
            "n_stories": ps["n_pairs"],
            "kb_chunks": get_kb_chunks(proj, version_dir),
            "baseline_f1_mean": b["f1_score"]["mean"],
            "baseline_f1_std": b["f1_score"]["std"],
            "rag_f1_mean": r["f1_score"]["mean"],
            "rag_f1_std": r["f1_score"]["std"],
            "delta_f1": r["f1_score"]["mean"] - b["f1_score"]["mean"],
            "ps_p": ps["primary_p_value"],
            "ps_dz": ps["d_z"],
            "pr_p": pr["primary_p_value"],
            "pr_dz": pr["d_z"],
        })

    print(f"\n=== Cross-project synthesis (pilot {args.version}, qwen3-30b-a3b-instruct-2507-q4_K_M) ===\n")
    print(f"{'project':<12} {'KB':>5} {'N_st':>4} {'baseline F1':>17} {'RAG F1':>17} {'Δ F1':>8}  {'per-story':<22} {'per-run (sens)':<22}")
    print("-" * 120)
    for r in rows:
        if "status" in r:
            print(f"{r['project']:<12} {r['status']}")
            continue
        baseline = f"{fmt(r['baseline_f1_mean'])} ± {fmt(r['baseline_f1_std'])}"
        rag = f"{fmt(r['rag_f1_mean'])} ± {fmt(r['rag_f1_std'])}"
        per_story = f"p={fmt(r['ps_p'],4)} d_z={fmt(r['ps_dz'])}"
        per_run = f"p={fmt(r['pr_p'],4)} d_z={fmt(r['pr_dz'])}"
        print(f"{r['project']:<12} {r['kb_chunks']:>5} {r['n_stories']:>4} {baseline:>17} {rag:>17} {fmt_signed(r['delta_f1']):>8}  {per_story:<22} {per_run:<22}")

    print()
    print("Significance markers (per-story Wilcoxon, the PRIMARY test):")
    for r in rows:
        if "status" in r:
            continue
        sig_ps = "***" if r['ps_p'] < 0.001 else ("**" if r['ps_p'] < 0.01 else ("*" if r['ps_p'] < 0.05 else "ns"))
        sig_pr = "***" if r['pr_p'] < 0.001 else ("**" if r['pr_p'] < 0.01 else ("*" if r['pr_p'] < 0.05 else "ns"))
        print(f"  {r['project']:<12} per-story: {sig_ps:<3} (p={fmt(r['ps_p'],4)})   per-run: {sig_pr:<3} (p={fmt(r['pr_p'],4)})")


if __name__ == "__main__":
    main()

```

---

## scripts/meta_analysis.py

```python
"""Cross-project meta-analysis for the Path A thesis claim.

Pools per-story F1 differences (RAG − baseline) across all hand-
curated projects in the N=20 thesis-grade run, treating each project
as a stratum. Reports:

  1. The per-story paired test BY PROJECT (replicates what
     synthesize_pilot_v2.py shows, but at thesis-grade N).
  2. The POOLED per-story test: one Wilcoxon over all
     ~80 paired stories across all projects. This is the test
     that, if the per-project tests are individually
     underpowered, can still surface a real average effect.
  3. A simple random-effects-style aggregate of d_z values
     (DerSimonian-Laird-style without the full machinery): the
     project-weighted mean d_z and its standard error.
  4. Subgroup analysis: split by KB-richness tier
     (small / medium / large chunks) to test the
     "RAG benefit conditional on KB richness" hypothesis.

Usage:
  PYTHONPATH=src .venv/bin/python scripts/meta_analysis.py
  PYTHONPATH=src .venv/bin/python scripts/meta_analysis.py --version v2  # v2/v3/n20
  PYTHONPATH=src .venv/bin/python scripts/meta_analysis.py --output docs/meta_results.md
"""
from __future__ import annotations

import argparse
import glob
import json
import math
from dataclasses import dataclass
from pathlib import Path

from scipy import stats

REPO = Path("/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/secreqgen")
TEST_CASES = REPO.parent / "real_test_cases"

VERSION_DIR = {
    "v2":         "results_compare_runs_pilot_v2_kb_fixed",
    "v3":         "results_compare_runs_pilot_v3",
    "n20":        "results_compare_runs_thesis_n20",
    "n20-qwen36": "results_compare_runs_thesis_n20_qwen36",  # cross-model sub-test
}


@dataclass
class ProjectData:
    name: str
    n_runs: int
    baseline_per_story_means: list[float]   # one per story, mean F1 across N runs
    rag_per_story_means: list[float]
    paired_diffs: list[float]               # rag - baseline per story
    per_story_p: float
    per_story_dz: float
    kb_chunks: int | None


def latest_report(proj: str, version_dir: str) -> dict | None:
    pattern = str(TEST_CASES / proj / version_dir / "run_comparison_*" / "multi_run_report.json")
    hits = sorted(glob.glob(pattern))
    if not hits:
        return None
    with open(hits[-1]) as fh:
        return json.load(fh)


def load_project(proj: str, version_dir: str) -> ProjectData | None:
    rpt = latest_report(proj, version_dir)
    if rpt is None:
        return None

    # The schema stores a per-run × per-story F1 matrix directly under
    # `per_run_per_story_f1`, with sub-keys `baseline` and `rag`.
    # Each sub-key is {story_id: [f1_run_1, f1_run_2, ..., f1_run_N]}.
    matrix = rpt.get("per_run_per_story_f1") or {}
    baseline_by_story = matrix.get("baseline", {})
    rag_by_story = matrix.get("rag", {})

    if not baseline_by_story:
        # No per-story matrix preserved; fall back to summary stats only.
        ps = rpt.get("paired_test_per_story_f1", {})
        return ProjectData(
            name=proj, n_runs=rpt.get("n_runs", 0),
            baseline_per_story_means=[], rag_per_story_means=[],
            paired_diffs=[], per_story_p=ps.get("primary_p_value", 1.0),
            per_story_dz=ps.get("d_z", 0.0), kb_chunks=None,
        )

    story_ids = sorted(baseline_by_story.keys())
    b_means = [sum(baseline_by_story[s]) / max(len(baseline_by_story[s]), 1) for s in story_ids]
    r_means = [sum(rag_by_story[s])      / max(len(rag_by_story[s]),      1) for s in story_ids]
    diffs   = [r - b for r, b in zip(r_means, b_means)]

    ps = rpt.get("paired_test_per_story_f1", {})
    return ProjectData(
        name=proj, n_runs=rpt.get("n_runs", 0),
        baseline_per_story_means=b_means,
        rag_per_story_means=r_means,
        paired_diffs=diffs,
        per_story_p=ps.get("primary_p_value", 1.0),
        per_story_dz=ps.get("d_z", 0.0),
        kb_chunks=None,
    )


def load_all(version_dir: str) -> list[ProjectData]:
    out: list[ProjectData] = []
    for d in sorted(TEST_CASES.iterdir()):
        if not d.is_dir() or d.name.endswith("-test-data") or d.name in {"extracted_docs", "extracted_docs_md", "repos"}:
            continue
        pd = load_project(d.name, version_dir)
        if pd is not None:
            out.append(pd)
    return out


def cohens_d_z(diffs: list[float]) -> float:
    if not diffs:
        return 0.0
    mean = sum(diffs) / len(diffs)
    if len(diffs) < 2:
        return 0.0
    var = sum((d - mean) ** 2 for d in diffs) / (len(diffs) - 1)
    sd = math.sqrt(var)
    if sd == 0.0:
        return 0.0  # degenerate
    return mean / sd


def fisher_z(p: float) -> float:
    """For combining p-values via Fisher's method."""
    if p <= 0:
        return 1e6
    return -2 * math.log(p)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--version", choices=list(VERSION_DIR.keys()), default="n20",
                    help="results-dir version (default: n20 = thesis-grade)")
    ap.add_argument("--output", help="Write a Markdown report to this file (in addition to stdout)")
    args = ap.parse_args()

    projects = load_all(VERSION_DIR[args.version])
    if not projects:
        print(f"No reports under {VERSION_DIR[args.version]}/")
        return

    lines: list[str] = []
    lines.append(f"# Cross-project meta-analysis — {args.version}\n")
    lines.append(f"Pulled from `{VERSION_DIR[args.version]}/run_comparison_*/multi_run_report.json`")
    lines.append("")

    # ─── Per-project table ───────────────────────────────
    lines.append("## Per-project per-story paired test")
    lines.append("")
    lines.append("| project | N runs | N stories | mean(rag-baseline) | per-story Wilcoxon p | per-story d_z |")
    lines.append("|---|---|---|---|---|---|")
    all_diffs: list[float] = []
    project_dzs: list[tuple[str, float, int]] = []  # (name, dz, n_stories)
    project_meta: list[ProjectData] = []
    for p in projects:
        n_st = len(p.paired_diffs)
        mean_d = sum(p.paired_diffs) / n_st if n_st else 0.0
        lines.append(f"| {p.name} | {p.n_runs} | {n_st} | {mean_d:+.4f} | {p.per_story_p:.4f} | {p.per_story_dz:+.3f} |")
        all_diffs.extend(p.paired_diffs)
        if n_st >= 2:
            project_dzs.append((p.name, cohens_d_z(p.paired_diffs), n_st))
        project_meta.append(p)
    lines.append("")

    # ─── Pooled test ─────────────────────────────────────
    lines.append("## Pooled per-story test (across all projects)")
    lines.append("")
    if len(all_diffs) >= 6:
        # Wilcoxon on the full pool of paired story differences
        try:
            stat, pv = stats.wilcoxon(all_diffs, alternative="two-sided")
            lines.append(f"- **N paired stories pooled:** {len(all_diffs)}")
            lines.append(f"- **Wilcoxon signed-rank statistic:** {stat:.3f}")
            lines.append(f"- **p-value (two-sided):** {pv:.5f}")
            lines.append(f"- **Mean diff (rag - baseline):** {sum(all_diffs)/len(all_diffs):+.4f}")
            lines.append(f"- **Pooled d_z:** {cohens_d_z(all_diffs):+.3f}")
        except Exception as e:
            lines.append(f"- *Wilcoxon failed:* {e}")
        # Paired t-test as sensitivity
        try:
            t, pt = stats.ttest_rel(
                [d for d in all_diffs],  # use the differences directly
                [0.0] * len(all_diffs),
            )
            lines.append(f"- *Paired t-test (sensitivity):* t={t:.3f}, p={pt:.5f}")
        except Exception:
            pass
    else:
        lines.append(f"- *Pool too small ({len(all_diffs)} stories) — need at least 6.*")
    lines.append("")

    # ─── Combined p (Fisher's method) ─────────────────────
    if project_dzs:
        chi2 = sum(fisher_z(p.per_story_p) for p in projects if p.per_story_p > 0)
        df = 2 * sum(1 for p in projects if p.per_story_p > 0)
        if df > 0:
            from scipy.stats import chi2 as chi2_dist
            combined_p = 1 - chi2_dist.cdf(chi2, df)
            lines.append("## Combined p-value (Fisher's method)")
            lines.append("")
            lines.append(f"- **chi-squared:** {chi2:.3f} on {df} df")
            lines.append(f"- **combined p:** {combined_p:.5f}")
            lines.append("")
            lines.append("Fisher's method combines independent per-project p-values into")
            lines.append("a single test of *whether at least one of them is non-null*.")
            lines.append("It does not estimate effect size, only significance.")
            lines.append("")

    # ─── Project-weighted d_z aggregate ───────────────────
    if project_dzs:
        # Weight each project by its story count
        total_w = sum(n for _, _, n in project_dzs)
        weighted_dz = sum(dz * n for _, dz, n in project_dzs) / total_w
        unweighted_dz = sum(dz for _, dz, _ in project_dzs) / len(project_dzs)
        lines.append("## Project-weighted average d_z")
        lines.append("")
        lines.append(f"- **N projects:** {len(project_dzs)}")
        lines.append(f"- **Weighted by stories:** {weighted_dz:+.3f}")
        lines.append(f"- **Unweighted mean across projects:** {unweighted_dz:+.3f}")
        lines.append("")
        lines.append("(A full random-effects model would weight by inverse-variance;")
        lines.append("for the current N this is a reasonable approximation.)")
        lines.append("")

    # ─── Subgroup by KB richness ─────────────────────────
    # Hard-coded chunk counts from the v2 + n20 ingestion logs.
    KB_CHUNKS = {
        "bitwarden": 133, "keycloak": 548, "nextcloud": 9, "strapi": 23,
        "discourse": None, "gitlab": None, "joomla": None,
        "grafana": None, "mastodon": None, "mattermost": None,
    }
    rich = [p for p in projects if KB_CHUNKS.get(p.name, 0) and KB_CHUNKS[p.name] >= 200]
    poor = [p for p in projects if KB_CHUNKS.get(p.name, 0) and KB_CHUNKS[p.name] < 100]
    if rich and poor:
        lines.append("## Subgroup by KB richness")
        lines.append("")
        rich_diffs = [d for p in rich for d in p.paired_diffs]
        poor_diffs = [d for p in poor for d in p.paired_diffs]
        if rich_diffs and poor_diffs:
            lines.append(f"- **Rich KB (≥200 chunks):** {len(rich_diffs)} stories pooled, "
                         f"mean diff {sum(rich_diffs)/len(rich_diffs):+.4f}, "
                         f"d_z {cohens_d_z(rich_diffs):+.3f}")
            try:
                w_r, p_r = stats.wilcoxon(rich_diffs, alternative="two-sided")
                lines.append(f"  Wilcoxon p = {p_r:.5f}")
            except Exception:
                pass
            lines.append(f"- **Poor KB (<100 chunks):** {len(poor_diffs)} stories pooled, "
                         f"mean diff {sum(poor_diffs)/len(poor_diffs):+.4f}, "
                         f"d_z {cohens_d_z(poor_diffs):+.3f}")
            try:
                w_p, p_p = stats.wilcoxon(poor_diffs, alternative="two-sided")
                lines.append(f"  Wilcoxon p = {p_p:.5f}")
            except Exception:
                pass
        lines.append("")

    out = "\n".join(lines)
    print(out)
    if args.output:
        Path(args.output).write_text(out)
        print(f"\n# Wrote report to {args.output}", flush=True)


if __name__ == "__main__":
    main()

```

---

## scripts/generate_figures.py

```python
"""Generate PNG figures from pilot v2/v3 results.

Outputs to docs/figures/. Run from secreqgen/:
    .venv/bin/python scripts/generate_figures.py
"""
import glob
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

REPO = Path("/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/secreqgen")
TEST_CASES = REPO.parent / "real_test_cases"
FIG_DIR = REPO / "docs" / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)


def latest_report(proj: str, version_dir: str) -> dict | None:
    pattern = str(TEST_CASES / proj / version_dir / "run_comparison_*" / "multi_run_report.json")
    hits = sorted(glob.glob(pattern))
    if not hits:
        return None
    with open(hits[-1]) as fh:
        return json.load(fh)


def load_all(version_dir: str) -> list[dict]:
    out = []
    for d in sorted(TEST_CASES.iterdir()):
        if not d.is_dir() or d.name.endswith("-test-data") or d.name in {"extracted_docs", "extracted_docs_md", "repos"}:
            continue
        rpt = latest_report(d.name, version_dir)
        if rpt is None:
            continue
        b = rpt["baseline_aggregate"]["f1_score"]
        r = rpt["rag_aggregate"]["f1_score"]
        ps = rpt["paired_test_per_story_f1"]
        pr = rpt["paired_test_per_run_f1"]
        out.append({
            "project": d.name,
            "baseline_mean": b["mean"], "baseline_std": b["std"], "baseline_values": b["values"],
            "rag_mean": r["mean"], "rag_std": r["std"], "rag_values": r["values"],
            "delta": r["mean"] - b["mean"],
            "ps_p": ps["primary_p_value"], "ps_dz": ps["d_z"],
            "pr_p": pr["primary_p_value"], "pr_dz": pr["d_z"],
        })
    return out


def fig1_v2_baseline_vs_rag():
    """Figure 1: hand-curated v2 results — F1 baseline vs RAG with error bars."""
    rows = load_all("results_compare_runs_pilot_v2_kb_fixed")
    rows.sort(key=lambda r: r["project"])
    if not rows:
        return
    projects = [r["project"] for r in rows]
    b_means = [r["baseline_mean"] for r in rows]
    b_stds = [r["baseline_std"] for r in rows]
    r_means = [r["rag_mean"] for r in rows]
    r_stds = [r["rag_std"] for r in rows]

    x = np.arange(len(projects))
    width = 0.38
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.bar(x - width/2, b_means, width, yerr=b_stds, capsize=4, label="baseline (zero-shot)", color="#888")
    ax.bar(x + width/2, r_means, width, yerr=r_stds, capsize=4, label="RAG", color="#1f77b4")
    ax.set_xticks(x)
    ax.set_xticklabels(projects, fontsize=11)
    ax.set_ylabel("F1 score (mean ± std across 10 runs)")
    ax.set_title("Pilot v2 — hand-curated 4 projects, qwen3-30b-instruct-2507-q4_K_M")
    ax.legend(loc="upper left")
    # Annotate significant per-run results
    for i, r in enumerate(rows):
        if r["pr_p"] < 0.05:
            ax.annotate(
                f"per-run\np={r['pr_p']:.3f}\nd_z={r['pr_dz']:+.2f}",
                xy=(i + width/2, r_means[i] + r_stds[i]),
                xytext=(i + width/2, max(r_means[i] + r_stds[i] + 0.04, 0.16)),
                ha="center", fontsize=8,
                arrowprops=dict(arrowstyle="->", color="#1f77b4", lw=0.8),
            )
    ax.grid(axis="y", linestyle=":", alpha=0.5)
    plt.tight_layout()
    plt.savefig(FIG_DIR / "fig1_v2_baseline_vs_rag.png", dpi=150)
    plt.close()
    print(f"  wrote fig1_v2_baseline_vs_rag.png — {len(rows)} projects")


def fig2_v3_dz_distribution():
    """Figure 2: per-run d_z across all v3 projects, sorted."""
    rows = load_all("results_compare_runs_pilot_v3")
    if not rows:
        return
    # Clamp the absurd-magnitude artifacts so the chart is readable; mark them
    dz_clamped = []
    notes = []
    for r in rows:
        dz = r["pr_dz"]
        if abs(dz) > 5:
            dz_clamped.append(np.sign(dz) * 5)
            notes.append(f"|d_z|={abs(dz):.1f}")
        else:
            dz_clamped.append(dz)
            notes.append("")
    rows_sorted = sorted(zip(rows, dz_clamped, notes), key=lambda t: t[1])
    projects = [r["project"] for r, _, _ in rows_sorted]
    dz_vals = [d for _, d, _ in rows_sorted]
    notes2 = [n for _, _, n in rows_sorted]
    colors = ["#d62728" if d < 0 else ("#2ca02c" if d > 0 else "#888") for d in dz_vals]

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.barh(np.arange(len(projects)), dz_vals, color=colors)
    ax.set_yticks(np.arange(len(projects)))
    ax.set_yticklabels(projects, fontsize=10)
    ax.axvline(0, color="black", lw=0.5)
    ax.axvline(0.5, color="gray", linestyle=":", alpha=0.5)
    ax.axvline(-0.5, color="gray", linestyle=":", alpha=0.5)
    ax.set_xlabel("Cohen's d_z (per-run paired) — clamped to ±5 for readability")
    ax.set_title("Pilot v3 — per-run effect size by project (12 of 36 done before pause)")
    for i, (n, d) in enumerate(zip(notes2, dz_vals)):
        if n:
            ax.annotate(n, xy=(d, i), xytext=(d + np.sign(d)*0.2, i),
                        fontsize=8, va="center",
                        ha="left" if d > 0 else "right", color="gray")
    ax.grid(axis="x", linestyle=":", alpha=0.5)
    plt.tight_layout()
    plt.savefig(FIG_DIR / "fig2_v3_dz_distribution.png", dpi=150)
    plt.close()
    print(f"  wrote fig2_v3_dz_distribution.png — {len(rows)} projects")


def fig3_kb_size_vs_effect():
    """Figure 3: KB chunk count vs F1 delta, hand-curated v2 only (where chunks are known)."""
    # Hand-coded chunk counts from the v2 pilot runs (printed at ingest time)
    kb_chunks = {"bitwarden": 133, "keycloak": 548, "nextcloud": 9, "strapi": 23}
    rows = load_all("results_compare_runs_pilot_v2_kb_fixed")
    rows = [r for r in rows if r["project"] in kb_chunks]
    if not rows:
        return
    xs = [kb_chunks[r["project"]] for r in rows]
    ys = [r["delta"] for r in rows]
    labels = [r["project"] for r in rows]
    sigs = [r["pr_p"] < 0.05 for r in rows]

    fig, ax = plt.subplots(figsize=(7, 4.5))
    for x, y, lab, sig in zip(xs, ys, labels, sigs):
        ax.scatter(x, y, s=120, color="#1f77b4" if sig else "#888",
                   edgecolor="black", lw=0.6, zorder=3)
        ax.annotate(lab, xy=(x, y), xytext=(8, 6), textcoords="offset points",
                    fontsize=10, fontweight="bold" if sig else "normal")
    ax.axhline(0, color="black", lw=0.5)
    ax.set_xscale("log")
    ax.set_xlabel("KB chunks ingested (log scale)")
    ax.set_ylabel("Δ F1  (RAG mean − baseline mean)")
    ax.set_title("KB richness vs RAG benefit — hand-curated v2 (significant projects bold)")
    ax.grid(linestyle=":", alpha=0.5)
    plt.tight_layout()
    plt.savefig(FIG_DIR / "fig3_kb_size_vs_effect.png", dpi=150)
    plt.close()
    print(f"  wrote fig3_kb_size_vs_effect.png — {len(rows)} projects")


def fig4_keycloak_per_run_trajectories():
    """Figure 4: keycloak v2 per-run F1 trajectories (showing 10/10 RAG > baseline)."""
    r = latest_report("keycloak", "results_compare_runs_pilot_v2_kb_fixed")
    if r is None:
        return
    b = r["baseline_aggregate"]["f1_score"]["values"]
    g = r["rag_aggregate"]["f1_score"]["values"]
    runs = np.arange(1, len(b) + 1)

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(runs, b, "o-", color="#888", label="baseline", markersize=8)
    ax.plot(runs, g, "s-", color="#1f77b4", label="RAG", markersize=8)
    for i, (bv, gv) in enumerate(zip(b, g), 1):
        ax.plot([i, i], [bv, gv], color="#d62728" if gv < bv else "#2ca02c", lw=1, alpha=0.5)
    ax.set_xlabel("run index (paired)")
    ax.set_ylabel("aggregate F1 score (across 8 stories)")
    ax.set_title(f"Keycloak v2 — RAG > baseline in 10/10 paired runs  (Wilcoxon p=0.002, d_z=+1.95)")
    ax.legend(loc="lower right")
    ax.grid(linestyle=":", alpha=0.5)
    ax.set_xticks(runs)
    plt.tight_layout()
    plt.savefig(FIG_DIR / "fig4_keycloak_trajectories.png", dpi=150)
    plt.close()
    print(f"  wrote fig4_keycloak_trajectories.png")


def fig5_journey_timeline():
    """Figure 5: timeline of phases in this work."""
    fig, ax = plt.subplots(figsize=(11, 3.5))
    phases = [
        ("Build agent-council\n(PR1–PR9.6)", 0, 14, "#888"),
        ("Autopilot v1 →\nVETO (SPEC_MISMATCH)", 14, 1, "#d62728"),
        ("Methodology pivot:\n3 proposals", 15, 1, "#ffbb33"),
        ("Validation council:\n2 of 3 council sessions", 16, 0.5, "#ffbb33"),
        ("Autopilot v2 →\nNO veto", 16.5, 0.5, "#2ca02c"),
        ("Pilot v1 (broken KB)", 17, 0.3, "#d62728"),
        ("Pilot v2\n(per-project KB,\n4 projects)", 17.3, 0.5, "#2ca02c"),
        ("Pilot v3\n(36 auto-bootstrap,\n12 done, paused)", 17.8, 0.7, "#ffbb33"),
        ("Reflection\n(now)", 18.5, 0.3, "#1f77b4"),
    ]
    for label, start, dur, color in phases:
        ax.barh(0, dur, left=start, height=0.5, color=color, edgecolor="black", lw=0.5)
        ax.text(start + dur/2, 0, label, ha="center", va="center", fontsize=9, color="white" if color != "#ffbb33" else "black")
    ax.set_xlim(-0.3, 19.5)
    ax.set_ylim(-0.5, 0.5)
    ax.set_yticks([])
    ax.set_xlabel("Days (approximate)")
    ax.set_title("Journey from agent-council to thesis pilots")
    for spine in ["top", "right", "left"]:
        ax.spines[spine].set_visible(False)
    plt.tight_layout()
    plt.savefig(FIG_DIR / "fig5_journey_timeline.png", dpi=150)
    plt.close()
    print(f"  wrote fig5_journey_timeline.png")


def fig6_n20_per_run_dz():
    """Figure 6: per-run d_z across all 10 N=20 projects, sorted, with
    significance markers. The thesis-grade headline figure."""
    rows = load_all("results_compare_runs_thesis_n20")
    if not rows:
        return
    rows_sorted = sorted(rows, key=lambda r: r["pr_dz"])
    projects = [r["project"] for r in rows_sorted]
    dz_vals = [r["pr_dz"] for r in rows_sorted]
    p_vals = [r["pr_p"] for r in rows_sorted]
    # color: significant positive=green, significant negative=red, ns=grey
    colors = []
    sig_marks = []
    for d, p in zip(dz_vals, p_vals):
        if p < 0.05 and d > 0:
            colors.append("#2ca02c"); sig_marks.append("*" if p >= 0.01 else ("**" if p >= 0.001 else "***"))
        elif p < 0.05 and d < 0:
            colors.append("#d62728"); sig_marks.append("*" if p >= 0.01 else ("**" if p >= 0.001 else "***"))
        else:
            colors.append("#888"); sig_marks.append("")
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.barh(np.arange(len(projects)), dz_vals, color=colors)
    ax.set_yticks(np.arange(len(projects)))
    ax.set_yticklabels(projects, fontsize=10)
    ax.axvline(0, color="black", lw=0.5)
    for tx in (-0.5, 0.5, -0.8, 0.8):
        ax.axvline(tx, color="gray", linestyle=":", alpha=0.4)
    ax.set_xlabel("Cohen's d_z (per-run paired test)")
    ax.set_title("Pilot N=20 — per-run effect size by project (final, all 10 hand-curated)")
    for i, (d, mark, p) in enumerate(zip(dz_vals, sig_marks, p_vals)):
        if mark:
            ax.annotate(f"{mark} (p={p:.4f})", xy=(d, i), xytext=(d + np.sign(d)*0.05, i),
                        fontsize=9, va="center", ha="left" if d > 0 else "right")
        else:
            ax.annotate(f"p={p:.3f}", xy=(d, i), xytext=(d + np.sign(d)*0.05 if d != 0 else 0.05, i),
                        fontsize=8, va="center", ha="left" if d >= 0 else "right", color="gray")
    ax.grid(axis="x", linestyle=":", alpha=0.3)
    plt.tight_layout()
    plt.savefig(FIG_DIR / "fig6_n20_per_run_dz.png", dpi=150)
    plt.close()
    print(f"  wrote fig6_n20_per_run_dz.png — {len(rows)} projects")


def fig7_n20_per_story_paired_diffs():
    """Figure 7: stripchart of per-story (rag-baseline) means across
    all stories, all projects. Visualises the heterogeneity that the
    pooled per-story test (p=0.528) is averaging over."""
    rows = load_all("results_compare_runs_thesis_n20")
    if not rows:
        return
    fig, ax = plt.subplots(figsize=(8, 5))
    yticks = []
    yticklabels = []
    for i, r in enumerate(sorted(rows, key=lambda r: r["pr_dz"])):
        # We need per-story diffs; load directly
        import glob
        rpath = sorted(glob.glob(str(TEST_CASES / r["project"] / "results_compare_runs_thesis_n20" / "run_comparison_*" / "multi_run_report.json")))[-1]
        rpt = json.load(open(rpath))
        matrix = rpt.get("per_run_per_story_f1") or {}
        b = matrix.get("baseline", {}); g = matrix.get("rag", {})
        story_ids = sorted(b.keys())
        diffs = [
            (sum(g[s])/len(g[s])) - (sum(b[s])/len(b[s]))
            for s in story_ids
        ]
        # jitter the y position
        ys = np.full(len(diffs), i) + np.random.uniform(-0.15, 0.15, len(diffs))
        col = ("#2ca02c" if r["pr_dz"] > 0 and r["pr_p"] < 0.05
               else "#d62728" if r["pr_dz"] < 0 and r["pr_p"] < 0.05
               else "#888")
        ax.scatter(diffs, ys, s=36, color=col, alpha=0.7, edgecolor="black", lw=0.4, zorder=3)
        yticks.append(i)
        yticklabels.append(r["project"])
    ax.axvline(0, color="black", lw=0.5)
    ax.set_yticks(yticks)
    ax.set_yticklabels(yticklabels, fontsize=10)
    ax.set_xlabel("per-story F1 difference (RAG mean − baseline mean)")
    ax.set_title("Per-story F1 differences (8 stories per project, N=20 paired runs)")
    ax.grid(axis="x", linestyle=":", alpha=0.3)
    plt.tight_layout()
    plt.savefig(FIG_DIR / "fig7_n20_per_story_diffs.png", dpi=150)
    plt.close()
    print(f"  wrote fig7_n20_per_story_diffs.png")


if __name__ == "__main__":
    print(f"Generating figures into {FIG_DIR}/")
    fig1_v2_baseline_vs_rag()
    fig2_v3_dz_distribution()
    fig3_kb_size_vs_effect()
    fig4_keycloak_per_run_trajectories()
    fig5_journey_timeline()
    fig6_n20_per_run_dz()
    fig7_n20_per_story_paired_diffs()
    print("Done.")

```

---

## scripts/cross_model_comparison.py

```python
"""Cross-model comparison (qwen3 vs qwen3.6) — thesis sub-test.

For each project in the qwen3.6 sub-test subset, compare:
  (A) baseline F1 under qwen3 vs baseline F1 under qwen3.6
        — does the stronger base model produce stronger zero-shot output?
  (B) RAG F1 under qwen3 vs RAG F1 under qwen3.6
        — does RAG benefit transfer or compress under the stronger model?
  (C) RAG-vs-baseline d_z under each model
        — does the per-project helps/hurts pattern survive the model swap?

This is the analysis that lets the thesis answer:
  "Does the multi-run methodology's per-project verdict generalise
   across base-model variants?"

Run from secreqgen/:
    PYTHONPATH=src .venv/bin/python scripts/cross_model_comparison.py
    PYTHONPATH=src .venv/bin/python scripts/cross_model_comparison.py --output docs/sub_test_qwen36_results.md
"""
from __future__ import annotations

import argparse
import glob
import json
from pathlib import Path

REPO = Path("/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/secreqgen")
TEST_CASES = REPO.parent / "real_test_cases"

BASELINE_VERSION = "results_compare_runs_thesis_n20"           # qwen3:30b-a3b-instruct-2507-q4_K_M (N=20)
SUBTEST_VERSION  = "results_compare_runs_qwen36_latest_n10"    # qwen3.6:latest (N=10, think:false)

# Subset projects (must match run_thesis_n20_qwen36.sh)
SUBSET = ["mastodon", "mattermost", "bitwarden", "keycloak"]


def latest_report(proj: str, version_dir: str) -> dict | None:
    pattern = str(TEST_CASES / proj / version_dir / "run_comparison_*" / "multi_run_report.json")
    hits = sorted(glob.glob(pattern))
    if not hits:
        return None
    with open(hits[-1]) as fh:
        return json.load(fh)


def fmt(x: float, places: int = 3) -> str:
    return f"{x:.{places}f}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", help="Write Markdown report to this file")
    args = ap.parse_args()

    lines: list[str] = []
    lines.append("# Cross-model comparison — qwen3.6 sub-test\n")
    lines.append("**Question:** does the per-project RAG-helps-vs-hurts pattern observed under `qwen3:30b-a3b-instruct-2507-q4_K_M` (the baseline thesis model, N=20) generalise to a different base model — `qwen3.6:latest` (newer generation, A3B MoE, 24GB, think:false, N=10)?")
    lines.append("")

    # Per-project comparison table
    lines.append("## Per-project: same-condition F1 across models")
    lines.append("")
    lines.append("| project | model | baseline F1 | RAG F1 | Δ F1 (RAG-baseline) | per-run d_z | per-run p |")
    lines.append("|---|---|---|---|---|---|---|")
    rows_for_summary = []
    for proj in SUBSET:
        for version_dir, model_label in [
            (BASELINE_VERSION, "qwen3"),
            (SUBTEST_VERSION,  "qwen3.6"),
        ]:
            d = latest_report(proj, version_dir)
            if d is None:
                lines.append(f"| {proj} | {model_label} | — | — | — | — | (no report) |")
                continue
            b = d["baseline_aggregate"]["f1_score"]
            r = d["rag_aggregate"]["f1_score"]
            pr = d["paired_test_per_run_f1"]
            delta = r["mean"] - b["mean"]
            lines.append(
                f"| {proj} | **{model_label}** | "
                f"{fmt(b['mean'])} ± {fmt(b['std'])} | "
                f"{fmt(r['mean'])} ± {fmt(r['std'])} | "
                f"{delta:+.4f} | "
                f"{pr['d_z']:+.3f} | "
                f"{pr['primary_p_value']:.4f} |"
            )
            rows_for_summary.append({
                "project": proj, "model": model_label,
                "baseline_mean": b["mean"], "rag_mean": r["mean"],
                "delta": delta, "dz": pr["d_z"], "p": pr["primary_p_value"],
            })
    lines.append("")

    # Direction-of-effect comparison
    lines.append("## Direction-of-effect comparison")
    lines.append("")
    lines.append("Did the qwen3.6 sub-test reach the **same per-project verdict** as the qwen3 baseline?")
    lines.append("")
    lines.append("| project | qwen3 verdict | qwen3.6 verdict | agree? |")
    lines.append("|---|---|---|---|")

    def verdict(dz: float, p: float) -> str:
        if p < 0.05 and dz > 0.5:
            return "STRONG +"
        if p < 0.05 and dz > 0.2:
            return "moderate +"
        if p < 0.05 and dz < -0.5:
            return "STRONG −"
        if p < 0.05 and dz < -0.2:
            return "moderate −"
        return "null"

    for proj in SUBSET:
        d_q3 = latest_report(proj, BASELINE_VERSION)
        d_q36 = latest_report(proj, SUBTEST_VERSION)
        v3_str = "—"
        v36_str = "—"
        if d_q3 is not None:
            v3_str = verdict(d_q3["paired_test_per_run_f1"]["d_z"],
                              d_q3["paired_test_per_run_f1"]["primary_p_value"])
        if d_q36 is not None:
            v36_str = verdict(d_q36["paired_test_per_run_f1"]["d_z"],
                               d_q36["paired_test_per_run_f1"]["primary_p_value"])
        if d_q3 is None or d_q36 is None:
            agree = "(sub-test pending)" if d_q36 is None else "(baseline missing)"
        else:
            agree = ("✓" if v3_str.split()[0] == v36_str.split()[0]
                     else ("partial" if v3_str.split()[-1] == v36_str.split()[-1] else "✗"))
        lines.append(f"| {proj} | {v3_str} | {v36_str} | **{agree}** |")
    lines.append("")

    # Baseline-only comparison (does the stronger model raise the floor?)
    lines.append("## Baseline-only F1 across models")
    lines.append("")
    lines.append("Tests the hypothesis that a stronger base model produces stronger zero-shot output, leaving less RAG headroom.")
    lines.append("")
    lines.append("| project | baseline F1 (qwen3) | baseline F1 (qwen3.6) | Δ baseline (q3.6 - q3) |")
    lines.append("|---|---|---|---|")
    for proj in SUBSET:
        d_q3 = latest_report(proj, BASELINE_VERSION)
        d_q36 = latest_report(proj, SUBTEST_VERSION)
        if d_q3 is None or d_q36 is None:
            lines.append(f"| {proj} | — | — | — |")
            continue
        b3 = d_q3["baseline_aggregate"]["f1_score"]["mean"]
        b36 = d_q36["baseline_aggregate"]["f1_score"]["mean"]
        lines.append(f"| {proj} | {fmt(b3)} | {fmt(b36)} | {b36 - b3:+.4f} |")
    lines.append("")

    out = "\n".join(lines)
    print(out)
    if args.output:
        Path(args.output).write_text(out)
        print(f"\n# Wrote report to {args.output}", flush=True)


if __name__ == "__main__":
    main()

```

---

## scripts/threshold_analysis.py

```python
#!/usr/bin/env python3
"""Threshold sensitivity analysis for SecReqGen evaluations.

This script recalculates metrics at different similarity thresholds
using existing evaluation JSON files to find the optimal cutoff.

Usage:
    python scripts/threshold_analysis.py --results-dir /path/to/real_test_cases
"""

import json
import sys
from pathlib import Path
from dataclasses import dataclass
from typing import Optional

# Thresholds to test
THRESHOLDS = [0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85]


@dataclass
class ThresholdMetrics:
    """Metrics at a specific threshold."""
    threshold: float
    true_positives: int
    false_positives: int
    false_negatives: int
    partial_matches: int
    precision: float
    recall: float
    f1_score: float
    hallucination_rate: float


def recalculate_at_threshold(
    matches: list[dict],
    total_ground_truth: int,
    match_threshold: float,
    partial_threshold: float = 0.50,  # Lower bound for partial
) -> ThresholdMetrics:
    """Recalculate metrics from raw match data at a given threshold."""
    true_positives = 0
    false_positives = 0
    partial_matches = 0
    matched_gt_ids = set()

    for match in matches:
        sim = match.get("similarity_score", 0)
        gt_id = match.get("ground_truth_id")

        if sim >= match_threshold:
            true_positives += 1
            if gt_id:
                matched_gt_ids.add(gt_id)
        elif sim >= partial_threshold:
            partial_matches += 1
            if gt_id:
                matched_gt_ids.add(gt_id)
        else:
            false_positives += 1

    false_negatives = total_ground_truth - len(matched_gt_ids)
    total_generated = len(matches)

    # Calculate metrics
    precision = true_positives / (true_positives + false_positives) if (true_positives + false_positives) > 0 else 0.0
    recall = true_positives / (true_positives + false_negatives) if (true_positives + false_negatives) > 0 else 0.0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0.0
    hallucination = false_positives / total_generated if total_generated > 0 else 0.0

    return ThresholdMetrics(
        threshold=match_threshold,
        true_positives=true_positives,
        false_positives=false_positives,
        false_negatives=false_negatives,
        partial_matches=partial_matches,
        precision=precision,
        recall=recall,
        f1_score=f1,
        hallucination_rate=hallucination,
    )


def analyze_evaluation_file(filepath: Path) -> dict:
    """Analyze a single evaluation JSON file at all thresholds."""
    with open(filepath) as f:
        data = json.load(f)

    results = {
        "file": filepath.name,
        "project": filepath.parent.parent.name,
        "baseline": {},
        "rag": {},
    }

    # Collect all matches from per-story results
    baseline_matches = []
    rag_matches = []
    total_gt = 0

    for story in data.get("per_story_results", []):
        total_gt += story.get("ground_truth_count", 0)
        baseline_matches.extend(story.get("baseline_matches", []))
        rag_matches.extend(story.get("rag_matches", []))

    # Calculate metrics at each threshold
    for threshold in THRESHOLDS:
        baseline_metrics = recalculate_at_threshold(baseline_matches, total_gt, threshold)
        rag_metrics = recalculate_at_threshold(rag_matches, total_gt, threshold)

        results["baseline"][threshold] = {
            "precision": baseline_metrics.precision,
            "recall": baseline_metrics.recall,
            "f1": baseline_metrics.f1_score,
            "hallucination": baseline_metrics.hallucination_rate,
            "tp": baseline_metrics.true_positives,
            "fp": baseline_metrics.false_positives,
            "fn": baseline_metrics.false_negatives,
        }
        results["rag"][threshold] = {
            "precision": rag_metrics.precision,
            "recall": rag_metrics.recall,
            "f1": rag_metrics.f1_score,
            "hallucination": rag_metrics.hallucination_rate,
            "tp": rag_metrics.true_positives,
            "fp": rag_metrics.false_positives,
            "fn": rag_metrics.false_negatives,
        }

    return results


def find_evaluation_files(results_dir: Path) -> list[Path]:
    """Find all evaluation JSON files in the results directory."""
    files = []
    for project_dir in results_dir.iterdir():
        if project_dir.is_dir():
            results_subdir = project_dir / "results"
            if results_subdir.exists():
                for json_file in results_subdir.glob("*.json"):
                    # Skip files with "with_rag" in name (those are KB experiments)
                    if "with_rag" not in json_file.name:
                        files.append(json_file)
    return files


def main():
    import argparse

    parser = argparse.ArgumentParser(description="Threshold sensitivity analysis")
    parser.add_argument(
        "--results-dir",
        type=Path,
        required=True,
        help="Directory containing project evaluation results",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Output JSON file for results (optional)",
    )

    args = parser.parse_args()

    if not args.results_dir.exists():
        print(f"Error: Results directory not found: {args.results_dir}")
        sys.exit(1)

    # Find all evaluation files
    eval_files = find_evaluation_files(args.results_dir)

    if not eval_files:
        print("No evaluation files found!")
        sys.exit(1)

    print(f"Found {len(eval_files)} evaluation files\n")

    # Analyze each file
    all_results = []
    for filepath in sorted(eval_files):
        print(f"Analyzing: {filepath.parent.parent.name}/{filepath.name}")
        results = analyze_evaluation_file(filepath)
        all_results.append(results)

    # Print summary table
    print("\n" + "=" * 100)
    print("THRESHOLD SENSITIVITY ANALYSIS")
    print("=" * 100)

    # Header
    print(f"\n{'Project':<15}", end="")
    for t in THRESHOLDS:
        print(f"  {t:.2f}  ", end="")
    print()
    print("-" * 100)

    # Print baseline F1 for each project at each threshold
    print("\nBASELINE F1 Scores:")
    for result in all_results:
        print(f"{result['project']:<15}", end="")
        for t in THRESHOLDS:
            f1 = result['baseline'][t]['f1']
            print(f" {f1*100:5.1f}% ", end="")
        print()

    # Print RAG F1
    print("\nRAG F1 Scores:")
    for result in all_results:
        print(f"{result['project']:<15}", end="")
        for t in THRESHOLDS:
            f1 = result['rag'][t]['f1']
            print(f" {f1*100:5.1f}% ", end="")
        print()

    # Print improvement percentage
    print("\nF1 Improvement (RAG vs Baseline):")
    for result in all_results:
        print(f"{result['project']:<15}", end="")
        for t in THRESHOLDS:
            baseline_f1 = result['baseline'][t]['f1']
            rag_f1 = result['rag'][t]['f1']
            if baseline_f1 > 0:
                improvement = ((rag_f1 - baseline_f1) / baseline_f1) * 100
            elif rag_f1 > 0:
                improvement = 100.0
            else:
                improvement = 0.0
            print(f" {improvement:+5.0f}% ", end="")
        print()

    # Calculate aggregate across all projects
    print("\n" + "=" * 100)
    print("AGGREGATE METRICS (All Projects Combined)")
    print("=" * 100)

    print(f"\n{'Threshold':<10} {'Baseline F1':>12} {'RAG F1':>12} {'Improvement':>12} {'Meets 20%?':>12}")
    print("-" * 60)

    for t in THRESHOLDS:
        baseline_tp = sum(r['baseline'][t]['tp'] for r in all_results)
        baseline_fp = sum(r['baseline'][t]['fp'] for r in all_results)
        baseline_fn = sum(r['baseline'][t]['fn'] for r in all_results)

        rag_tp = sum(r['rag'][t]['tp'] for r in all_results)
        rag_fp = sum(r['rag'][t]['fp'] for r in all_results)
        rag_fn = sum(r['rag'][t]['fn'] for r in all_results)

        # Calculate aggregate metrics
        baseline_prec = baseline_tp / (baseline_tp + baseline_fp) if (baseline_tp + baseline_fp) > 0 else 0
        baseline_rec = baseline_tp / (baseline_tp + baseline_fn) if (baseline_tp + baseline_fn) > 0 else 0
        baseline_f1 = 2 * baseline_prec * baseline_rec / (baseline_prec + baseline_rec) if (baseline_prec + baseline_rec) > 0 else 0

        rag_prec = rag_tp / (rag_tp + rag_fp) if (rag_tp + rag_fp) > 0 else 0
        rag_rec = rag_tp / (rag_tp + rag_fn) if (rag_tp + rag_fn) > 0 else 0
        rag_f1 = 2 * rag_prec * rag_rec / (rag_prec + rag_rec) if (rag_prec + rag_rec) > 0 else 0

        if baseline_f1 > 0:
            improvement = ((rag_f1 - baseline_f1) / baseline_f1) * 100
        elif rag_f1 > 0:
            improvement = 100.0
        else:
            improvement = 0.0

        meets_target = "YES" if improvement >= 20 else "NO"

        print(f"{t:<10.2f} {baseline_f1*100:>11.1f}% {rag_f1*100:>11.1f}% {improvement:>+11.1f}% {meets_target:>12}")

    # Save results if output specified
    if args.output:
        output_data = {
            "thresholds": THRESHOLDS,
            "projects": all_results,
        }
        with open(args.output, "w") as f:
            json.dump(output_data, f, indent=2)
        print(f"\nResults saved to: {args.output}")

    print("\n" + "=" * 100)
    print("RECOMMENDATION:")
    print("=" * 100)

    # Find best threshold based on aggregate improvement
    best_threshold = None
    best_improvement = float('-inf')

    for t in THRESHOLDS:
        baseline_tp = sum(r['baseline'][t]['tp'] for r in all_results)
        baseline_fp = sum(r['baseline'][t]['fp'] for r in all_results)
        baseline_fn = sum(r['baseline'][t]['fn'] for r in all_results)

        rag_tp = sum(r['rag'][t]['tp'] for r in all_results)
        rag_fp = sum(r['rag'][t]['fp'] for r in all_results)
        rag_fn = sum(r['rag'][t]['fn'] for r in all_results)

        baseline_prec = baseline_tp / (baseline_tp + baseline_fp) if (baseline_tp + baseline_fp) > 0 else 0
        baseline_rec = baseline_tp / (baseline_tp + baseline_fn) if (baseline_tp + baseline_fn) > 0 else 0
        baseline_f1 = 2 * baseline_prec * baseline_rec / (baseline_prec + baseline_rec) if (baseline_prec + baseline_rec) > 0 else 0

        rag_prec = rag_tp / (rag_tp + rag_fp) if (rag_tp + rag_fp) > 0 else 0
        rag_rec = rag_tp / (rag_tp + rag_fn) if (rag_tp + rag_fn) > 0 else 0
        rag_f1 = 2 * rag_prec * rag_rec / (rag_prec + rag_rec) if (rag_prec + rag_rec) > 0 else 0

        if baseline_f1 > 0:
            improvement = ((rag_f1 - baseline_f1) / baseline_f1) * 100
        elif rag_f1 > 0:
            improvement = 100.0
        else:
            improvement = 0.0

        if improvement > best_improvement:
            best_improvement = improvement
            best_threshold = t

    print(f"\nBest threshold for RAG improvement: {best_threshold:.2f} ({best_improvement:+.1f}% improvement)")
    print("\nNote: Lower thresholds accept more semantic matches, higher thresholds require near-exact matches.")


if __name__ == "__main__":
    main()

```
