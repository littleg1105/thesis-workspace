REVIEW OF THE OUTSIDE-PRODUCT FILES (read in full: xproject.py, xproject_retrieve.py, xproject_run.py, the test file, plus the guard, run_tuning run_job/execute_detailed, Study 2 run_cell and the Idea19 code). I changed no workspace file. My throwaway files are only in /private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/build_lab/review_xproject/ (g.py, test_rev.py, tt/). No hold-out text was shown. No key was read. No Ollama or network call. No existing test failed, so no failure message was shown.

FINDINGS (most serious first). I found no blocker and no major issue.

1. MINOR. --resume accepts a frozen file that changed after the run started.
- What happens: I ran 8 jobs, replaced retrieval_frozen.json with a different block, then ran --resume with the same arguments. It exited 0 and ran the rest of the jobs with the new block. Old and new records then sit in one run folder with different doc_context_sha256.
- Cause: x_input_hashes() stores frozen_sha256 in the manifest, but preflight_x (c_folder) calls rt._lab_resume_mismatches, which does not compare the stored input hashes with the current ones.
- Place: scripts/xproject_run.py, preflight_x c_folder and x_input_hashes.
- Why it matters little: only a hand edit can change a frozen file, because the search script never overwrites.
- Fix idea: compare manifest["inputs"]["frozen_sha256"] with the current hashes on --resume.

2. MINOR. The search step can leave a half result. Cleanup by hand is then needed.
- real_run writes model 1 (frozen file and manifest), then searches model 2. If model 2 fails (Ollama down, agent error), model 1 stays on disk.
- A second start is refused by existing_frozen (c_frozen), and the leftover tuning/_xproject/mattermost/vectordb stays too. Registered data is not touched.
- _write_new does "if path.exists()" and then a write that ends with os.replace. That is a check-then-write race, not a guard. It is fine for a single process, and the process check runs first.
- Place: scripts/xproject_retrieve.py, _write_new and real_run.
- Suggestion: search all models first, then write all files.

3. MINOR. The offline switch is a difference from Study 2.
- set_offline_env() sets HF_HUB_OFFLINE=1 and TRANSFORMERS_OFFLINE=1. run_study2.py and run_cross_family_winning_config.py set no environment variable (grep found no "environ" in either).
- If the all-mpnet-base-v2 or the MiniLM cross-encoder is not in the local cache, the real search fails before it writes. This is not a data risk. The retrieval is the same if the models are cached.
- Place: scripts/xproject_retrieve.py, OFFLINE_ENV.

4. MINOR. The process check does not see a run in progress under a different command shape.
- Both new scripts add their own names to the list, but OTHER_SCRIPT_NAMES in guard.py does not know them, so run_tuning.py will not see xproject_*.py. The report of the builder says this already.
- My dry run said "no other experiment process" even though you told me a paid lab run is active. Either that run has ended, or it is not started as "python ... run_tuning.py". _script_of returns None for "python -m" and "python -c".
- Look at this before the real search, because the search clears its own store and loads big models.
- Place: tuning_lib/guard.py, _script_of and find_other_experiment_processes.

5. MINOR. The generality check is weaker for mattermost.
- load_xstories sets identifiers=(), so check_generality (the _Scanner) has no fact-sheet names for this product. It still scans PRODUCT_WORDS (mattermost is in the list), story ids and 5-word phrases of the 8 stories. A name of the product that is not in those lists is not caught.
- Place: tuning_lib/xproject.py, load_xstories.

6. MINOR. The evidence files have absolute paths.
- evidence_text writes the absolute docs folder and repo folder, which contain "/Users/georgeg/...". If a hosted judge reads these files, the privacy guard of the lab (which refuses /Users/ in requests) would not cover it, because it is not a request body.
- write_evidence_files uses guarded_write_text, which overwrites an existing file. The content is deterministic. Folder: tuning/_judging/evidence_x/<id>.md. It does not exist yet.
- Content matches the format: story, acceptance criteria, system description in a yaml block, note.

