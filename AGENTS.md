# Repository Guidelines

## Project Structure & Module Organization

This thesis workspace contains SecReqGen, a Python CLI comparing RAG-based and zero-shot security requirement generation.

- `coded_project/secreqgen/` is a separate Git repository. Application code lives in `src/secreqgen/`, organized into ingestion, retrieval, generation, evaluation, verification, and output modules. Its `tests/`, `scripts/`, `configs/`, and `docs/` contain tests, experiment drivers, configuration templates, and research documentation.
- `coded_project/real_test_cases/<project>/` holds `user_stories.json`, `ground_truth.json`, `system_context.yaml`, source documentation, and experiment results. `repos/` contains upstream checkouts.
- `0 - */` and `1 - Plan/` hold university paperwork, templates, and proposals; `notebookLM_knowledge_base/` contains research reference material.

## Build, Test, and Development Commands

Use Python 3.11–3.13 and Poetry. Run these commands from `coded_project/secreqgen/`:

```bash
poetry install                         # Install application and development dependencies
poetry build                           # Build wheel and source distribution
poetry run secreqgen --help             # Explore CLI commands
poetry run pytest tests/ -m "not slow"   # Run tests excluding slow integration cases
poetry run pytest .council/specs/ -v     # Run multi-run evaluation specifications
poetry run black src/ tests/            # Format Python
poetry run ruff check src/ tests/       # Lint Python
poetry run mypy src/                    # Check types
```

## Coding Style & Naming Conventions

Use four-space indentation, 88-character lines, and type annotations for functions. Follow Black formatting and Ruff rules in `pyproject.toml`. Use `snake_case` for modules/functions, `PascalCase` for classes, and `UPPER_SNAKE_CASE` for constants. Keep new functionality within the relevant pipeline module.

## Testing Guidelines

Use pytest with `test_*.py` files and `test_*` functions. Place focused tests in `tests/unit/` and service-dependent tests in `tests/integration/`; reuse `tests/conftest.py` fixtures. Ollama integration tests require a running server and `llama3:8b`; run them with `poetry run pytest tests/integration/ -v`. pytest-cov is available, but no minimum coverage threshold is configured. Add regression tests for behavior changes.

## Commit & Pull Request Guidelines

The workspace history contains only `initial commit`; SecReqGen uses scoped messages such as `feat(g4): add MultiRunReport`. Follow `type(scope): summary` for application changes and keep commits focused. Commit within the appropriate repository; update parent Git references deliberately. PRs should explain purpose, affected datasets/configuration, validation commands, and linked issues when applicable. Record application decisions in `coded_project/secreqgen/docs/log.md`.

## Research Data & Configuration

Preserve existing experiment outputs; record model, prompts, thresholds, and run counts for new results. Configure runtime settings through `SECREQGEN_*` environment variables. Keep credentials, virtual environments, and generated vector databases out of commits.
