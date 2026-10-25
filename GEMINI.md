# GEMINI.md

Workspace rules and project reference for Google Antigravity / Gemini agents working in this repository.

## Workspace Overview

This workspace contains an MSc thesis (Cybersecurity & Data Science) built around **SecReqGen**, a Python CLI and experimental pipeline that generates security requirements from user stories, comparing RAG-augmented generation against zero-shot generation across local Ollama models.

- **Current Phase:** Empirical work (Phases 1–4) concluded on 2026-05-25. The primary remaining deliverable is writing **Chapter 7 (Results & Evaluation)**.
- **Core Thesis Finding:** On generic OWASP-style stories, modern instruction-tuned LLMs already generate schema-valid, ASVS-aligned requirements zero-shot due to training-data overlap. On stories requiring **project-specific configuration knowledge** (environment variables, endpoints, internal classes), zero-shot baselines cite 0 docs-only tokens whereas the RAG pipeline reliably grounds requirements in project-specific identifiers—especially when paired with **Idea 19** (hybrid doc + code-grep retrieval), **Idea 15** (few-shot exemplars), and **Idea 21** (two-stage grounded-citation generation).

---

## Repository Layout & Git Safety

This workspace spans **two Git repositories**:

1. **Root Repository (`Thesis/`)**: Tracks university paperwork (`0 - */`, `1 - Plan/`), `coded_project/real_test_cases/`, `notebookLM_knowledge_base/`, and `podcast/`. It records `coded_project/secreqgen` as a gitlink (embedded repository without `.gitmodules`).
2. **Application Repository (`coded_project/secreqgen/`)**: Standalone Git repo for the Python package, experiment scripts, prompt templates, and research docs.
   - **CRITICAL GIT WARNING:** Its last commit (`c3cfbc8`) predates the 2026-05-19 retrieval audit. All post-audit fixes in `src/`, `scripts/`, `data/`, and `docs/` exist as **uncommitted working-tree changes**. Never run `git checkout`, `git reset`, `git stash`, or `git clean` inside `coded_project/secreqgen/` without explicit user confirmation.

---

## Document Precedence & The 2026-05-19 Retrieval Audit

On **2026-05-19**, an audit discovered that `similarity_threshold=0.7` in `RetrievalConfig` was higher than `all-mpnet-base-v2` cosine similarity scores ever reached on this corpus. Consequently, **every retrieval call prior to 2026-05-19 silently returned the 41-character fallback string** `"No relevant security documentation found."` All pre-audit F1 scores, Wilcoxon tests, and effect sizes measured prompt-template variation rather than RAG retrieval and **must never be cited as RAG results**.

### Authoritative Sources (under `coded_project/secreqgen/docs/`)
1. **`HANDOFF.md`**: Read **only the top section** (`CURRENT STATE — 2026-05-25`). Lower sections are preserved for historical provenance.
2. **`RAG_ABLATION_LAB_NOTEBOOK.md`** (§1–§12 cover all post-audit experiments) and **`RAG_RETRIEVAL_AUDIT_2026-05-19.md`** (audit postmortem).
3. **`CLAUDE_PERSONAL_REVIEW_2026-05-23.md`**, **`CROSS_FAMILY_CONTENT_QUALITY_2026-05-23.md`**, and **`RAG_IMPROVEMENT_RESEARCH_2026-05-24.md`**.

### Superseded / Historical Sources (Do Not Cite as Current Results)
- `coded_project/secreqgen/docs/log.md` (last updated January 2026; **do not append new entries here**—record new experimental findings in `RAG_ABLATION_LAB_NOTEBOOK.md` and update the top section of `HANDOFF.md`).
- `thesis_status_report.md`, `meta_n20_thesis.md`, `sub_test_qwen36_results.md`.
- `.claude_memory/` and `notebookLM_knowledge_base/` (frozen pre-audit snapshots from 2026-05-16/17).
- `coded_project/secreqgen/CLAUDE.md` (legacy December 2025 instructions).

---

## Environment, Build, and Test Commands

Run all development and experiment commands from `coded_project/secreqgen/` using the local `.venv` (Python 3.13; Python 3.14 is unsupported).

