# Demonstrations: designs and feasibility (read-only pass, 2026-11-14)

Base paths. T = /Users/georgeg/Documents/Uni Docs/Thesis. S = T/coded_project/secreqgen. R = T/coded_project/real_test_cases. S2 = R/study2.
I ran no model, no ingestion, no git change. I ran read-only Python and grep only. I did not open review_key.json.

## 0. Facts I saw myself (evidence)

1. CLI has `generate single` (S/src/secreqgen/cli.py:724-855) with options --title/-t, --story/-s, --ac (repeatable), --baseline, --format/-f. It builds `OllamaClient` WITHOUT `num_ctx` (cli.py:~800) and `SimpleRetriever` WITHOUT a reranker. It uses the DEFAULT prompt builder (no prompts_dir), not data/winning_prompts_idea21. Model comes from `SECREQGEN_LLM_MODEL_NAME` (default llama3:8b, config.py:29-57). Threshold comes from `SECREQGEN_RETRIEVAL_SIMILARITY_THRESHOLD` (default 0.4, config.py:101). There is no retrieval-only CLI command.
2. README.md is 48 lines and has no demo section. Its usage block is generic.
3. Fallback string: retriever.py:325 (`format_context`) and prompts.py:362. The SimpleRetriever constructor default is still 0.7 (retriever.py:108); the filter is at retriever.py:183.
4. run_study2.py `--dry-run` (lines 267-271 area, `if dry_run:` after the manifest write) writes `manifest.json` into the results folder BEFORE it returns, and rewrites `corpus_D.txt` if arm D fits. So a dry run on a finished Study 2 folder OVERWRITES the real manifest. Do not use --dry-run as a demo. (Command seen: `(out_dir / "manifest.json").write_text(...)` precedes `if dry_run:`.)
5. Study 2 stores, per record: prompt_system, prompt_user_non_doc, doc_context_sha256, latency_ms, llm_calls, requirements. The analyzer subtracts identifiers found in the non-document prompt (S/scripts/analyze_study2.py:121-134).
6. Mastodon stories are the frozen section 11 probe. Story text of MT-ADV-001 names CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED, and MT-ADV-003 names S3_HOSTNAME and S3_ALIAS_HOST (python read of stories.json and of the non-doc prompts in records.jsonl). The Study 2 README (S2/README.md) says story texts "deliberately avoid" identifiers. That is false for those two Mastodon stories; the analyzer handles it by subtraction. CAVEAT for the thesis text and the committee.
7. Per-story fraction of requirements citing an attributable identifier, Mastodon, from S2/analysis_2026-11-02.json (aggregate, not text): arm A is 0.0 on all 5 stories for both models. Arm B: qwen3.8 0.78, 0.17, 0.17, 0.06, 0.33; gemma4 0.65, 0.22, 0.73, 0.08, 0.63 (stories 001 to 005). MT-ADV-001 is the strongest on both models.
8. Raw identifier counts without subtraction mislead. On MT-ADV-003, every arm shows many raw hits because two identifiers sit in the prompt. A live "count the identifiers" demo with a naive grep would show no gap. The subtraction step is the demo, not a footnote.
9. Latency from records.jsonl (python): qwen3.8 median A 54 s, B 53 s, C 62 s, D 68 s (max 417 s) on Mastodon. gemma4 median A 20 s, B 21 s, C 25 s, D 57 s. First record of each file (cold load) took 28 to 91 s. Records with more than one llm call (a JSON retry): qwen 0; gemma 3 (Mastodon), 4 (Keycloak), 2 (Bitwarden), about 5 percent of gemma records. One hard failure existed (Keycloak gemma KC-S2-003 B run 2, "Invalid \escape", three attempts).
10. Completion tokens mean: qwen 2623, gemma 2056 (Mastodon). Max_tokens is 4096 (manifest). A threat block adds roughly 300 to 500 tokens.
11. Frozen retrieval (S2/*/results/*/retrieval_frozen.json): printed "Relevance" scores run 0.40 to 0.87. For Mastodon 5 of 35 (qwen folder) and 4 of 39 (gemma folder) passages score 0.70 or more, mostly for MT-ADV-003 (0.72 to 0.87). So with the idea 19 short query, a 0.7 threshold does NOT always return the fallback. The audit claim (all retrievals returned 41 characters) is proved by the pre-audit files, not by a fresh 0.7 run with today's query builder. The retriever query-builder tests were changed after the audit (CLAUDE.md), so today's builder is not the pre-audit one. Any live "0.7 gives nothing" claim is UNVERIFIED until pre-tested.
12. Review sheet headings (grep of `## R..` lines only, no arm info): items per story. Mastodon: 001 has 1, 002 has 5, 003 has 4, 004 has 4, 005 has 6. Keycloak 4,3,3,2,4. Bitwarden 7,3,3,4,7. Total 60.
13. Local assets: Ollama has qwen3.8:27b (18 GB), gemma4:26b (16 GB), llama3:8b. HF cache holds all-mpnet-base-v2 and cross-encoder/ms-marco-MiniLM-L-6-v2 (ls ~/.cache/huggingface/hub), so retrieval can run offline. OBS.app and ffmpeg are installed. asciinema and vhs are not.
14. S/data/vectordb is 699 MB and holds one collection (secreqgen_architecture, 19,581 rows in the embeddings table, sqlite read-only query). Which project it holds is INFERRED (last Study 2 ingest was Keycloak, 2 Nov 06:52). Every experiment script calls `vectorstore.clear()` on it (run_cross_family_winning_config.py:_ingest_project). Demos must use a separate persist directory: `SECREQGEN_VECTORSTORE_PERSIST_DIRECTORY`.
15. Pre/post audit pair (from inventory, spot-checked by structure only, I did not re-run): pre-audit mastodon/results_compare_runs_qwen3_n10/run_comparison_2026-05-18_21-43-33/raw_runs/run_001.json gives eight 41s; post-audit mastodon/results_compare_runs_winning_qwen3_30b-a3b-instruct-2507-q4_K_M_n10/run_comparison_20260520_135010/raw_runs/run_001.json gives lengths 1483 to 6279. I did not re-verify these two files myself. INFERRED from the inventory.

