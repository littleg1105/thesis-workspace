# Technical stack and pipeline

All file paths are relative to `coded_project/secreqgen/` unless otherwise
noted.

## Top-level layout

- `coded_project/secreqgen/` — Python package, Poetry-managed, 9.7k LOC under `src/secreqgen/`
- `coded_project/real_test_cases/` — 10 hand-curated + 26 auto-bootstrapped project datasets; each has `user_stories.json`, `ground_truth.json`, `system_context.yaml`, and per-pilot `results_compare_runs_*` dirs containing `multi_run_report.json`
- `0 - Paperwork/`, `0 - Stage - Presenting Ideas and Initial Proposal/`, `0 - Templates and Examples to Follow/` — university paperwork and templates
- `1 - Plan/` — `ThesisProposal.docx`, `Thesis_Plan_GGeorgopoulos_MPKED24005_3-1-2026.pdf`

Inside `coded_project/secreqgen/`:

- `src/secreqgen/` — code (ingestion, retrieval, generation, evaluation, output, verification)
- `docs/` — proposals, status reports, figures, presentation, log
- `docs/proposals/` — the three rev. 2 design docs that resolved the autopilot VETO
- `scripts/` — pilot drivers, dataset bootstrap, figure generation, meta-analysis, cross-model comparison
- `.autopilot/` — current agent-council autopilot state (5-leaf v2 run APPROVED)
- `.autopilot-archived-2026-05-03/` — the original 6-leaf v1 run that got VETOED
- `.council/specs/` — frozen test specs `test_g{1..5}.py` driving autopilot v2
- `prompts/` — empty directory (no contents)

## Pipeline end-to-end

Walked with file:line citations. Default CLI entry is `secreqgen` from `pyproject.toml`, defined in `src/secreqgen/cli.py`.

### 1. Ingestion → vector database

- `src/secreqgen/ingestion/loader.py` — loads markdown/RST/txt/PDF/YAML files from a project's docs dir.
- `src/secreqgen/ingestion/chunker.py:43-76` — `ArchitectureAwareChunker`. Markdown-header-aware. **max_chunk_tokens=512, overlap_tokens=50, encoding=cl100k_base** (`chunker.py:62-65`). Token counting via tiktoken.
- `src/secreqgen/ingestion/embedder.py:46-77` — `DocumentEmbedder` wraps `sentence_transformers.SentenceTransformer`. **Default model: `all-mpnet-base-v2`, 768-dim embeddings** (`embedder.py:37, 46-54`).
- `src/secreqgen/retrieval/vectorstore.py:93-99` — `chromadb.PersistentClient` persisted at `data/vectordb/`. **Vector DB: Chroma (chromadb)**.

CLI: `secreqgen ingest documents <dir> --type architecture` and `secreqgen ingest clear --force`.

### 2. Retrieval

- `src/secreqgen/retrieval/retriever.py:107-122` — `SimpleRetriever`. **Defaults: top_k=5, similarity_threshold=0.7** for retrieval filtering (`retriever.py:107-108`).
- `retriever.py:151-172` — runs `vectorstore.query(n_results=k)`, then filters by `similarity >= self.similarity_threshold`.

### 3. Generation

- `src/secreqgen/generation/llm_client.py:39-52` — `OllamaClient`. Talks to local Ollama server (`http://localhost:11434`). Comment at `llm_client.py:161` mentions special handling for "qwen3.6, deepseek-r1, etc." — newer thinking-mode models.
- `src/secreqgen/generation/prompts.py` — prompt templates including OWASP ASVS-aware system prompt and few-shot examples (the "PBKDF2 600,000 iterations" example is in this file, per log.md analysis).
- `src/secreqgen/generation/generator.py` — orchestrates story → optional retrieval → prompt assembly → LLM call → Pydantic-validated `GenerationResult`.

**Production LLM (baseline thesis run):** `qwen3:30b-a3b-instruct-2507-q4_K_M` — Qwen3 30B Active-3B MoE, Instruct, Q4_K_M quantization (~18.6 GB on Ollama). Documented in `sub_test_qwen36.md:11-15`.

**Sub-test LLM (qwen36):** **`qwen3.6:latest`** as actually used — confirmed in `multi_run_report.json:config.model`. The design doc `sub_test_qwen36.md:25-27` originally specified `qwen3.6:35b-a3b-coding-mxfp8` (37.7 GB, coding-tuned), but the runs used `qwen3.6:latest` instead. **Possible discrepancy worth flagging at viva.**

### 4. Evaluation

