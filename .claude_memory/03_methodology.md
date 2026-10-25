# Methodology pivots — chronological

Every pivot below has the form: **what changed → what triggered it →
what the result was → where it's documented.**

## 1. Phase 1–4 (Dec 2025 – early Jan 2026): baseline scaffolding

What: built ingestion, retrieval, generation, evaluation, semantic matching,
basic CLI. 28 unit tests passing.

Trigger: thesis proposal Goals 1–5.

Result: single-run evaluation works. `secreqgen evaluate run` produces a
`multi_run_report.json`-style single-run report.

Docs: `docs/log.md:1-700` (this is the only era log.md actually covers; it
stops in late December 2025 — log.md is stale relative to everything
after).

## 2. First-run autopilot VETO (around 2026-04, archived 2026-05-03)

What: pointed the multi-agent autopilot (Claude / Codex / Gemini council)
at "build Goal-6 reproducible-evaluation infrastructure." The bootstrap
council decomposed it into 6 leaf goals. All 6 implemented cleanly, 12
commits, all tests green. **Final-review council unanimously VETOED with
code `SPEC_MISMATCH`.**

Trigger: the leaf goals had replaced the real LLM-driven evaluation with
a deterministic mock LLM + frozen corpus, producing "reproducibility"
that was actually reframing — measuring the mock against the fixture
instead of measuring the system under test.

Result: VETO accepted. Implementation rolled back / archived.

Docs:
- `coded_project/secreqgen/.autopilot-archived-2026-05-03/FINAL_REVIEW_VETO.md`
- `coded_project/secreqgen/.autopilot-archived-2026-05-03/AUTOPILOT.md`
- `docs/thesis_status_report.md` Sections 1–3.

## 3. Three rev. 2 proposals (early May 2026)

What: instead of writing code, wrote three methodological documents and
sent them through a validation council before any implementation.

The three proposals:

1. `docs/proposals/compare-runs-design.md` — design for a new
   `secreqgen evaluate compare-runs` subcommand that runs the **existing**
   `EvaluationPipeline.run()` N times and reports paired statistics.
   No mock LLM. Reuses real Ollama, real retriever, real metrics.
2. `docs/proposals/reproducibility-considerations.md` — draft of a
   Chapter-6 section anchored on Goodman, Fanelli & Ioannidis (2016)
   distinguishing methods / inferential / results reproducibility.
   Argues SecReqGen claims methods + inferential reproducibility,
   not numerical.
3. `docs/proposals/goal-6-rewording.md` — three reworded versions of
   thesis Goal 6 in Greek + English, options A → B → C from flexible
   to specific.

Trigger: the autopilot VETO.

Result of validation-council pass on these proposals (all three agents
converged): per-story pairing becomes PRIMARY (not per-run); N=20 default,
N=10 dev pilot; Wilcoxon primary + paired t-test sensitivity (not
co-equal); explicit `d_z` naming; Goodman et al. anchor; Goal 6 Option A.

Docs: `docs/proposals/*.md`, `docs/proposals/README.md`.

## 4. Implementation v2 (clean autopilot run, 2026-05-03)

What: autopilot v2 was pointed at the rev. 2 `compare-runs-design.md`.
Bootstrap council decomposed into **5 leaf goals (g1–g5)**, 12 commits,
21 frozen-spec tests, all green. **Final-review council APPROVED.**

Trigger: completion of rev. 2 proposals.

Result: `src/secreqgen/evaluation/multi_run.py` (577 lines), new CLI
subcommand `secreqgen evaluate compare-runs`, frozen tests at
`.council/specs/test_g{1..5}.py`.

Docs: `.autopilot/state.json`, `.autopilot/FINAL_REVIEW_OK.md`,
`docs/thesis_status_report.md` Section 6.

## 5. Pilot v1 — broken-KB bitwarden (mid-May)

What: first real run of `compare-runs` on bitwarden. KB had only 23 chunks,
all from `@strapi/permissions` (KB had not been cleared between projects).
RAG and baseline F1 came out roughly equal (~0.13), RAG slightly negative.

Trigger: just running it on real data.

Result: the multi-run methodology immediately exposed that the prior
single-run "bitwarden +100% RAG benefit" headline (recorded in log.md) was
a sampling artefact. Self-correcting methodology, as designed.

Docs: `docs/thesis_status_report.md` Section 7.

## 6. Pilot v2 — per-project KB, 4 projects

What: wrote `scripts/per_project_pilot.sh`. For each project: clear KB →
ingest only that project's docs → run N=10 paired pilot. Ran on
nextcloud (9 chunks), strapi (23), bitwarden (133), keycloak (548).

Trigger: pilot v1's broken-KB finding.