## 1. Demo designs, ranked

Ranking = value to the committee times reliability. Demo 2 is gated by the blinded review.

### Demo 1. The 41-character audit (replay, no model)
- Proves: a silent failure voided five months of RAG results, and the author found it, fixed it, and rebuilt. This is the methodology point.
- Commands (from R):
  `for f in <pre.json> <post.json>; do python3 -I -c "import json,sys; d=json.load(open(sys.argv[1])); print([len(s['rag_result']['retrieval_context']) for s in d['per_story_results']])" "$f"; done`
  Expected: eight 41s, then eight values from 1483 to 6279. Then print the first 200 characters of story 0 from each file.
- Add one line: `printf '%s' 'No relevant security documentation found.' | wc -c` gives 41.
- Live model call: no. Run time: under 5 s.
- Can fail: wrong path (paths have spaces; quote them); the model slug is inferred, so say "same model family, directory slug". Reading the file is slow only if you open the whole JSON in an editor.
- Fallback: a saved terminal screenshot and a 20 s screen recording.
- Prep: 1.5 h (script plus colour output plus rehearsal).

### Demo 2. No documents against RAG on one Mastodon story (live on gemma4, replay on qwen3.8)
- Proves (EE3): documentation access makes requirements name real project identifiers, with about zero invented ones.
- Story: MT-ADV-001 (CAS single sign-on). Strongest B effect on both models (0.78 and 0.65 versus 0.0), and only 1 of 60 review items, so least overlap with the blinded sheet.
- Script outline `demo/ab_live.py` (about 60 lines): import `FrozenRetriever`, `empty_result`, `load_stories` from scripts/run_study2.py; read `retrieval_frozen.json` for MT-ADV-001; build `SecurityRequirementsGenerator` with `prompts_dir=data/winning_prompts_idea21` and `RecordingOllamaClient(num_ctx=16384, structured_output=False)`; run arm A (retriever None) then arm B (FrozenRetriever); print titles, then highlight fact-sheet identifiers in bold and subtract the ones in the non-doc prompt. Print the retrieved context length for B (not 41).
- Live call: yes, two (A and B). Run time on gemma4: about 20 to 25 s each when warm; about 45 s total. On qwen3.8: about 55 s each. Cold load adds 30 to 90 s.
- Honest label to show on screen: "retrieval is replayed from the frozen file, as in Study 2"; the code-search agent is not run live.
- Can fail: JSON retry on gemma (about 5 percent of records), a hard parse failure (1 seen in 331), cold load, a different output each time (temperature 0.1 but not seeded), so the committee sees a run that differs from the table.
- Fallback: replay from `records.jsonl` with the same print code (`--replay`), choosing run 1. Command to print: `python3 demo/ab_live.py --replay --story MT-ADV-001 --model gemma4:26b --run 1`.
- Unblinding: YES. See section 3. Build it, but look at the output only after both review files are complete.
- Prep: 4 h (script 2 h, test and rehearsal 2 h).

