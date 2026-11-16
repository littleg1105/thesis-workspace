# Tests and environment: readiness to run (checked Sat 14 Nov 2026)

All paths below are under `/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/secreqgen` unless stated. I changed no file in the workspace. I ran only the commands the task allowed.

## 1. Headline

The state brief is WRONG about the test suite. It says "437 passed, 5 failed, plus one collection error". I measured something else:

| Command | Result |
|---|---|
| `pytest tests/unit -m "not slow" -q --ignore=tests/unit/test_cli.py` | **452 passed, 3 deselected, 2 warnings, 48.73 s** |
| `pytest tests/unit/test_cli.py -q` | **33 passed, 16.92 s** (no collection error) |

So there are 0 failures and 0 errors. The 5 stale tests were already fixed, and the Click guard already exists. Total: 485 passing tests plus 3 slow tests I did not run.

The real problems are elsewhere:

1. **The CLI `--help` crashes.** `PYTHONPATH=src .venv/bin/python -m secreqgen --help` prints a Rich traceback ending in `TypeError: Parameter.make_metavar() missing 1 required positional argument: 'ctx'`. The same crash happens for `ingest --help` and `generate --help`. Cause: Typer 0.15.3 is installed with Click 8.3.1. Typer 0.15.x calls `make_metavar()` the old way. Click 8.2 changed that signature. (The exact Typer fix version is INFERRED: Typer 0.16 or later added Click 8.2 support. Check it before you bump.) A test hides this: `tests/unit/test_cli.py:24-33` (`test_help`) only checks the output `if result.exit_code == 0`, so a crash passes. The thesis demo cannot show `--help` today.
2. **Running `scripts/run_study2.py` on an existing project is destructive** (see section 5).
3. **Lint is not clean:** ruff reports 269 errors on `src/` (section 3).

## 2. Environment facts

| Fact | Value | Evidence |
|---|---|---|
| Python | 3.13.15 | `.venv/bin/python --version` |
| Key packages | click 8.3.1, typer 0.15.3, pytest 8.4.2, chromadb 0.4.24, rich 13.9.4, ruff 0.3.7, black 24.10.0 | `.venv/bin/pip list` |
| Typer pin | `typer = {extras=["all"], version="^0.15.0"}` | `pyproject.toml:11`. Caret on 0.x means "below 0.16", so a plain `pip install -U typer` is blocked by the pin. |
| Ollama | **Server is UP**, version 0.40.11 | `curl localhost:11434/api/version` |
| Ollama models | llama3:8b (4.7 GB), gemma4:26b (16 GB), qwen3.8:27b (18 GB) | `ollama list` |
| Memory | 51,539,607,552 bytes = 48 GiB | `sysctl -n hw.memsize` |
| Disk | 926 GiB total, 48 GiB free, 20 percent used | `df -h /` |
| Git (code repo) | clean for tracked files; latest commit `41c56d0` "Study 2 complete" | `git status --short`, `git log` |
| Git (root repo) | Study 2 results are tracked, e.g. `real_test_cases/study2/mastodon/results/qwen3_8_27b/manifest.json` | `git ls-files` |
| Pytest config | only `[tool.pytest.ini_options] pythonpath=["src"]`, no marker registered | `pyproject.toml:55-56` |

Models needed for a smoke run are all present: qwen3.8:27b and gemma4:26b (generator plus cross-family agent), llama3:8b (judge).

## 3. Lint state

`.venv/bin/ruff check src/` ends with "Found 269 errors. 110 fixable with --fix." Statistics:

| Count | Code | Meaning |
|---|---|---|
| 141 | E501 | line too long (more than 88) |
| 84 | UP007 | use `X | Y` |
| 10 | E402 | import not at top |
| 9 | I001 | unsorted imports |
| 7 | F401 | unused import |
| 5 | F541 | f-string without placeholder |
| 4 | F841 | unused variable |
| 4+3+1 | UP035/UP038/UP037 | style |
| **1** | **F821** | **Undefined name `CrossEncoderReranker`** (the only possible real bug) |

Most are style. One file, `src/secreqgen/verification/judge.py`, is the orphaned judge and makes many of them. F821 is probably a forward-reference annotation in `src/secreqgen/retrieval/retriever.py` that is imported under `TYPE_CHECKING` or as a string. I did not locate the line (INFERRED). Run `ruff check src/ --select F821` to see it. Ruff also warns that top-level settings in `pyproject.toml` are deprecated (use `lint.select`). Lint does not block the thesis. Fix F821 only, then state the lint count in the thesis honestly or run `ruff --fix` for the 110 safe fixes.