7. MINOR. Small points on records and the cost.
- Records: source_study "xproject", source_file is the frozen file, source_line is a fixed 1 (placeholder). The patch of rt.run_job changes the record after run_job made it. append_record then validates it again (validate_record and the privacy guard), so it is checked.
- Cost: the estimate uses a fixed 2100 answer tokens, and the real cost may differ. The caps stop new jobs only. Jobs in flight finish, so the overshoot is up to "workers" jobs (the lab does the same). In my test, cap 0.35 with 1 worker stopped at 0.40.
- Cost so far in a run folder is counted again on --resume (checked).

8. INFO. The test of byte-for-byte prompts is real, but partly by construction.
- XProjectBuilder inherits build() from PromptBuilder. The test compares PromptBuilder fed the same stories and block (Study 2 and 2b layout) with XProjectBuilder for v0_old and v1 (system, user, user_non_doc, hash, passage counts), so it really tests the two overridden sources. Reading the code confirms that build() is not overridden.

CHECKS BY POINT
1. Registered data (most important): safe.
- The persist directory is not an input. It is fixed in code: persist_dir_of(project) = tuning/_xproject/<project>/vectordb. There is no CLI option for it.
- real_run calls check_persist_dir(...) before DocumentEmbedder, before SecReqGenVectorStore and before _ingest_project (which calls vectorstore.clear()).
- real_run never reads cfg.vectorstore.persist_directory. Only cfg.vectorstore.collection_prefix, embedding and retrieval values are used. I set SECREQGEN_VECTORSTORE__PERSIST_DIRECTORY to the registered path. SecReqGenConfig() then gives data/vectordb, and nothing in the new code uses that value.
- The Idea19Retriever code and the SimpleRetriever do not touch a vector-store path (grep on the old script: VECTORDB is only a constant, and persist_directory is only used in run_cell).
- My own guard cases:
  - data/vectordb: refused (rule 3).
  - tuning/../secreqgen/data/vectordb: refused (rule 5).
  - tuning/_xproject/../../../secreqgen/data/vectordb: refused (rule 3).
  - upper-case path of data: refused.
  - relative path: refused (rule 1).
  - a "study2" folder below tuning: refused (rule 4).
  - repos: refused.
  - a symbolic link below a custom tuning root that points to data/: refused (the link is followed).
  - tuning/_xproject/mattermost/vectordb: allowed.
  - Not refused by the guard: tuning/ itself, tuning/h1_holdout/..., tuning/private/.... They are not reachable, because the path is fixed.
- The code search runs grep -rEnI on repos/mattermost, read only. The agent only writes the patterns.
- Hash lists of study2, study2b and vectordb are checked before and after the real run.

2. No overwrite.
- Frozen file and manifest: the real run is refused by c_frozen when one exists, and _write_new refuses an existing path. Both writes go through guarded_mkdir and guarded_write_text with DEFAULT_GUARD.
- Records: the run folder must not exist unless --resume. Records are only appended (guarded_append_line). I checked that the old bytes stay a prefix after --resume.
- Run lock: RunLock is used. The manifest is rewritten on resume, as in the lab.

3. Same request as the lab.
- run_job, execute_detailed, RunLock, build_request_body, HOSTED_MODELS, load_api_key and OpenRouterClient come from run_tuning and tuning_lib, so body, pins, sampling, provider rules, headers, privacy guard and retries are identical by construction.
- The key is read only after all checks pass and not in --dry-run, in the same way as the lab (lambda pin: OpenRouterClient(pin, key)). It is not printed or stored by the new code. Error text goes through rt._cut.
- Differences: (a) the lab's gates for hold-out and --final-check are absent, and holdout_used=[] is set; (b) the source_study, arm_description and prompt_check fields (see 7); (c) preflight_x has its own checks; (d) the cost estimate is rough.
- Confirmed pins in this workspace: qwen3.8:27b deepinfra/bf16 and gemma4:26b parasail/bf16.