### Demo 3. Retrieval only, threshold 0.7 against 0.4 (live, no LLM)
- Proves: why the audit bug happened. Cosine scores for all-mpnet-base-v2 on this corpus sit between about 0.4 and 0.65 for normal queries, so 0.7 drops them.
- Script `demo/retrieval_scores.py` (about 50 lines): `DocumentEmbedder`, `SecReqGenVectorStore(persist_directory=demo dir)`, `SimpleRetriever(similarity_threshold=0.0, reranker=None, top_k=30)`, call `retrieve_for_user_story(story)` for three stories, print the 30 scores as a text bar chart with the lines at 0.7 and 0.4, then the formatted context length at each threshold using the real `format_context`. For the committee-typed story, accept `--title/--story`.
- One-time setup: `SECREQGEN_VECTORSTORE_PERSIST_DIRECTORY=demo/vectordb PYTHONPATH=src .venv/bin/python -m secreqgen ingest documents "R/mastodon/docs" --type architecture` (248 chunks per the Study 2 manifest).
- Live model call: no (embedding model only, offline: `HF_HUB_OFFLINE=1`). Run time: about 10 to 20 s load, under 2 s per query.
- Can fail: expected result UNVERIFIED. Evidence in fact 11 says the idea 19 title query scores up to 0.87, so a 0.7 threshold keeps some passages for stories with distinctive terms (MT-ADV-003). Use the old long query builder (the SimpleRetriever default) and show whatever it prints. Pick the three stories after a pre-test. Do not promise "always 41".
- Fallback: saved output file `demo/fallback/retrieval_scores.txt` plus screenshot. Also the frozen contexts already show printed relevance values.
- Prep: 3 h plus 0.3 h machine for ingestion.

### Demo 4. Prompt subtraction on one record (replay, no model)
- Proves: the headline metric is not inflated by the prompt. A requirement counts only if the identifier is in the output, in the fact sheet, and NOT in the non-document prompt.
- Script `demo/subtract.py` (about 40 lines, reuse `found`, `req_text` from scripts/analyze_study2.py): load one record, print the fact-sheet identifiers, the ones present in `prompt_system + prompt_user_non_doc` (struck out), the ones in the generated text, and the attributable set; then whether each attributable one occurs in the supplied documents (`retrieval_frozen.json`). Print counts and names only. Do not print requirement text.
- Teaching case: MT-ADV-001 (two identifiers are in the prompt: CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED and `@uid@`) and MT-ADV-003 (S3_HOSTNAME, S3_ALIAS_HOST). This also answers the section 13 prompt-leakage lesson.
- Live model call: no. Run time: under 2 s.
- Can fail: wrong record selected; the arm label shows in the output (counts only; that is acceptable, aggregate arm numbers are already known to the author).
- Fallback: screenshot.
- Prep: 2 h.

### Demo 5. Threat-mapping illustration (conditional, see section 2)
- Proves: the registered title's threat modelling promise can at least be illustrated. It does not prove an effect. It must be labelled "illustration, no statistics, outside the controlled study" (script_final.md:444).
- Commands: `demo/threats.py --story MT-ADV-001 --model gemma4:26b` printing a table from `formatter.py:197-206`.
- Live call: yes. Run time: 25 to 35 s on gemma4.
- Can fail: model ignores the new block, or returns relevance_ranking outside 1 to 5 (parser skips with a warning, generator.py:340-347).
- Fallback: pre-run output saved to `demo/fallback/threats_<story>.json`.
- Prep: 4.5 h. Build only if Day 1 to 2 work is on schedule; otherwise scope out.

### Demo 6. Receipt: the record proves what the model saw (replay, no model)
- Proves: every Study 2 generation is auditable: the exact prompt, the SHA-256 of the document context, token counts, latency, retries.
- Script `demo/receipt.py` (about 30 lines): pick a record, recompute `sha256` of the frozen context and compare with `doc_context_sha256`; print prompt_tokens, llm_calls length, latency, manifest digests (gemma4:26b 48eb98ec778c, qwen3.8:27b 47951e4a6661, Ollama 0.40.11).
- Live call: no. Run: under 2 s. Fail: sha256 differs if a context was edited; check once in advance.
- Fallback: screenshot. Prep: 1.5 h.