- **Always set `PYTHONPATH=src`**: macOS Sequoia sets the BSD `hidden` flag on `.pth` files created by editable installs, causing Python to skip them.
- **Set `TOKENIZERS_PARALLELISM=false`** when running embedding, retrieval, or experiment scripts.

```bash
# Recreate .venv (Python 3.13 + Poetry install + PYTHONPATH export in activate)
./scripts/setup-venv.sh

# Run fast unit tests (skipping broken test_cli.py collection; no Ollama needed)
PYTHONPATH=src .venv/bin/python -m pytest tests/unit --ignore=tests/unit/test_cli.py -m "not slow" -q

# Run a specific unit test class or function
PYTHONPATH=src .venv/bin/python -m pytest tests/unit/test_retriever.py::TestSimpleRetrieverRetrieve -q

# Run integration tests (requires running Ollama server)
PYTHONPATH=src .venv/bin/python -m pytest tests/integration -q

# Lint, format, and type-check
.venv/bin/ruff check src/ tests/
.venv/bin/black --check src/ tests/
PYTHONPATH=src .venv/bin/mypy src/

# Explore CLI commands (ingest | generate | evaluate {run,compare-runs,compare,report})
PYTHONPATH=src .venv/bin/python -m secreqgen --help
```

### Known Test Suite Quirks
- `tests/unit/test_cli.py` fails collection because `conftest.py` passes `mix_stderr=False` to `CliRunner`, which Click 8.2+ removed (installed: Click 8.3.1). Pass `--ignore=tests/unit/test_cli.py`.
- 5 unit tests fail due to pre-audit assertions (`test_config.py` expects `similarity_threshold == 0.7`; 4 query-builder tests in `test_retriever.py` expect pre-audit query strings). **Fix the tests if needed—never revert `similarity_threshold` to `0.7`.**

---

## Architecture & Experimental Pipeline

### Core Package (`coded_project/secreqgen/src/secreqgen/`)
1. **Ingestion (`ingestion/`)**: `MarkdownLoader` → `ArchitectureAwareChunker(max_chunking_level=3)` (strips YAML front matter, folds h4+ into parent h3) → `DocumentEmbedder` (`all-mpnet-base-v2`) → `SecReqGenVectorStore` (ChromaDB at `data/vectordb`, one collection per `DocumentType`).
2. **Retrieval (`retrieval/`)**: `SimpleRetriever` performs dense top-$k$ retrieval filtered by `similarity_threshold=0.4`, optionally reranked by `CrossEncoderReranker` (`cross-encoder/ms-marco-MiniLM-L-6-v2` over 30 candidates). If 0 chunks pass the threshold, `format_context()` silently returns `"No relevant security documentation found."` (41 chars).
3. **Generation (`generation/`)**: `SecurityRequirementsGenerator` builds prompts via `SecurityRequirementsPromptBuilder`, calls `OllamaClient` (honours `OLLAMA_HOST` and `SECREQGEN_LLM_*`), and parses JSON outputs into Pydantic schemas (`SecurityRequirement` with ASVS category, priority, threat mappings).
4. **Evaluation (`evaluation/`)**: `BaselineRunner` executes paired zero-shot and RAG generation per story. `EvaluationPipeline` computes semantic P/R/F1 against ground truth (`match_threshold=0.85`, `partial_threshold=0.70`). `multi_run.py` runs $N$ paired iterations and computes per-run and per-story Wilcoxon signed-rank tests and Cohen's $d_z$.
5. **Configuration (`config.py`)**: Pydantic Settings using `SECREQGEN_` prefix and `__` nested delimiter (e.g., `SECREQGEN_RETRIEVAL__SIMILARITY_THRESHOLD=0.4`). Note that `verification/judge.py` is unused in thesis experiments; judging is performed via standalone scripts.

