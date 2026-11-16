The outside-product test is built as new files only. The last pytest run passed (619, the 592 old tests plus 27 new). The dry run of xproject_retrieve.py passed every check. I did not run xproject_retrieve.py or xproject_run.py for real. I made no network or Ollama call and read no key. I did not read or print any hold-out data, and no hold-out text appeared in any test message.

## 1. New files, all under /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/secreqgen/

**scripts/tuning_lib/xproject.py (shared code)**
- `XPROJECT_ROOT` is `TUNING_ROOT/"_xproject"`.
- `ALLOWED_PRODUCTS` holds only mattermost. It has `XProduct(name, docs_dir, repo_dir)`, plus `product()` and `check_product_folders()`.
- `lab_story_ids()` reads the dev and hold-out ids from `splits.json`. It reads ids only.
- `load_xstories(project)` returns the 8 stories as the lab's `Story` objects. `Story.prompt_text()` is the same as the lab's. A lab story id raises `XProjectError`.
- `read_xfrozen(project, model, story_id, xroot)` checks the entry keys, refuses the 41-character fallback text, checks the hash, and runs `split_context` with at least one documentation passage required.
- `XProjectBuilder` is a subclass of `PromptBuilder`. It overrides only `stories()` and `stored_block()`. `build()` is the lab code unchanged. `verify_v0_old()` raises an error because no stored prompt exists.
- `vectordb_guard()` and `check_persist_dir(path)` allow only `tuning/` and refuse `secreqgen/data/`. Symbolic links are followed.
- `persist_dir_of(project)` gives `XPROJECT_ROOT/<project>/vectordb`.
- `write_evidence_files(project)` writes one file per story to `tuning/_judging/evidence_x/<id>.md` through the lab write guard. Content is exactly the format you gave.

**scripts/xproject_retrieve.py (search step)**
- It has `--project`, `--models` (default "qwen3.8:27b,gemma4:26b") and `--dry-run`.
- `CROSS_FAMILY` is copied from `run_study2.py`.
- `set_offline_env()` is called in `main()` before any embedding import. Nothing happens on import.
- `hashseed_ok()` checks that PYTHONHASHSEED is "0" and that `sys.flags.hash_randomization` is 0. Without it a real run is FAIL and a dry run is WARN.
- `run_checks()` does these checks:
  - hash seed;
  - docs folder equals `PROJECTS["mattermost"][1]` of the old script;
  - stories;
  - `SecReqGenConfig` threshold is 0.4 (FAIL otherwise);
  - persist-directory guard;
  - hash lists before;
  - other experiment processes (the lab list plus our two scripts);
  - no existing frozen file or manifest.
- `real_run()` follows your steps. It calls the guard before any vector-store object exists. It uses one new store for all models, and `_ingest_project` stops if no chunk is ingested. Per model it builds `SimpleRetriever` with `CrossEncoderReranker` over 30 candidates, `Idea19Retriever` and the agent `OllamaClient`.
- It writes `retrieval_frozen.json` with the same entry keys as `run_study2.py`, plus `manifest.json`, in each model folder. `_write_new()` never overwrites. It prints per story and model the documentation passages, code hits and characters, with a fallback warning, then checks the hash lists again.