4. Same search as Study 2.
- Same: the embedder (model_name and device from cfg), _ingest_project (the same function), SimpleRetriever(top_k, similarity_threshold from cfg, CrossEncoderReranker(), rerank_candidates=30), Idea19Retriever(doc_retriever, agent_llm, project), agent OllamaClient (temperature 0.1, max_tokens 400, timeout 600, num_ctx 16384, structured_output False), CROSS_FAMILY (identical mapping), and the same keys in the frozen entry (query_text, n_chunks, n_code_chunks_guess, above_threshold, retrieval_ms, context_chars, context_sha256, context).
- Differences: (a) one new store and one ingest for both models (Study 2 ingests per cell, same result); (b) the agent gets base_url=cfg.llm.base_url explicitly (the default is the same); (c) the story is a UserStory built from user_stories.json, not from study2 stories.json (that file does not exist for mattermost); (d) no extractor or arm C or D; (e) the offline env (finding 3); (f) a stricter fallback test (41 characters or fewer, plus split_context); (g) a hash-seed check.

5. See finding 8.

6. Records and judging.
- I ran the builder's fake-run test: the records have exactly the REQUIRED_RECORD_FIELDS, validate_record passes, and judging.build_batches works (16 items). I also ran my own extra fake runs (below). judging.py only requires step=="lab", error None, project, story_id, requirements and the key fields.

7. Checks, caps, --resume (my tests, all passed):
- Cost cap: it stops with "cost cap reached", exit 3.
- A re-run of the same run name without --resume: refused. Resume with other versions: refused with a manifest mismatch.
- Resume with a higher cap: complete, 16 ok, earlier spend counted, no old record changed.
- The time cap and the failed-in-a-row limit come from the lab code and I did not test them again.
- One story block missing in the frozen file: "[FAIL] plan: XProjectError: no frozen block for story 'XP-002'", exit 2, nothing written. A missing file gives the same refusal.
- Frozen file changed before resume: finding 1.

8. See finding 6.

9. COMMANDS.
- pytest -k tuning: 619 passed, 550 deselected in 23.25 s.
- xproject_retrieve.py --project mattermost --dry-run (with PYTHONHASHSEED=0): every check [PASS] (hash seed, product 45 Markdown files, 8 stories, threshold 0.4/top_k 5/30 candidates, vector store folder tuning/_xproject/mattermost/vectordb, hash lists study2 38, study2b 18, vectordb 764, no other process, no frozen file, models). Exit 0, no write.
- xproject_run.py --project mattermost --run-name zz_review --versions v0_old --dry-run: "[FAIL] plan: ... frozen file not readable (FileNotFoundError)". This is correct before the search. I never ran any other new script without --dry-run.
- git status --short | grep -v '^??': printed nothing. Caution: scripts/run_tuning.py and scripts/tuning_lib/ are untracked, so this check proves nothing about them.
- /bin/ls of tuning/: _judging, anchor1, h1_holdout, holdout_use_log.jsonl, r0_baseline, r1_options, r2_designs, r3_confirm, r4_screen, r5_confirm, r6_shorter, smoke1. There is no _xproject folder, so the dry runs made no new folder. I did not open h1_holdout.

VERDICTS
- Is it safe for the registered data to run the search step: YES. The store folder is fixed in code and checked before any vector-store object, ingest or clear. Env var, symbolic link, relative path and ".." cases are all refused or not used. Nothing reads cfg.vectorstore.persist_directory. Check finding 4 (no other experiment process) and find the cached models (finding 3) before the start.
- Is it safe to make the paid run: YES, after the search has produced the frozen files. The request path is the lab code itself, the key is read only in a real run, and the caps and the resume work as I tested. The open points are minor (findings 1 and 7), and the cost estimate is rough.