### Demo 7. The CLI end to end on a story a committee member types (stretch)
- Proves: the tool is a real tool, not only a research harness.
- Commands:
  ```
  export SECREQGEN_VECTORSTORE_PERSIST_DIRECTORY=demo/vectordb SECREQGEN_LLM_MODEL_NAME=gemma4:26b
  PYTHONPATH=src .venv/bin/python -m secreqgen generate single -t "<title>" -s "<story>" --ac "<ac>" --baseline
  PYTHONPATH=src .venv/bin/python -m secreqgen generate single -t "<title>" -s "<story>" --ac "<ac>"
  ```
- Live call: yes, two. Run time: about 25 to 60 s each on gemma4, plus 10 to 20 s of embedder load in the RAG call.
- Can fail (highest of all): (a) no `num_ctx` is passed, so Ollama uses its server default; if that is 4096, the RAG prompt (about 6,000+ tokens in Study 2) is silently truncated. INFERRED, not tested; set `OLLAMA_CONTEXT_LENGTH=16384` for the server and test. (b) The CLI uses the default prompts and doc-only retrieval, so it is NOT the Study 2 configuration. Say so on screen. (c) `llama3:8b` is the default model, and it is not a study model; set the env var. (d) A committee story may be about a project not in the demo index (only Mastodon docs are ingested), so retrieval returns weak or no passages. That is itself a honest teaching point (the fallback string), but warn the audience.
- Fallback: a pre-recorded run on a rehearsed story, with the same two commands.
- Prep: 3 h. Run it only if time allows in Q and A.

## 2. Threat-mapping demo: what must change

What exists (evidence): `ThreatAgentMapping` schema, S/src/secreqgen/generation/schemas.py:86-100 (fields category, attack_vector, complexity_capability, relevance_ranking 1 to 5). `GenerationResult.threat_mappings`, schemas.py:110. Parser, generator.py:340-347, `_parse_threat_mapping` at 393. Same parse in grounded_citation.py:183. Output: formatter.py:197-206 (markdown table) and 356-364 (JSON). Prompt side: nothing. `grep -n threat_mappings S/src/secreqgen/generation/prompts.py` returns nothing; `get_json_schema()` (prompts.py:146-181) lists only requirement fields. The template Output Format says "a JSON object containing a requirements array" (rag_user_prompt.txt:179). System prompt line 15 says "Consider THREATS". All 331 Study 2 records have n_threat_mappings = 0 (sum read for Mastodon: 0 in both models).

What must change (zero lines in src):
1. New folder `S/data/threat_prompts/`, copied from `data/winning_prompts_idea21/` (3 files). NEVER edit `winning_prompts_idea21`: the Study 2 manifests store its prompt hashes.
2. In the copy of `rag_user_prompt.txt` (lines 177-182) change the Output Format to ask for a second top-level array `threat_mappings` with the four fields, and give the allowed values (complexity_capability: low, intermediate, advanced; relevance_ranking: integer 1 to 5). About 8 added lines.
3. Add a `"threat_mappings": [...]` array to the two worked examples (examples at lines 19 to about 80 and 85 to about 135), 2 to 3 entries each. About 25 added lines. Without this the model copies the examples' shape and omits the block.
4. Same edits in `zero_shot_user_prompt.txt` if arm A is shown. About 35 lines.
5. System prompt line 15: add one sentence on naming the attacker and the project-specific attack vector. 2 lines.
6. New script `demo/threats.py`, about 70 lines, reusing `FrozenRetriever` from run_study2.py and `RequirementsFormatter`.
Total: about 40 to 70 edited lines in text files plus one 70-line script; no change to the package.

Risks: more output tokens (+300 to 500 on a mean of 2,000 to 2,600; max_tokens 4096, and one gemma record hit 6,053 across retries, so the limit is close); more JSON failures on gemma; generic output ("external_attacker, SQL injection") that does not use the project documents, so the demo shows nothing; a reviewer says "this is not threat modelling" (it is a mapping of attacker categories, not STRIDE or attack trees). Parser is tolerant: bad items are skipped with a warning, not an error.
Hours: author 4.5 (prompt edit 1.5, script 1.5, check outputs on 5 probe stories 1, rehearse and record 0.5). Machine: 5 stories x 2 models x about 40 s is under 10 min.
Recommendation: SCOPE OUT of the thesis claims, BUILD as a small optional illustration only if Day 3 is on schedule. The deck script (script_final.md:444) already says silence is not acceptable: either a qualitative illustration on about five stories or an explicit scope-out paragraph in the abstract and the conclusions. Write the scope-out paragraph FIRST (30 min), then build the demo as an extra. Do not put its output in a results table.