- `src/secreqgen/evaluation/baseline.py` — `BaselineRunner` runs both modes (baseline-only and RAG) over the same story set in one pass.
- `src/secreqgen/evaluation/semantic_matcher.py:111-132` — `SemanticMatcher`. **Defaults: `match_threshold=0.85` (TP), `partial_threshold=0.70` (partial / no FP)** (`semantic_matcher.py:111-112`). Cosine similarity on `all-mpnet-base-v2` embeddings.
- `src/secreqgen/evaluation/metrics.py` — `MetricsCalculator` computes precision, recall, F1 from match-result counts. Hallucination rate = generated requirements that do not match any ground-truth at any threshold.
- `src/secreqgen/evaluation/pipeline.py:85-117` — `EvaluationPipelineResult`. The per-story / aggregate / comparison dataclass that downstream code consumes.
- `src/secreqgen/evaluation/report.py` — exports HTML/markdown reports.

### 5. Multi-run paired statistics (the methodology contribution)

`src/secreqgen/evaluation/multi_run.py` — 577 lines, built by autopilot v2 leaf goals g1–g5 (`.autopilot/state.json`).

- `multi_run.py:112` — `cohens_d_z_paired(baseline, rag)` returns `(d_z, label)` where label is Cohen-1988 small/medium/large.
- `multi_run.py:149` — `paired_test_with_sensitivity(baseline, rag)` returns Wilcoxon-signed-rank (PRIMARY), paired t-test (sensitivity), Shapiro-Wilk on the differences for normality reporting. Uses `scipy.stats.wilcoxon`, `scipy.stats.ttest_rel`, `scipy.stats.shapiro` (`multi_run.py:180,193`).
- `multi_run.py:242` — `aggregate_runs` (mean/std/min/max across runs).
- `multi_run.py:277` — `collect_per_story_f1` (story_id → list[float], one per run).
- `multi_run.py:311` — `per_story_paired_values` (returns equal-length baseline/rag pairs per story, averaged across runs).
- `multi_run.py:366` — `run_multi_evaluation` orchestrator.
- `multi_run.py:490` — `MultiRunReport` Pydantic-ish dataclass that gets serialized to `multi_run_report.json`.

CLI entry: `secreqgen evaluate compare-runs <stories.json> <ground_truth.json> --runs N --context <ctx.yaml> --model <name> --output <dir>` (`cli.py:1116-1117`).

### Statistical primitives used

- **Wilcoxon signed-rank** — primary, non-parametric, paired. `scipy.stats.wilcoxon`.
- **Paired t-test** — sensitivity check, parametric, paired. `scipy.stats.ttest_rel`.
- **Shapiro-Wilk** — normality of the differences, only reported (not used to gate which test is "official"). `scipy.stats.shapiro`.
- **Cohen's d_z** — paired effect size, defined per Lakens 2013. Implemented at `multi_run.py:112`.
- **Fisher's combined p** — across-project meta-analysis. In `scripts/meta_analysis.py`.

### Driver scripts (under `scripts/`)

- `per_project_pilot.sh` — v2 driver (N=10, 4 hand-curated projects).
- `run_full_eval_v3.sh` — v3 driver, auto-bootstrap 36 projects (paused at 12).
- `run_thesis_n20.sh` — Path A driver, N=20 on 10 hand-curated projects.
- `run_thesis_n20_qwen36.sh` — qwen3.6 sub-test driver. Subset: `mastodon mattermost bitwarden keycloak`. Default N=20, but the actual sub-test ran at N=10 with `OUTPUT_DIR_NAME=results_compare_runs_qwen36_latest_n10`.
- `bootstrap_dataset.py` — fetches GitHub README/SECURITY/manifests → user stories via Ollama → ground truth via deterministic ASVS rules.
- `asvs_templates.py` — the deterministic ASVS rule mapping. **No LLM in ground-truth generation** — defends against "LLM-A grades LLM-A" circularity.
- `meta_analysis.py` — pooled across-project synthesis: Wilcoxon, weighted d_z, Fisher's combined p, KB-richness subgroups.
- `cross_model_comparison.py` — qwen3 vs qwen3.6 verdict alignment.
- `synthesize_pilot_v2.py` — v2/v3 cross-project tables (Markdown).
- `generate_figures.py` — produces `docs/figures/fig{1..7}.png`.
- `generate_powerpoint.py` — produces `docs/SecReqGen_Status.pptx`.

### Modules that exist but are not used in the multi-run pipeline

- `src/secreqgen/verification/judge.py` (307 lines) — `LLMJudge` for "LLM-as-judge" verification of generated requirements. **Built but not in the compare-runs pipeline.** Mentioned as a future filter in log.md but never wired into Path A.
- `src/secreqgen/output/exporter.py` / `formatter.py` — HTML/markdown report generation for single-run output. Used in `secreqgen evaluate run`, not in `compare-runs`.
- `src/secreqgen/evaluation/report.py` — single-run HTML report. Same situation.
- `real_test_cases/run_isolated_evaluation.py` and `run_evaluation.py` — old January-era driver scripts. Superseded by the multi-run pilot driver but still on disk.

### Test infrastructure

- `tests/` and `.council/specs/test_g{1..5}.py` — pytest. 21 frozen-spec tests for the multi-run module, all passing per `.autopilot/state.json:green_commit`. Phase-1 schema/config tests (28) also pass.
