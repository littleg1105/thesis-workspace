# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this workspace is

An MSc thesis (Cybersecurity & Data Science) built around **SecReqGen**: a CLI that generates security requirements from user stories, comparing a RAG pipeline against zero-shot generation with local Ollama models. Empirical work stopped on 2026-05-25. The next deliverable is Chapter 7 (results), which has not been written yet.

## Layout: two git repos

- **Root repo (`Thesis/`)** tracks the docs, `coded_project/real_test_cases/`, the knowledge base and the podcast. It records `coded_project/secreqgen` only as a gitlink (an embedded repo with no `.gitmodules`), so code commits must be made *inside* `secreqgen/`.
- **`coded_project/secreqgen/`** is the Python package and has its own repo. Its last commit (`c3cfbc8`) **predates the 2026-05-19 audit**. The audit fixes in `src/`, plus every post-May doc, script and `data/` file, exist only as uncommitted changes. Don't run `checkout`/`stash`/`clean`/`reset` there without asking.
- **`coded_project/real_test_cases/`** (~2.7 GB) holds the per-project datasets and experiment outputs. `repos/` contains cloned source trees that the code-search agent greps.
- `notebookLM_knowledge_base/` and `.claude_memory/` are frozen **pre-audit** snapshots (2026-05-16/17). Their results narrative is superseded.
- `podcast/` is a narrative series about the thesis. `0 - …/` and `1 - Plan/` hold university paperwork, the proposal and the thesis plan (Greek .doc/.docx/.pdf).

## Which documents to trust

On 2026-05-19 an audit found that **every retrieval in every experiment up to that date had returned the fallback string** `"No relevant security documentation found."` (41 chars). The cause was `similarity_threshold=0.7`, a value all-mpnet-base-v2 cosine scores never reach on this corpus. Every pre-audit F1, d_z or verdict (Path A N=20, the qwen3.6 sub-test, the first cross-family matrix) therefore measures prompt-structure variation, not a RAG effect. **Never cite them as RAG results.**

Precedence (all paths under `coded_project/secreqgen/docs/`):
1. `HANDOFF.md`: only the top section, "CURRENT STATE — 2026-05-25". Lower sections are historical.
2. `RAG_ABLATION_LAB_NOTEBOOK.md` (§1–§12 are all post-audit experiments) and `RAG_RETRIEVAL_AUDIT_2026-05-19.md` (the postmortem).
3. Superseded, kept only for history: `thesis_status_report.md`, `meta_n20_thesis.md`, `sub_test_qwen36_results.md`, `log.md` (last real entry January 2026; it contradicts later results), plus the NotebookLM and `.claude_memory/` folders.

New experiment write-ups go in a new section of the lab notebook, with a matching update to the HANDOFF current-state section. **Don't append to `docs/log.md`.** The nested `secreqgen/CLAUDE.md` and its `/log`, `/status`, `/step`, `/phase` commands predate this and still point there.

## Commands

Run these from `coded_project/secreqgen/`. The venv is Python 3.13 (3.14 is unsupported). Always set `PYTHONPATH=src`: the editable install is unreliable on macOS because pip's `.pth` files get the BSD `hidden` flag, and Python skips hidden `.pth` files. Set `TOKENIZERS_PARALLELISM=false` for anything that embeds text.

```bash
./scripts/setup-venv.sh                                    # (re)create .venv; appends PYTHONPATH to activate
PYTHONPATH=src .venv/bin/python -m pytest tests/unit -m "not slow" -q        # fast, no Ollama
PYTHONPATH=src .venv/bin/python -m pytest tests/unit/test_retriever.py::TestSimpleRetrieverRetrieve -q  # one class/test
PYTHONPATH=src .venv/bin/python -m pytest tests/integration -q               # needs Ollama; skips if down
.venv/bin/ruff check src/ && .venv/bin/black src/
PYTHONPATH=src .venv/bin/python -m secreqgen --help        # ingest | generate | evaluate {run,compare-runs,compare,report}
```

Test suite state as of 2026-10-25 (437 passed, 5 failed, plus one collection error):
- `tests/unit/test_cli.py` fails during collection. Root `conftest.py` forces `CliRunner(mix_stderr=False)`, an argument Click removed in 8.2 (installed: 8.3.1). Add `--ignore=tests/unit/test_cli.py` to run the rest.
- The 5 failures are assertions written before the audit. `test_config` expects `similarity_threshold == 0.7`, and four retriever query-builder tests expect the old query text. **Update the tests, never the config: 0.7 is the audit bug.**

## Architecture

Core flow in `src/secreqgen/`: **ingestion → retrieval → generation → evaluation**.