## 4. Failures, collection error, and root causes

There are none to fix. For the record:

- **Collection error in `tests/unit/test_cli.py`: not present.** `conftest.py:87` guards the shim with `if "mix_stderr" in inspect.signature(CliRunner.__init__).parameters`. On Click 8.3.1 the guard is false, so the argument is never passed. The brief's description (conftest forces `mix_stderr=False`) describes an older conftest. The fix is already in place.
- **Five stale tests: not present.** `tests/unit/test_config.py:57-62` now asserts `similarity_threshold == 0.4` and `< 0.45`. The retriever query-builder tests pass.

### Real defects found (diff sketches, not applied)

**D1. CLI help crash (code or dependency wrong, test too weak).**

```diff
--- pyproject.toml
-typer = {extras = ["all"], version = "^0.15.0"}
+typer = {extras = ["all"], version = ">=0.16,<0.20"}   # verify the exact fixed version first
```
Then `pip install -U typer` in `.venv`. Fallback: pin `click = "<8.2"` instead. Both are INFERRED to work; test after the change with `PYTHONPATH=src .venv/bin/python -m secreqgen --help; echo $?` (expect exit 0). Also tighten the test:

```diff
--- tests/unit/test_cli.py  (test_help, lines 24-33)
     result = runner.invoke(app, ["--help"])
-    if result.exit_code == 0:
-        assert "SecReqGen" in result.stdout or "secreqgen" in result.stdout.lower()
+    assert result.exit_code == 0, result.output
+    assert "secreqgen" in result.stdout.lower()
```
Expect this new assertion to FAIL before the dependency fix, which proves the test now catches the crash.

**D2. Latent trap: the `SimpleRetriever` constructor default is still 0.7.** `src/secreqgen/retrieval/retriever.py:108` (`similarity_threshold: float = 0.7`). `tests/unit/test_retriever.py:59` asserts `== 0.7`. Any script that builds `SimpleRetriever(vs, embedder)` without passing the config value brings back the audit bug silently. The config is correct (0.4, `config.py:101`). Fix the default and the test together:

```diff
--- src/secreqgen/retrieval/retriever.py:108
-        similarity_threshold: float = 0.7,
+        similarity_threshold: float = 0.4,
--- tests/unit/test_retriever.py:59
-        assert retriever.similarity_threshold == 0.7
+        assert retriever.similarity_threshold == 0.4
```
Caution: this changes a default in `src/`. The locked parameters say the experiment threshold is 0.4 and the scripts pass it explicitly (`run_study2.py:300`), so no past result changes. The author should approve it. A code change after the Study 2 freeze should be logged in the lab notebook.

**D3. Unregistered `slow` marker** (2 warnings in the run). Add to `pyproject.toml`:
```diff
 [tool.pytest.ini_options]
 pythonpath = ["src"]
+markers = ["slow: needs real models or Ollama", "integration: needs a running Ollama"]
```

## 5. What `scripts/run_study2.py --dry-run` does

Read at `scripts/run_study2.py:209-266` and `407-445`.

- It loads the stories (`load_stories`).
- It skips the embedder, vector store and ingestion (`main`, line 428: ingestion runs only `if not args.dry_run`).
- It does NOT call any model. The `if dry_run:` block (line 261) prints a zero-shot prompt token estimate per story and returns before any client is built.
- **It DOES write files.** Before that block, `run_cell` creates the output directory, calls `build_corpus(docs_dir)`, calls Ollama's HTTP endpoints for version and digests (`ollama_version`, `ollama_digests`), and overwrites `manifest.json` (line ~258). It also rewrites `corpus_D.txt` when arm D is in the list. On the finished project directories (for example `real_test_cases/study2/mastodon/results/qwen3_8_27b/`) this overwrites the frozen manifest (which has `finished_at`, the host and the start time). The files are tracked in the root git repo, so `git diff` shows the change and `git checkout -- <file>` would restore it (do not run it without asking: the root repo has uncommitted work).
- A real run is also unsafe on the existing cells. It resumes from `records.jsonl` (lines 321-328): `(story, arm, run)` records that already exist are skipped, so a smoke on a finished story generates nothing. Using `--n 4` would append a fourth run to the real `records.jsonl` and contaminate the N=3 data. Any run with arms B or C also calls `_ingest_project`, which clears the shared `data/vectordb` (CLAUDE.md warning) and rewrites `retrieval_frozen.json`.