## 3. What would unblind the author

Any arm-labelled generated text for any of the 15 stories, because the 60 sheet items come from all 15 stories (stratified by project and arm, build_study2_review_sheet.py:64-104) and the author would learn arm style. Specifically unsafe before the review: Demo 2 (live or replay), any print of `records.jsonl` requirements, any `dump_*` script, a "show the winners" qualitative read, review_key.json. Also unsafe: Demo 5 if its output is shown next to an arm label for the same story (it teaches arm style). Safe before the review: Demo 1, Demo 3, Demo 4 (counts and names only), Demo 6, all aggregate numbers in analysis_2026-11-02.json (already known). Rule: build the scripts now, test them on a non-Study-2 story or with `--counts-only`, and run Demo 2 and 5 on real stories only after both label files are complete. Do not edit the review sheet.

## 4. Preparation tasks (summary; the orchestrator should schedule)

1. Demo kit: `S/demo/` folder with a Makefile: targets `warm`, `d1` to `d7`, `all`, `record`, `reset-offline-check`. One shell wrapper sets `PYTHONPATH=src TOKENIZERS_PARALLELISM=false HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 ANONYMIZED_TELEMETRY=False SECREQGEN_VECTORSTORE_PERSIST_DIRECTORY=$PWD/demo/vectordb`. 5 h.
2. Model warm-up: `OLLAMA_KEEP_ALIVE=2h OLLAMA_MAX_LOADED_MODELS=1 OLLAMA_CONTEXT_LENGTH=16384 ollama serve`, then an empty-prompt load of gemma4:26b (`curl localhost:11434/api/generate -d '{"model":"gemma4:26b","keep_alive":"2h"}'`), then one throw-away generation 10 minutes before the defence so the weights and KV cache are hot. 1 h to build and test.
3. Offline safety: HF models are cached; run the kit once with Wi-Fi off. Close Docker, browsers and the Vultr tunnels to free memory (48 GB; a 16 GB model plus embedder is fine, two loaded models are not needed). Charge, plug in, disable sleep (`caffeinate -dimsu`). 0.5 h.
4. Screen recordings as backup with OBS or `screencapture -v`; trim with ffmpeg; one file per demo, under 90 s, stored in `S/demo/fallback/` plus a USB copy. 2.5 h. (The root repo has no remote, so copy the demo folder to a second disk.)
5. Pre-computed outputs: run every live demo twice before the defence and save stdout to `demo/fallback/*.txt`. After the review only for demos 2 and 5.
6. Rehearsal: two timed dry runs of the 5 demos, 7 minutes total budget (D1 1 min, D3 1.5, D4 1.5, D2 2, D6 0.5 or skip). 1.5 h.

## 5. Risks (live LLM demos) and mitigation

- Cold model load (28 to 91 s for first call in records): warm up, keep_alive 2h, throw-away generation before the session.
- JSON parse failure (gemma about 5 percent of records had a retry; 1 hard failure in 331): rehearsed `--replay` switch on the same command; run gemma live but qwen3.8 has zero retries in 165 records (slower, 55 s); keep both folders ready.
- Long latency (A to B 20 to 60 s; arm D 57 to 417 s): never run arm D live; show the D number from the table; talk during generation using a prepared slide.
- Different output from the table: say up front that single runs vary; show the N=3 aggregate from analysis file next to it.
- Truncated context in the CLI (no num_ctx): set OLLAMA_CONTEXT_LENGTH and test with a long prompt, check `prompt_eval_count`.
- Shared vector store wipe (every script calls `clear()`): separate persist directory; never run experiment scripts during the demo; never run `run_study2.py --dry-run` on Study 2 folders (it overwrites manifest.json).
- Wrong claim at 0.7: pre-test, show raw scores, do not say "always 41".
- Network: HF offline flags; Ollama local; no web calls in any script.
- Unblinding the review: gate demos 2 and 5 until both label files exist.
