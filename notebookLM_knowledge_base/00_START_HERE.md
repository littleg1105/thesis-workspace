# SecReqGen Thesis — NotebookLM Knowledge Base

**Owner:** George Georgopoulos (MSc Cybersecurity & Data Science, University of Piraeus, student ID MPKED24005)
**Supervisor:** Prof. Kotzanikolaou
**Snapshot date:** 2026-05-17 (sub-test results added)
**Source of truth for narrative:** `03_thesis_status_report.md` (last updated 2026-05-05 — predates the qwen3.6 sub-test completion; see `62_qwen36_subtest_results_synthesis.md` for the post-status-report update)

**Latest update (2026-05-17):** the qwen3.6 cross-model sub-test is now complete across all 10 hand-curated projects at N=10. **6 of 10 per-project verdicts shifted under the model swap** — keycloak (the original anchor) and mastodon collapsed to null; both negatives (mattermost, strapi) sign-flipped to null; gitlab and nextcloud strengthened; 4 nulls stayed null. See `62_qwen36_subtest_results_synthesis.md`.

---

## What is this folder?

This is a curated export of the SecReqGen MSc thesis knowledge base, prepared for upload to Google NotebookLM. It contains everything an outside reader needs to understand:

1. What the thesis is about
2. What was tried, in what order, and what was learned at each step
3. What the current defended claim is
4. **The actual codebase** (~10,000 lines of Python + shell, bundled into themed markdown files)
5. **How user stories and ground truth were created** (the methodological hot spot)
6. What is still open

The original project lives at `/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/secreqgen/`. This folder is a **snapshot**, not a live mirror — re-export if the source changes.

---

## How to use this with NotebookLM

1. Upload every file in this folder (and the `figures/` subfolder) as sources to a new NotebookLM notebook. The folder is sized comfortably below NotebookLM's 300-source ceiling.
2. Read `01_ORIENTATION.md` first. It is the master narrative in plain English.
3. Then use `09_SUGGESTED_QUESTIONS.md` to seed your first interactions with NotebookLM.

NotebookLM citation tip: every claim it makes will cite a source number — match it to the filename prefix here (e.g. "Source 03" = `03_thesis_status_report.md`).

---

## Reading order (if you're new to the project)

1. **`01_ORIENTATION.md`** — the full story end to end, ~6500 words, self-contained.
2. **`02_ARCHITECTURE.md`** — prose walkthrough of the codebase.
3. **`45_ground_truth_methodology.md`** — how the evaluation datasets were created (the methodological hot spot).
4. **`03_thesis_status_report.md`** — the original 714-line canonical narrative, in the author's voice.
5. Pick a project example: `46_dataset_example_keycloak.md` (hand-curated) and `47_dataset_example_chroma.md` (auto-bootstrapped) for the contrast.
6. Pick a code bundle: `30_code_methodology_multi_run.md` is the thesis-contribution code.
7. Then `09_SUGGESTED_QUESTIONS.md` to start chatting with NotebookLM.

---

## Full file index

### Synthesised entry points (written 2026-05-16, NOT in the original repo)
- `00_START_HERE.md` — this file
- `01_ORIENTATION.md` — **the master narrative**, plain English, the whole story end to end
- `02_ARCHITECTURE.md` — **the code walkthrough**, as prose, complements the bundled code files
- `09_SUGGESTED_QUESTIONS.md` — questions to ask NotebookLM, grouped by use case
- `45_ground_truth_methodology.md` — **how user stories and ground truth were created**, with the hand-curated vs auto-bootstrapped distinction

### Canonical project documents
- `03_thesis_status_report.md` — the authoritative 714-line narrative written by the author 2026-05-04 (last updated 2026-05-05)
- `04_initial_thesis_goals.md` — the original goals before any pivots
- `05_thesis_proposal_gr.md` — the Greek thesis proposal
- `06_proposal_explanations.md` — commentary on the proposal
- `07_stoxoi_ergasias.md` — Greek "thesis objectives" doc
- `08_presentation.md` — supervisor-facing slide deck contents

### Methodology — the three rev. 2 proposals (post-VETO pivot)
- `10_methodology_compare_runs_design.md` — design of the `secreqgen evaluate compare-runs` subcommand and multi-run paired statistics
- `11_methodology_reproducibility.md` — Goodman/Fanelli/Ioannidis-anchored reproducibility framing for the thesis
- `12_methodology_goal6_rewording.md` — Greek + English revision of thesis Goal 6
- `13_methodology_next_steps.md` — Council-recommended next steps (Path A etc.)
- `14_methodology_proposals_README.md` — README for the proposals folder

### Results
- `15_results_meta_n20_thesis.md` — pooled cross-project meta-analysis at N=20 (the FINAL results)
- `16_results_meta_v2_baseline.md` — earlier 4-project pilot v2 synthesis

### Sub-test
- `17_subtest_qwen36_design.md` — design rationale for the cross-model qwen3.6 validation sub-test

### Reference
- `18_reference.md` — terms, definitions, references

### Implementation phases (pre-pivot framing — historical)
- `20_phase_1_foundation.md`
- `21_phase_2_ingestion.md`
- `22_phase_3_generation.md`
- `23_phase_4_evaluation.md`
- `24_phase_5_optimization.md`

### Project-level config / dev guidance
- `25_README_project.md` — the secreqgen README
- `26_CLAUDE_dev_instructions.md` — Claude Code instructions for the repo
- `27_thesis_plan_official.pdf` — the officially filed thesis plan PDF (2026-01-03)

