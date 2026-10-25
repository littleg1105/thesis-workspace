# SecReqGen — Technical Architecture (Prose Walkthrough)

*A no-code, prose-first walkthrough of the SecReqGen implementation, written for readers who need to understand what the code does without reading the code itself. Intended for NotebookLM ingestion alongside the orientation document.*

---

## 1. Tech stack at a glance

| Layer | Technology | Notes |
|---|---|---|
| Language | Python 3.11–3.13 | Python 3.14 not supported |
| Dependency manager | Poetry | |
| CLI framework | Typer | with Rich for terminal output |
| Validation | Pydantic 2.0 | Pydantic settings for config; Pydantic models for generated requirements |
| Vector database | ChromaDB | Local, file-backed |
| Embeddings | sentence-transformers — **`all-mpnet-base-v2`** | Chosen for semantic nuance |
| LLM | **Ollama** (local) — `qwen3:30b-a3b-instruct-2507-q4_K_M` (~18.6 GB) | Cross-model sub-test uses `qwen3.6:35b-a3b-coding-mxfp8` (~37.7 GB) |
| HTTP | httpx | Talks to Ollama HTTP API |
| Statistics | SciPy | Wilcoxon, paired t, Shapiro-Wilk |
| Testing | pytest | 247 tests in the project (autopilot tool) + frozen specs in `.council/specs/` |

Key tuning parameters (set in `config.py`, documented in `CLAUDE.md`):

- **Embedding model:** `all-mpnet-base-v2`
- **Chunk size:** 512 tokens max
- **Chunk overlap:** 50 tokens
- **Similarity threshold for "match":** 0.85
- **Similarity threshold for "review":** 0.70–0.85
- **System context YAML:** always injected into every prompt

---

## 2. The pipeline, end to end

The system is invoked via a single CLI `secreqgen`, structured as three sub-applications:

- `secreqgen ingest …` — load documents into the vector DB
- `secreqgen generate …` — produce security requirements for input user stories
- `secreqgen evaluate …` — measure quality against ground truth, optionally as a multi-run paired statistical comparison

For each user story passed through the system, the data flow has five conceptual stages.

### Stage 1 — Ingestion

The `ingestion/` package contains:

- **`loader.py`** — reads documents from disk. Supports policies, architecture docs, standards (mapped via a `DocumentType` enum).
- **`chunker.py`** — splits documents into 512-token chunks with 50-token overlap. Overlap reduces edge effects (a relevant sentence that straddles a chunk boundary still ends up wholly inside *some* chunk).
- **`embedder.py`** — feeds chunks through the `all-mpnet-base-v2` sentence-transformer to produce 768-dimensional dense vectors.
- **`metadata.py`** — attaches provenance metadata (document type, source filename, chunk index) so retrieved hits can be traced.

The output is written into ChromaDB.

### Stage 2 — Retrieval

The `retrieval/` package contains:

- **`vectorstore.py`** — thin wrapper around ChromaDB.
- **`retriever.py`** — defines `SimpleRetriever`, which at query time embeds the user story (plus any keyword-extracted augmentations), runs a k-nearest-neighbour search against the vector DB, and returns the top hits above the similarity threshold.

The retriever is used only by the RAG generation path. The baseline path bypasses it entirely.

### Stage 3 — Generation

The `generation/` package contains:

- **`llm_client.py`** — defines `OllamaClient`, a synchronous httpx-based client for the Ollama HTTP API. Tracks token counts and latency per call, which feeds the thesis metrics.
- **`prompts.py`** — prompt templates. The key invariant: a **system context YAML** is injected into every prompt regardless of mode, so baseline and RAG see the same baseline framing. The only difference between the two modes is whether retrieved KB chunks are also injected.
- **`generator.py`** — orchestrates a single generation: format the prompt → call the LLM → parse the response.
- **`schemas.py`** — Pydantic models for `UserStory`, `SecurityRequirement`, `GenerationResult`. The LLM is asked to produce structured JSON which is then validated against these schemas.

### Stage 4 — Verification (status uncertain)

The `verification/` package contains:

- **`judge.py`** — implements an **LLM-as-judge** layer. For each generated requirement, it asks the LLM to score the requirement on three axes (1–10 each):
  - **Relevance** — does it relate to the user story's security concerns?
  - **Specificity** — is it concrete (vs. vague like "ensure security")?
  - **Actionability** — can a developer implement it as written?
  - Plus a binary `keep`/`drop` verdict.

  Requirements with `keep: false` are filtered out before evaluation.