**Safe approach.** There is no `--out-dir` option (the path is hard-coded at `run_study2.py:77-80` and `206`). Add one before any smoke:

```diff
--- scripts/run_study2.py
-STUDY2 = REAL_TEST_CASES / "study2"
+STUDY2 = REAL_TEST_CASES / "study2"            # stories.json is read from here
+RESULTS_ROOT = STUDY2                           # overridden by --results-root
 ...
-    out_dir = STUDY2 / project / "results" / _slug(model)
+    out_dir = RESULTS_ROOT / project / "results" / _slug(model)
 ...
+    ap.add_argument("--results-root", type=Path, default=None, help="write outputs here (smoke tests)")
+    if args.results_root: globals()["RESULTS_ROOT"] = args.results_root
```
(`dataset_sha256` at line ~236 reads `STUDY2 / project / "stories.json"`, which stays correct.)

**Exact smoke command (after the patch), one story, one model, arm A only (no ingestion, no vector store touch):**

```bash
cd "/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/secreqgen"
TOKENIZERS_PARALLELISM=false PYTHONPATH=src .venv/bin/python scripts/run_study2.py \
  --project mastodon --models qwen3.8:27b --stories MT-ADV-001 --arms A --n 1 \
  --results-root /private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/smoke
```
Expected duration: about 64 s generation (arm A per story, from the brief) plus roughly 30 to 90 s model load, so 2 to 3 minutes. The brief gives arm times of A 64 s, B 70 s, C 77 s, D 397 s. A fuller smoke with arms ABC adds ingestion of the Mastodon docs, the code-search agent on gemma4:26b and a reranker load: expect 5 to 10 minutes (INFERRED). It wipes `data/vectordb` and rebuilds it, so run it only when nothing else runs. Success check: the log prints `retrieval MT-ADV-001: N chunks, M chars` with no `!! 41-char fallback` flag (line 321), and `records.jsonl` has one record with `error: null` and `n_requirements > 0`. Do NOT run the smoke against the real `results/` directory.

## 6. Does a regression test exist for the audit bug?

Partly. Evidence:

- `tests/unit/test_retriever.py:496-620` (`TestRetrievalThresholdRegression::test_relevant_query_does_not_whiff`) builds a 4-chunk corpus with the real embedder, retrieves, and asserts the fallback string is absent. It is the right test, but it is marked `@pytest.mark.slow`, so the documented fast command (`-m "not slow"`) skips it. It is one of the 3 deselected tests. I did not run it (rule). It loads the 420 MB mpnet model, so it is likely 30 to 60 s.
- `tests/unit/test_retriever.py:507-535` (`TestSimilarityFormula`) pins the distance-to-cosine formula. It runs in the fast suite.
- `tests/unit/test_config.py:57-62` pins the config default at 0.4. This fast test would fail if someone set 0.7 again in the config.
- Gap 1: the constructor default (0.7, D2 above) is not pinned to the config, so a script that forgets to pass the threshold goes undetected.
- Gap 2: nothing checks real experiment output. Only `run_study2.py:321` prints a `!! 41-char fallback` flag. It only prints, it does not stop the run. The per-run check in CLAUDE.md is a manual one-liner.

**Specification for the missing tests (fast, no model needed):**

1. `test_retriever_default_threshold_matches_config`: `inspect.signature(SimpleRetriever.__init__).parameters["similarity_threshold"].default == SecReqGenConfig().retrieval.similarity_threshold`.
2. `test_whiff_detector_raises` (after adding a helper `assert_retrieval_not_empty(context)` to `src/secreqgen/retrieval/retriever.py` that raises `RetrievalError` when `len(context) <= 41` or the context starts with the fallback string). Test with the fallback string (must raise) and with real text (must pass).
3. `test_frozen_retrieval_not_all_fallback` (data test, no model): for each `real_test_cases/study2/<project>/results/<model>/retrieval_frozen.json`, assert at least 90 percent of stories have `context_chars > 200`, and none equal 41. This turns the CLAUDE.md one-liner into a test and guards the evidence the thesis cites.
4. Move the slow test into the "must pass before handover" list (section 8) and run it once with `pytest -m slow tests/unit/test_retriever.py`.
5. Call the helper from `run_study2.py` and `run_cross_family_winning_config.py` so a fully empty retrieval stops the run.

## 7. Integration tests