### Codebase — the actual source, bundled by package (each file = brief intro + full code in fenced blocks)
- `30_code_methodology_multi_run.md` — **multi_run.py** — the thesis-contribution code (577 lines)
- `31_code_evaluation_pipeline.md` — pipeline.py + baseline.py
- `32_code_evaluation_metrics.md` — metrics.py + semantic_matcher.py + report.py
- `33_code_generation.md` — llm_client.py + generator.py + prompts.py + schemas.py
- `34_code_retrieval.md` — retriever.py + vectorstore.py
- `35_code_ingestion.md` — loader.py + chunker.py + embedder.py + metadata.py
- `36_code_verification_judge.md` — judge.py (the LLM-as-judge module of uncertain status)
- `37_code_cli.md` — cli.py (the 1822-line Typer CLI)
- `38_code_config_and_logging.md` — config.py + logging.py + exceptions.py
- `39_code_output.md` — formatter.py + exporter.py
- `40_scripts_pilot_drivers.md` — per_project_pilot.sh, run_full_eval_v3.sh, run_thesis_n20.sh, run_thesis_n20_qwen36.sh
- `41_scripts_bootstrap.md` — bootstrap_dataset.py + asvs_templates.py + repo_targets.txt + fetch_docs_for_unevaluated.py
- `42_scripts_analysis.md` — synthesize_pilot_v2.py + meta_analysis.py + generate_figures.py + cross_model_comparison.py + threshold_analysis.py
- `43_tests_frozen_specs.md` — the 5 frozen test_g{1..5}.py specs from autopilot v2
- `44_configs.md` — system_context_template.yaml

### Evaluation datasets — all 10 hand-curated projects + 1 auto-bootstrapped example
Each project file contains the complete `user_stories.json`, `ground_truth.json`, and `system_context.yaml` for that project. The hand-curated set is what the FINAL thesis claim is based on (Path A N=20). The chroma example illustrates the auto-bootstrapped alternative that hit the F1-floor.

- `46_dataset_example_keycloak.md` — keycloak (Path A: d_z=+1.54 ⭐+++, "the anchor")
- `47_dataset_example_chroma.md` — chroma (auto-bootstrapped, ASVS-templated, illustrative)
- `48_dataset_mastodon.md` — mastodon (Path A: d_z=+1.69 ⭐+++, strongest positive)
- `49_dataset_gitlab.md` — gitlab (Path A: d_z=+1.10 ⭐++)
- `50_dataset_nextcloud.md` — nextcloud (Path A: d_z=+0.90 ⭐++)
- `51_dataset_mattermost.md` — mattermost (Path A: d_z=−0.99 ⭐−−, strongest negative)
- `52_dataset_strapi.md` — strapi (Path A: d_z=−0.71 ⭐−)
- `53_dataset_bitwarden.md` — bitwarden (Path A: null; pilot v1 "+100%" artefact)
- `54_dataset_discourse.md` — discourse (Path A: null)
- `55_dataset_grafana.md` — grafana (Path A: null)
- `56_dataset_joomla.md` — joomla (Path A: null)

### Raw statistical results
- `60_results_path_a_reports.md` — all 10 `multi_run_report.json` files from the FINAL Path A N=20 runs under qwen3:30b (with per-story and per-run statistics, run timestamps, full Wilcoxon and paired-t outputs)
- `61_results_qwen36_subtest_reports.md` — all 10 qwen3.6 sub-test reports at N=10 (rebuilt 2026-05-17 — was 3 of 4, now complete)
- `62_qwen36_subtest_results_synthesis.md` — synthesised cross-model verdict comparison written 2026-05-17, since no author-written analysis of the sub-test exists yet. Contains the headline finding (6/10 verdict shifts) and concrete implications for thesis writeup.

### Figures
- `figures/fig1_v2_baseline_vs_rag.png` — pilot v2 F1 by project
- `figures/fig2_v3_dz_distribution.png` — pilot v3 d_z spread (showing F1-floor issue)
- `figures/fig3_kb_size_vs_effect.png` — KB chunk count vs effect (the hypothesis later falsified)
- `figures/fig4_keycloak_trajectories.png` — keycloak's clean 10/10 win pattern
- `figures/fig5_journey_timeline.png` — visual timeline of the project's pivots
- `figures/fig6_n20_per_run_dz.png` — final N=20 per-run d_z by project
- `figures/fig7_n20_per_story_diffs.png` — final N=20 per-story diffs

### Stale / superseded — kept for historical reference
- `99_SUPERSEDED_log.md` — old phase-based log; pre-pivot results that contradict the final ones. **Useful for asking NotebookLM "how did the project framing evolve?"** but not for current claims.

---

## One-paragraph project summary

SecReqGen is a CLI tool that generates security requirements from user stories using a local LLM, with two modes: baseline (zero-shot) and RAG (retrieval-augmented from project-specific security docs). The original hypothesis was *"RAG > baseline."* After a methodology pivot triggered by a multi-agent council's VETO of a flawed first attempt, the project rebuilt around a **multi-run paired-statistics methodology** (N=20 runs per project, per-story Wilcoxon primary, paired t-test sensitivity, paired Cohen's `d_z`). The final empirical run under qwen3:30b (Path A, 2026-05-05) on 10 hand-curated projects found that RAG benefit is **project-dependent**: 4 positive, 2 negative, 4 null, pooled p=0.528. A subsequent cross-model validation under qwen3.6:35b at N=10 (completed 2026-05-16) found that **6 of 10 per-project verdicts shifted under the model swap**, including both anchors — establishing that the per-project verdicts are model-conditional but the heterogeneity itself replicates. The thesis defends a **methodology-first claim**: the contribution is a methodology that makes both per-project effect heterogeneity AND model-conditionality reliably measurable. The empirical findings are conditional (project- and model-dependent) in ways single-run protocols cannot expose. The two model-invariant positive results are gitlab and nextcloud.