**scripts/xproject_run.py (generations)**
- Arguments are as you listed. `--models` defaults to "both".
- `plan_x_jobs()` has the same loop, shuffle and `LabJob` type as `plan_lab_jobs`.
- `outside_product_records()` is a context manager (see section 2).
- `preflight_x()` prints `[PASS]`/`[FAIL]` lines for these checks:
  - run folder;
  - hash lists before;
  - other processes and lock;
  - prompt versions (the lab's `check_generality`, now run against the mattermost stories);
  - frozen passages;
  - request bodies (privacy guard);
  - prompt size;
  - model pins;
  - cost estimate.
- `main()` is for the dry run, the real run and `--resume`. At the end it writes `manifest.json` and `report.md` (per version and model: good answers of planned, failed attempts, requirements per answer, cost; no name measures).

**tests/unit/test_tuning_xproject.py** has 27 tests covering the cases you listed. Everything uses temporary folders, and the runs use a fake client.

**scripts/tuning_lib/DESIGN_XPROJECT.md** is the one-page note.

## 2. What I reused and what I wrote

**Reused by import (not copied):**
- From `tuning_lib`:
  - `PromptBuilder.build`, `Story`, `load_version`, `apply_passage_changes` and `check_generality`;
  - `split_context` and `doc_passages`;
  - the write guard functions, `find_other_experiment_processes`, `OTHER_SCRIPT_NAMES` and `LOCK_NAME`;
  - `build_request_body`, `HOSTED_MODELS` and `load_api_key`;
  - the record validation, `key_states` and `read_jsonl` of `records.py`.
- From `run_tuning.py`:
  - `run_job`, `execute_detailed` and `RunLock`, so workers, retries, cost and time caps, resume and the parser come from the lab;
  - `lab_estimate_cost`, `_print_lab_dry_run`, `build_lab_manifest`, `write_manifest`, `_lab_resume_mismatches`, `_hash_summary` and `git_info`;
  - `Check`, `print_checks`, `check_all_hash_lists`, `list_processes`, `Selection` and `LabJob`.

**Written new, and why:**
- `plan_x_jobs`: `plan_lab_jobs` needs stored Study 2b prompts and `verify_v0_old`, so it cannot take my builder. Each job carries a synthetic `StoredPrompt` for its source fields and the cost estimate.
- `preflight_x`: `preflight_lab` prints a hard-coded "v0_old rebuild PASS" and uses the hold-out log, which would be wrong here.
- The finish step and `report.md`: the lab's `_finalize` calls the lab report, which needs fact sheets.
- `outside_product_records()` patches `rt.run_job` only inside its block. The lab hard-codes `source_study="study2b"` and a prompt-check text that says "equal to the stored prompt". The patch changes only `source_study`, `arm_description` and `prompt_check`. A test checks it is restored, also after an error.
- The `xproject_retrieve` checks and run step, and the cost-estimate constants.

## 3. Test result and dry run

Last line of the lab test run: `619 passed, 550 deselected in 24.44s`. No lab test failed.

`git status --short | grep -v '^??'` printed nothing. Note that `scripts/run_tuning.py` and `scripts/tuning_lib/` show as untracked in this repo, so that check is true by construction. I did not touch any existing file.

Dry run output of xproject_retrieve.py:
```
[PASS] PYTHONHASHSEED: fixed to 0
[PASS] product: mattermost: 45 Markdown files, repository folder exists
[PASS] stories: 8 stories, none is a story of the lab
[PASS] config: similarity_threshold 0.4, top_k 5, rerank_candidates 30
[PASS] vector store folder: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/tuning/_xproject/mattermost/vectordb
[PASS] hash lists (before): study2: 38 listed, study2b: 18 listed, vectordb: 764 listed
[PASS] other processes: no other experiment process
[PASS] frozen files: no frozen file and no manifest exist yet
[PASS] models: qwen3.8:27b (agent gemma4:26b), gemma4:26b (agent qwen3.8:27b)
dry run: 8 stories x 2 models; no model load, no Ollama call, no write
  qwen3.8:27b: agent gemma4:26b, output .../tuning/_xproject/mattermost/qwen3_8_27b/retrieval_frozen.json
  gemma4:26b: agent qwen3.8:27b, output .../tuning/_xproject/mattermost/gemma4_26b/retrieval_frozen.json
```

Also, `xproject_run.py --dry-run` on mattermost now prints `[FAIL] plan: ... frozen file not readable` and exits 2. That is correct until the search has run.

## 4. Commands for the main session

Run from `/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/secreqgen`. Never run two experiment scripts at once.

Real search (Ollama must be up and both models loadable). The `PYTHONPATH` is not set in the dry-run style because PYTHONDONTWRITEBYTECODE is optional here:
```
PYTHONHASHSEED=0 TOKENIZERS_PARALLELISM=false PYTHONPATH=src:scripts .venv/bin/python scripts/xproject_retrieve.py --project mattermost
```

Evidence files:
```
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts .venv/bin/python -c "from tuning_lib.xproject import write_evidence_files; print(*write_evidence_files('mattermost'), sep='\n')"
```

Dry run of the generations (after the search):
```
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts .venv/bin/python scripts/xproject_run.py --project mattermost --run-name x1_mattermost --versions v0_old,v3_pn_render_fact_hits --repeats 3 --dry-run
```

Real run: the same command without `--dry-run`. The default `--max-cost-usd` is 1.00 and `--workers` is 6.

## 5. Open points and differences from the lab

- **Cost estimate:** it uses a fixed 2100 answer tokens per generation (the anchor figure of 252k tokens / 120 answers) and no Study 2b figures. Treat it as rough.
- **Record fields:** all fields are filled and each record passes the lab's `validate_record`. Three values differ:
  - `source_study` is "xproject".
  - `source_file` is the frozen file, relative to real_test_cases.
  - `source_line` is 1, as a placeholder.
- **Record patch:** the `run_job` patch is a module-level swap of `rt.run_job`, which is a small hack. It is safe because the run is single-process and the patch is restored.
- **Process check:** the lab's own `OTHER_SCRIPT_NAMES` does not know my two scripts. Mine check for them, but `run_tuning.py` will not see them.
- **Documentation folder:** the allow-list hard-codes `RTC/"mattermost"/"docs"`. `xproject_retrieve` checks at run time that it equals `PROJECTS["mattermost"][1]` of the old script. `xproject.py` does not import that heavy script.
- **Old-code import:** `xproject_retrieve.py` imports `run_cross_family_winning_config` for `Idea19Retriever`. The dry run imports that module and `SecReqGenConfig`, but loads no model.
- **Manifest layout:** the search manifest is one per model folder, beside its frozen file, and it also lists both models.
- **Not run or tested for real:**
  - the real search, because the vector store, Ollama and the embedder are not exercised;
  - the `Idea19Retriever` code agent on mattermost;
  - the Ollama version lookup.
- **Hash-list wording:** the test suite shows 619 tests, but one fixture in my test file sets the hash lists to a fake "ok" value.
- **Real-run checks:** only the dry run was done on real data. The real-run path (key reading, `OpenRouterClient`) is covered only through the fake client.