Result: **keycloak per-run d_z=+1.95 p=0.002**, all 10 paired runs in
the same direction. Other 3 projects null. Per-story (primary) test was
underpowered at N=8 stories. Suggested a KB-size threshold (≥500 chunks)
hypothesis — later rejected at N=20.

Docs: `docs/thesis_status_report.md` Section 8, `docs/figures/fig{1,3,4}.png`,
`docs/meta_v2_baseline.md`.

## 7. Pilot v3 — auto-bootstrap to 36 projects, F1-floor discovery

What: built `scripts/bootstrap_dataset.py` + `scripts/asvs_templates.py`
to auto-generate datasets from GitHub repos. 26 of 36 bootstraps
succeeded. Ran the paired pilot on 12 of the 26 before pausing.

Trigger: keycloak v2 success → "let's scale to 30+ projects."

Result: **The F1 floor effect.** Most baseline F1 values came in at
0.00–0.04 because the bootstrapped ASVS-template ground truth is generic
and doesn't match the project-specific RAG output the LLM produces. The
methodology was technically computable but had near-zero statistical power.
Two projects (clickhouse, directus, kratos) flagged as "d_z artifact"
where one condition's std collapsed.

Insight: ground-truth alignment matters more than KB size.

Docs: `docs/thesis_status_report.md` Sections 9–10, `docs/figures/fig2.png`.

## 8. Path A — N=20 on all 10 hand-curated projects (2026-05-05)

What: the council recommendation was "scale the analysis, not the dataset."
Ran N=20 paired pilot on **all 10 hand-curated projects** (the v2 four,
plus 6 others after fetching SECURITY.md / README from their repos).

Trigger: pilot v3 F1-floor diagnosis.

Result: the headline finding of the thesis as it stands.

- 4 projects strongly positive (p<0.005): mastodon (d_z=+1.69), keycloak (+1.54), gitlab (+1.10), nextcloud (+0.90).
- 2 projects strongly negative (p<0.05): mattermost (d_z=-0.99), strapi (-0.71).
- 4 projects null: bitwarden, joomla, grafana, discourse.
- Pooled per-story Wilcoxon p=0.528 (the cross-project heterogeneity averages out the pooled effect).
- KB-size hypothesis from v2 **rejected**: mastodon (10 chunks) and gitlab (20 chunks) show the largest positive effects.

Per-story Wilcoxon is the PRIMARY test (declared in `compare-runs-design.md`).
The per-run test is a sensitivity check; it's where the per-project
verdicts get their statistical significance, because per-story is
underpowered at N=8 stories/project.

Docs: `docs/meta_n20_thesis.md`, `docs/thesis_status_report.md` Section 11,
`docs/figures/fig6.png`, `docs/figures/fig7.png`,
`real_test_cases/*/results_compare_runs_thesis_n20/`.

## 9. qwen3.6 sub-test (2026-05-07 design → 2026-05-16 results)

What: re-ran the multi-run paired pilot on a 4-project subset
(keycloak, mastodon, mattermost, bitwarden — one per outcome category)
under a different base model. Tests whether the per-project verdicts are
model-invariant.

Trigger: viva-defensibility concern — "your finding is conditional on
one base model."

**Design said:** model `qwen3.6:35b-a3b-coding-mxfp8`, N=20. **Actual run:**
model `qwen3.6:latest` (~24 GB MoE, think:false), N=10. The discrepancy
is documented inside the generated comparison doc (`sub_test_qwen36_results.md`).

Result (all 4 projects, complete as of 2026-05-16 08:33):

| Project | qwen3 verdict | qwen3.6 verdict | agree? |
|---|---|---|---|
| mastodon | STRONG + (d_z=+1.69, p=0.0002) | null (d_z=+0.30, p=0.375) | NO |
| mattermost | STRONG − (d_z=-0.99, p=0.0007) | null (d_z=+0.16, p=0.688) | NO (sign flipped) |
| bitwarden | null (d_z=+0.03) | null (d_z=+0.63, p=0.131) | YES |
| keycloak | STRONG + (d_z=+1.54, p=0.0002) | null (d_z=-0.01, p=0.922) | NO |

**Only 1 of 4 agree.** Per the sub-test's own interpretation guide
(`sub_test_qwen36.md:144-145`), "2 or fewer agree" means the n20 baseline
result is partially model-specific and the thesis claim must be re-narrowed
to "under qwen3 specifically." This is now the active scope qualifier.

Docs: `docs/sub_test_qwen36.md` (design), `docs/sub_test_qwen36_results.md`
(results), `real_test_cases/{mastodon,mattermost,bitwarden,keycloak}/results_compare_runs_qwen36_latest_n10/run_comparison_*/multi_run_report.json`.