- **Ingestion**: `MarkdownLoader` → `ArchitectureAwareChunker(max_chunking_level=3)` (strips front matter, folds h4+ headings into their h3 parent) → `DocumentEmbedder` (all-mpnet-base-v2) → `SecReqGenVectorStore` (ChromaDB at `data/vectordb`, one collection per `DocumentType`).
- **Retrieval**: `SimpleRetriever` does dense top-k with a cosine threshold, optionally followed by `CrossEncoderReranker` over 30 candidates. When nothing passes the threshold it **silently** returns the 41-char fallback string: no exception, no log line. That is how the audit bug stayed hidden.
- **Generation**: `SecurityRequirementsGenerator` uses `SecurityRequirementsPromptBuilder` (templates from a `prompts_dir`) and `OllamaClient` (which honours `OLLAMA_HOST`). It calls `retriever.format_result_for_prompt()` and parses the output into Pydantic schemas (ASVS category, priority, threat mappings).
- **Evaluation**: `BaselineRunner` runs the zero-shot and RAG generators on the same stories. `EvaluationPipeline` semantic-matches the results against ground truth (match 0.85, partial 0.70) to get P/R/F1. `multi_run.py` repeats N paired runs and computes per-run and per-story Wilcoxon tests and Cohen's d_z.
- `verification/judge.py` is orphaned. The judges actually used are the scripts `judge_content_quality.py` and `rag_ablation_judge.py`.
- Settings come from Pydantic (`config.py`) with the `SECREQGEN_` env prefix and `__` as the nested delimiter. The defaults (e.g. `llama3:8b`) are *not* the experiment models; the scripts pass models explicitly.

**The thesis's winning configuration lives in `scripts/`, not in `src/`.** `scripts/run_cross_family_winning_config.py` is the template. `run_adversarial_probe.py` and `run_idea21_grounded_citation.py` are near-copies of it.
- `Idea19Retriever` duck-types the retriever interface (`retrieve_for_user_story`, `retrieve`, `format_context`, `format_result_for_prompt`, `get_system_context`). It combines CE-reranked doc retrieval with an LLM-driven `grep -rEnI` code agent over `real_test_cases/repos/<project>`. `REPO_DIR_OVERRIDE` maps bitwarden → `bitwarden-server`; without that mapping, code search silently returned nothing.
- Few-shot generation (idea 15) works by monkey-patching `pipeline._runner._baseline_generator.prompt_builder` and `_rag_generator.prompt_builder` to load templates from `data/winning_prompts/` (idea 21 uses `data/winning_prompts_idea21/`).
- Paths are hard-coded absolutes (`THESIS_ROOT`), and the `PROJECTS` dict maps each project to its docs directory. Keycloak's docs are in `extracted_docs_md/keycloak` and bitwarden's in `bitwarden-test-data`.
- `_ingest_project()` calls `vectorstore.clear()` on the shared `data/vectordb` before re-ingesting. **Never run two experiment scripts at once**, because each wipes the other's index.
- Model roles stay in separate families: the code agent and the idea-21 token extractor run on `mistral-small3.2:24b`, or on `qwen3.6:latest` when the generator itself is mistral; the judge is `llama3:8b`.
- Run time: the full 4 models × 5 projects × N=10 matrix takes 16–40 h. For a smoke test, run one model on one project with `--n 2`.

## Data layout

`real_test_cases/<project>/` contains:
- `user_stories.json` (`{project, user_stories: [...]}`, 8 stories)
- `ground_truth.json` (`{project, description, sources, ground_truth}`, 3–4 requirements per story)
- `system_context.yaml` and `docs/`
- outputs in `results_compare_runs_<label>_<model_slug>_n<N>/run_comparison_<ts>/{multi_run_report.json, raw_runs/run_NNN.json}`

Only `*_winning_*` directories (and `mastodon_adversarial/results_compare_runs_{adversarial,idea21}_*`) are post-audit. Every other `results*` directory is pre-audit. The post-audit projects are mastodon, keycloak, bitwarden, gitlab and mattermost; the other project directories are earlier or unused datasets.

Before trusting any new run, check that retrieval actually returned content. Every value printing as 41 means retrieval is broken:

```bash
python3 -c "import json,sys; d=json.load(open(sys.argv[1])); print([len(s['rag_result']['retrieval_context']) for s in d['per_story_results']])" <raw_runs/run_001.json>
```

## Locked experiment parameters

Don't change these without re-justifying them in the lab notebook (source: HANDOFF.md "Configuration locks"):
- Generators: `qwen3:30b-a3b-instruct-2507-q4_K_M`, `qwen3.6:latest`, `gemma4:26b`, `mistral-small3.2:24b`
- Embeddings: `all-mpnet-base-v2`; reranker: `cross-encoder/ms-marco-MiniLM-L-6-v2`
- Retrieval `similarity_threshold`: **0.4**
- F1 matching: `match_threshold` 0.85, `partial_threshold` 0.70

As of 2026-05-25, the installed Ollama build couldn't load `qwen3.6:latest` or `gemma4:26b` (architecture not recognised); `mistral-small3.2:24b` stood in for idea 21. `rg` is a shell function on this machine, not a binary, so scripts shell out to `grep`. Some content-dump scripts write to `/tmp/`, so regenerate their output rather than expecting it to persist.