`ls tests/integration` shows `test_llm_client_integration.py` only (one file).

How it skips when Ollama is down (read, not run): `pytestmark = [pytest.mark.slow, pytest.mark.integration]` at lines 14-17. A fixture `skip_if_ollama_unavailable` (lines 31-35) calls `ollama_client.check_health()` and calls `pytest.skip(...)` if it returns false. Each test that makes a real call lists the fixture. Tests that need no server (for example line 174, `assert client.check_health() is False` against a bad URL) do not. The test client uses `model_name="llama3:8b"` and `max_tokens=256`. That model is installed and Ollama is up now, so these tests can run today with `PYTHONPATH=src .venv/bin/python -m pytest tests/integration -q`. They do generate text with llama3:8b, which is why I did not run them. Expected: under 2 minutes (INFERRED). The default `-m "not slow"` command deselects them, so they were not in the 452 count.

## 8. Definition of "successful tests" for this thesis

Before handover, show these checks pass. Capture the raw output into `thesis/evidence/` (the folder does not exist yet) and cite it in Chapter 5 (implementation and validation) as a table.

| # | Check | Command | Pass rule |
|---|---|---|---|
| T1 | Fast unit suite | `pytest tests/unit -m "not slow" -q` (no `--ignore` once D1 is fixed) | 0 failed, 0 errors. Currently 452 plus 33 pass. |
| T2 | Retrieval regression (the audit bug) | `pytest -m slow tests/unit/test_retriever.py::TestRetrievalThresholdRegression` | passes: no fallback string on a relevant query |
| T3 | Config and default lock | the tests from section 6 items 1 to 2 | threshold 0.4 everywhere |
| T4 | Integration with real Ollama | `pytest tests/integration -q` | all pass, 0 skipped (skips mean Ollama was down) |
| T5 | CLI starts | `python -m secreqgen --help; echo $?` | exit 0 |
| T6 | End-to-end smoke | the section 5 command (then arms ABC once, in the smoke directory) | record with `error: null`, no 41-char flag |
| T7 | Frozen evidence sanity | the data test (section 6 item 3), plus the CLAUDE.md one-liner on one raw run | retrieval contexts are real text |
| T8 | Reproducibility of the analysis | `scripts/analyze_study2.py` on the committed records reproduces the §15 headline numbers (B minus A positive in all 6 cells) | numbers match lab notebook §15 |
| T9 | Lint | `ruff check src/ --select F821,F401,F841` | 0 (full style cleanup is optional) |

Evidence table for Chapter 5: columns Check, Command, Date, Result (for example "485 passed in 66 s"), Commit hash. Add the Python, Ollama and package versions from section 2 as an "environment" table. State openly what the tests do NOT prove: they prove the plumbing works (retrieval returns content, the parsers parse, the statistics code is correct). They do not prove the scientific claim. The claim rests on Study 2 records, the pre-registration (§14) and the blinded human review, which has not happened.

## 9. Risks

1. Running `run_study2.py` (even `--dry-run`) on a finished project overwrites `manifest.json`. A non-dry run can append to or wipe the frozen evidence. Add `--results-root` first.
2. Any ingestion (arms B or C, or the cross-family runner) clears the shared `data/vectordb`. Never run two drivers at once.
3. The brief is stale on test state. Planning the week around "fix 5 failing tests" wastes about 3 hours. The real task is the CLI dependency fix.
4. `test_help` hides a crash. A live demo that types `secreqgen --help` will show a traceback today.
5. The 0.7 constructor default (D2) can silently reproduce the audit bug in any new script.
6. Scripts hard-code `THESIS_ROOT` absolute paths. This breaks if the repository is moved or a grader runs it elsewhere. Say so in the README or fix with an environment variable.
7. The root workspace repo has no remote (brief). A disk failure loses everything, including Study 2 outputs. This is outside my area but it dominates every other risk. Make a second copy before touching `run_study2.py`.
8. Do not bump Typer or Click and then run the full suite without a pip freeze backup. Typer 0.15.3 may be relied on by tests (INFERRED). Save `pip freeze > requirements-before.txt` first.

## 10. Tasks (ordered)

See the structured output for hours and owners. Order: backup, save pip freeze, fix Typer pin and tighten `test_help`, register markers, fix D2, add the three new fast tests plus the helper, add `--results-root`, run T2, run T4, run smoke A then ABC in the scratch directory, run T8, capture evidence, F821 lint cleanup, write the Chapter 5 table.