### Winning Experiment Drivers (`coded_project/secreqgen/scripts/`)
The thesis's winning RAG pipeline lives in `scripts/` rather than `src/`:
- **`scripts/run_cross_family_winning_config.py`**: Main 4-model × 5-project × $N=10$ experiment driver combining:
  - **Idea 19 (`Idea19Retriever`)**: Duck-types `SimpleRetriever`, combining cross-encoder reranked doc chunks with an LLM-driven code-search agent (`grep -rEnI` over `coded_project/real_test_cases/repos/<project>`; Note: `rg` is a shell function on this machine, so scripts must invoke `grep`). Maps `bitwarden` → `bitwarden-server` via `REPO_DIR_OVERRIDE`.
  - **Idea 15 (Few-Shot Prompts)**: Monkey-patches `_baseline_generator.prompt_builder` and `_rag_generator.prompt_builder` to load templates from `data/winning_prompts/`.
- **`scripts/run_adversarial_probe.py`**: 5-story Mastodon adversarial probe testing docs-only configuration token citation.
- **`scripts/run_idea21_grounded_citation.py`**: Two-stage grounded-citation pipeline. Stage A uses a cross-family LLM to extract project-specific tokens from retrieved context; Stage B injects those tokens with a mandatory citation constraint using templates in `data/winning_prompts_idea21/`.
- **`scripts/judge_content_quality.py` & `scripts/rag_ablation_judge.py`**: LLM-as-judge scripts (`llama3:8b`).

> **Concurrency Hazard:** `_ingest_project()` in the experiment scripts calls `vectorstore.clear()` on the shared `coded_project/secreqgen/data/vectordb` directory before ingesting a project's corpus. **Never run two experiment scripts concurrently.**

---

## Datasets, Post-Audit Results & Verification

Each project under `coded_project/real_test_cases/<project>/` contains:
- `user_stories.json` (8 user stories; 5 in `mastodon_adversarial`)
- `ground_truth.json` (3–4 curated security requirements per story)
- `system_context.yaml` and `docs/` (enriched corpora: 70 keycloak, 47 gitlab, 45 mattermost, 20 mastodon, 17 bitwarden)
- `results_compare_runs_<label>_<model_slug>_n<N>/run_comparison_<ts>/{multi_run_report.json, raw_runs/run_NNN.json}`

**Valid Post-Audit Result Directories:**
- Only `results_compare_runs_winning_*` across the 5 main projects (`mastodon`, `keycloak`, `bitwarden`, `gitlab`, `mattermost`) and `results_compare_runs_{adversarial,idea21}_*` under `mastodon_adversarial/` are post-audit. All other `results*` directories are pre-audit artifacts.

**Mandatory Sanity Check for Any New Run:**
Always verify that `retrieval_context` lengths in `raw_runs/run_001.json` are well above `41` characters:
```bash
python3 -c "import json,sys; d=json.load(open(sys.argv[1])); print([len(s['rag_result']['retrieval_context']) for s in d['per_story_results']])" <path/to/raw_runs/run_001.json>
```

---

## Locked Experiment Parameters & Coding Standards

Do not modify these parameters without documenting and justifying the change in `RAG_ABLATION_LAB_NOTEBOOK.md`:
- **Generators:** `qwen3:30b-a3b-instruct-2507-q4_K_M`, `qwen3.6:latest`, `gemma4:26b`, `mistral-small3.2:24b` *(Note: if the local Ollama binary cannot load `qwen3.6:latest` or `gemma4:26b` due to model architecture support, `mistral-small3.2:24b` is used alongside `qwen3:30b`)*.
- **Cross-Family Agent / Token Extractor Role:** `mistral-small3.2:24b` (or `qwen3.6:latest` when the generator is `mistral-small3.2:24b`).
- **Judge Model:** `llama3:8b`
- **Embedding Model:** `sentence-transformers/all-mpnet-base-v2`
- **Cross-Encoder Reranker:** `cross-encoder/ms-marco-MiniLM-L-6-v2`
- **Retrieval `similarity_threshold`:** `0.4`
- **F1 Semantic Matcher Thresholds:** `match_threshold = 0.85`, `partial_threshold = 0.70`
- **Code Style:** 4-space indentation, 88-character line length (Black + Ruff), type annotations on functions, `snake_case` for functions/modules, `PascalCase` for classes, `UPPER_SNAKE_CASE` for constants.