**Open question:** the thesis status report's pipeline description does **not** include this stage. It is unclear whether `judge.py` is invoked in the current Path A evaluation pipeline. If yes, the methodology disclosure is incomplete. If no, this is dead code that should be marked as such. **This is a documentation gap, not a known correctness problem.**

### Stage 5 — Evaluation

The `evaluation/` package is the heart of the thesis contribution. It contains:

- **`pipeline.py`** — defines `EvaluationPipeline.run()`, the single-pilot core. For each user story in the test set, it runs both baseline and RAG generation, calls the matcher and metrics calculator, and returns a `StoryEvaluationResult` per story plus an aggregate result.

- **`baseline.py`** — `BaselineRunner` orchestrates the side-by-side comparison: the same user story is sent through both modes, and the results are stored in a `ComparativeResults` object that pairs them.

- **`semantic_matcher.py`** — at the 0.85 similarity threshold, decides whether each generated requirement matches a ground-truth requirement. Uses the same embedding model as ingestion to compute cosine similarity. Returns true positives, false positives, false negatives, and "partial matches" (0.70–0.85, listed but not counted).

- **`metrics.py`** — computes precision, recall, **F1** from the matcher's output. F1 is the primary thesis metric.

- **`report.py`** — formats individual-pilot results.

- **`multi_run.py`** — *the methodology deliverable.* 577 lines. This is where the actual contribution of the thesis lives. It wraps `EvaluationPipeline.run()` and adds statistical machinery on top.

---

## 3. The multi-run methodology in detail

`multi_run.py` exposes the entry point `run_multi_evaluation(...)`. Conceptually:

```
For run_index in 1..N:
    pipeline.run() with baseline mode  →  per-story F1 list
    pipeline.run() with RAG mode       →  per-story F1 list

After N runs:
    For each story:
        baseline_F1s[story] = [N values]
        rag_F1s[story]      = [N values]
        diffs[story]        = [rag - baseline per run]
    For each run:
        baseline_agg_F1[run] = mean over stories
        rag_agg_F1[run]      = mean over stories
        agg_diff[run]        = rag_agg - baseline_agg
```

Then the statistical block:

- **`cohens_d_z_paired(diffs)`** — paired Cohen's `d_z`. Defined as `mean(diffs) / std(diffs, ddof=1)`. The "paired" version uses the SD of the *differences*, which is much smaller than the pooled SD when conditions are correlated — that is what makes effect sizes look large even when raw F1 differences look small.

- **`paired_test_with_sensitivity(...)`** — runs:
  - **Shapiro-Wilk normality test** on the differences.
  - **Wilcoxon signed-rank test** (the PRIMARY non-parametric paired test).
  - **Paired t-test** as a sensitivity check (assumes normality).
  Reports both p-values plus an interpretation: if Shapiro p > 0.05 and the two tests agree, the result is robust; if they disagree, Wilcoxon is the declared primary.

- **`per_story_paired_values(...)`** vs **`aggregate_runs(...)`** — these produce two different inferential views:
  - **Per-story** — for each user story, pair its N RAG-F1 values with its N baseline-F1 values. The data points fed to the test are pairs *across runs, within a story*. This is the **PRIMARY** test per the methodology document. It asks "is RAG reliably better on this specific story across re-runs?"
  - **Per-run** — for each run, pair its aggregate RAG F1 (mean across stories) with its aggregate baseline F1. The data points are pairs *across runs, aggregated over stories*. This is the **SENSITIVITY** test. It asks "is each run's overall F1 reliably higher under RAG?"

These two answer different questions and can legitimately disagree. The classic disagreement pattern: per-run shows strong positive (10/10 wins, d_z=+1.95), but per-story is non-significant (p=0.625, d_z=+0.28). This happens when the across-run signal is reliable, but per-story noise within a small number of stories (N=8) is large.

- **`MultiRunReport`** — serialises the whole result into JSON plus Markdown. Stored at `results_compare_runs_*/run_comparison_*/multi_run_report.json`.

### Why this design beats single-run

A single run says "RAG produced F1=0.107, baseline produced F1=0.060, RAG is +78% better." This is a comparison of two samples of size 1. The variance is invisible. The "+78%" is meaningless because we don't know if it would repeat.

The multi-run methodology says: *"Across 20 paired runs, RAG aggregate F1 was higher than baseline aggregate F1 in 19/20 runs, with mean difference +0.047 and SD-of-differences 0.027, giving d_z=+1.74 and Wilcoxon p=0.0001."* Now you know the result is reliable and how large the effect is.

This is the methodological contribution of the thesis: making the variance visible and the effect size honestly reportable, given a system (an LLM) that is intrinsically stochastic.

---

## 4. The `compare-runs` CLI entry

The CLI command added by autopilot v2:

```
secreqgen evaluate compare-runs \
    --stories <user_stories.json> \
    --ground-truth <ground_truth.json> \
    --output-dir <results_dir> \
    --num-runs 20 \
    --model qwen3:30b-a3b-instruct-2507-q4_K_M
```

This is the single command that drives every thesis pilot. The driver scripts (`per_project_pilot.sh`, `run_full_eval_v3.sh`, `run_thesis_n20_qwen36.sh`) are mostly bash wrappers that loop over projects, clear and re-ingest the per-project KB, then invoke this command.

---

## 5. The bootstrap pipeline (v3, paused)

Built but later set aside:

- **`scripts/bootstrap_dataset.py`** — given `owner/repo`, fetch README + SECURITY.md + manifest from GitHub, use the LLM to extract user stories, then run a deterministic rule (`asvs_templates.py`) to generate ground truth.
- **`scripts/asvs_templates.py`** — pure rule-based mapping from user-story keywords to OWASP ASVS-aligned requirement clusters. **No LLM is involved in ground-truth creation**, which is a deliberate defense against the "LLM-A grades LLM-A" circularity attack.
- **`scripts/repo_targets.txt`** — 36 hand-chosen GitHub repos across 10 categories.

The bootstrap *fetching* worked: 26/36 repos produced viable datasets. The bootstrap *evaluation* failed: the F1-floor effect (project-specific LLM output not matching generic ASVS templates) made the metric uninformative. The lesson — ground-truth alignment matters more than KB size — is itself a thesis contribution.

---

## 6. The autopilot tool (separate from the thesis itself)

The autopilot lives in a separate `yogirk_agent_council/agent-council/` tree and is not part of the thesis submission. But understanding what it is matters because two stages of the thesis methodology were *driven* by it:

- **Agent-council:** runs Claude, Codex, and Gemini in parallel at max reasoning effort, with heartbeats every 30 seconds and partial-output salvage on timeout, then collates their answers.
- **Autopilot:** decomposes a goal into leaf goals via a bootstrap council, dispatches `claude -p` workers to implement each leaf in an isolated git worktree, verifies against pre-frozen test specs, and runs a final-review council with **VETO-only authority** at the end.

The four veto codes: **SPEC_MISMATCH** (implementation drifted from goal), **PLACEHOLDER_LOGIC** (faked behaviour), **TEST_ONLY_CHEAT** (passed tests by gaming them), **SCOPE_BREACH** (over-built or under-built).

This is the system that issued the VETO that triggered the methodology pivot, and the same system that approved the rebuild. The "validating the design with the council before implementation" pattern that this thesis used twice is itself a transferable methodological discipline.

---

## 7. Where the results live (on disk)

For every pilot:

```
real_test_cases/<project>/
├── ground_truth.json
├── user_stories.json
├── system_context.yaml
├── results_compare_runs_pilot_v2_kb_fixed/   # pilot v2, N=10, hand-curated 4 projects
├── results_compare_runs_pilot_v3/            # pilot v3, N=10, auto-bootstrapped (paused)
├── results_compare_runs_thesis_n20/          # Path A, N=20, FINAL
├── results_compare_runs_qwen36_latest_n10/   # cross-model sub-test (3/4 projects)
└── results_v3/                                # earlier pre-pivot results — historical
```

Inside each `results_compare_runs_*/run_comparison_<timestamp>/` directory is the `multi_run_report.json` produced by `multi_run.py`. The cross-project synthesis scripts (`synthesize_pilot_v2.py`, `generate_figures.py`) read these JSON files to produce the tables and figures that appear in the status report.

---

## 8. Reproducibility

From the project root:

```
# Rebuild the cross-project synthesis tables
PYTHONPATH=src poetry run python scripts/synthesize_pilot_v2.py --version v2
PYTHONPATH=src poetry run python scripts/synthesize_pilot_v2.py --version v3

# Regenerate figures
.venv/bin/python scripts/generate_figures.py

# Re-read underlying reports
ls ../real_test_cases/*/results_compare_runs_pilot_v*/run_comparison_*/multi_run_report.json
```

In the Goodman et al. (2016) taxonomy this gives **methods reproducibility** (same code on the same data) and **inferential reproducibility** (same protocol on new data would yield the same statistical conclusion within sampling error). It does **not** give **results reproducibility** (bit-identical numerical outputs) — and the thesis explicitly defends why that is the correct tradeoff for an LLM-driven empirical system.
