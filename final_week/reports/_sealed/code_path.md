# Code reading path for SecReqGen (agent report, 2026-11-14)

Root for all paths: `/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/secreqgen`
Short form used below: `src/` = `src/secreqgen/`. Line numbers are from files I read in this session.
I changed nothing inside the Thesis folder. I wrote one demo script in the scratchpad (see Stop 5 exercise) and ran it with no model calls and no ingestion.

## 0. Big picture in six lines

1. Ingestion: markdown file -> chunks (<=512 tiktoken tokens, header-aware) -> 768-number vectors (all-mpnet-base-v2) -> ChromaDB.
2. Retrieval: embed the story query -> ask Chroma for nearest chunks -> keep those with cosine >= threshold -> optional cross-encoder rerank.
3. Prompt: a text template with `$placeholders` is filled with story, system context and retrieved text.
4. Generation: Ollama `/api/generate`, parse JSON, build Pydantic `SecurityRequirement` objects. Retry on bad JSON.
5. Evaluation: embed each generated requirement and each ground-truth requirement, greedy 1-to-1 match at cosine 0.85, then P/R/F1, then Wilcoxon and Cohen d_z over N runs.
6. The "winning" setup (code-search agent, few-shot prompts, frozen retrieval, extract-then-cite) lives in `scripts/`, NOT in `src/` and NOT in the `secreqgen` command.

## 1. Reading path (13 stops, dependency order, about 12 author hours)

Rule for the author: read the code with the file open next to this list. Do each exercise. If short on time, do stops 4, 5, 6, 7, 9, 10, 11, 12 only (about 8.5 h). Those are the stops an examiner is most likely to probe.

### Stop 1. Config and data contracts (0.75 h)
Files: `src/config.py` lines 1-140; `src/generation/schemas.py` lines 1-151.
What it does:
- `config.py` holds all settings as Pydantic classes. Env vars use the prefix `SECREQGEN_` and `__` for nesting on the main class (line 116-119). But each sub-config also has its own prefix (for example `SECREQGEN_RETRIEVAL_`, line 83), so two spellings may exist. Test which one works before you document it.
- `RetrievalConfig.similarity_threshold = 0.4` (line 101). The comment on lines 86-100 tells the audit story.
- Defaults are not the experiment models: `llm.model_name = "llama3:8b"` (line 43), temperature 0.1 (line 50), `max_tokens` 4096 (line 51).
- `schemas.py` defines the data shapes: `UserStory` (38), `SecurityRequirement` (53, with `asvs_category` as an enum of V1 to V14), `ThreatAgentMapping` (86), `GenerationResult` (103, includes `retrieval_context` string), `EvaluationResult` (125).
- `GenerationResult.threat_mappings` exists but no prompt asks for it (see finding F2).
Why an examiner asks: "What are the inputs and outputs?" and "Where is threat modelling?"
Exercise (read-only, 10 min): run `grep -n threat "src/secreqgen/generation/prompts.py" data/winning_prompts/*.txt` from the secreqgen folder. Count the hits. Write down which hits are only the word "threat" in prose.
Self-test:
- Q1. Which setting caused the audit bug and what is its value now? A: `RetrievalConfig.similarity_threshold`, was 0.7, now 0.4 (config.py:101).
- Q2. Which schema field is meant to hold threat information and who fills it? A: `GenerationResult.threat_mappings` (schemas.py:110). The parser reads it (generator.py:340-348) but no prompt asks the model for it, so it stays empty.

### Stop 2. Loading and chunking (1.0 h)
Files: `src/ingestion/loader.py` 59-82 (MarkdownLoader); `src/ingestion/chunker.py` 43-142, 155-198, 372-396, 487-530.
What it does:
- The loader reads a `.md` file as plain text and wraps it in `LoadedDocument` (loader.py:64-81).
- The chunker strips YAML front matter (chunker.py:155-170 and the regex at ~line 60), parses markdown headers, and makes one chunk per section down to header level 3 (`max_chunking_level=3`, line 76). Deeper headers stay inside their parent chunk.
- Each chunk gets a hierarchy prefix (for example "Parent > Child") added to its text, so the embedding sees the section path (line 497-498).
- If a section is over 512 tokens it is split with 50 tokens of overlap (`_split_large_section`, line 531). Token counts use tiktoken `cl100k_base` (a GPT-4 tokenizer).
Why an examiner asks: "How did you chunk? Why 512? Why strip front matter?" The audit found that front matter outranked real content.
Exercise (pure Python, no model, 20 min): in a scratch script, build `LoadedDocument(source_path=Path("x.md"), content=<10 lines of markdown with # ## ### #### headers>, format="markdown", metadata={})`, call `ArchitectureAwareChunker().chunk_document(doc)` and print each `chunk.section_hierarchy` and `chunk.token_count`. Change `max_chunking_level` to 2 and compare. This does not touch the vector store.
Self-test:
- Q1. What happens to an h4 heading at the default setting? A: It is not a boundary. Its text stays inside the parent h3 chunk.
- Q2. Why might a 512-token chunk be cut by the embedder? A: INFERRED. The chunker counts GPT-4 tokens, but all-mpnet-base-v2 has its own limit (commonly 384 word pieces in sentence-transformers). The code does not set or check it (grep for max_seq found nothing in src/). Text past the limit would not affect the vector. Verify with `SentenceTransformer("all-mpnet-base-v2").max_seq_length` (model is already cached; no ingestion).

### Stop 3. Embedder and vector store (1.0 h)
Files: `src/ingestion/embedder.py` 29-142; `src/retrieval/vectorstore.py` 30-60 (QueryResult.similarity), 85-148 (collections), 150-215 (add_chunks), 217-300 (query), 346-353 (clear).
What it does:
- `DocumentEmbedder.embed_text` calls sentence-transformers with `normalize_embeddings=True` (embedder.py:92-98), so every vector has length 1. The model loads lazily on first use (line 63-72).
- `SecReqGenVectorStore` keeps one Chroma collection per `DocumentType` (lines 78-83), created with `hnsw:space = "l2"` (line 146). Chroma then returns SQUARED L2 distance.
- For unit vectors, squared L2 = 2 x (1 - cosine). So `similarity = 1 - distance/2` is exactly cosine (vectorstore.py:40-60). The audit checked this to four decimals (audit doc line 251).
- `query` loops over collections, sorts all hits by distance and returns the top n (lines 248-300). Empty collections are skipped (252-253).
- `clear()` deletes every collection (346-353). Scripts call it before each project ingest.
Why an examiner asks: "Why is cosine computed from an L2 distance?" and "What is stored in the DB?"
Exercise (pure Python, 10 min): with numpy make two random unit vectors a, b. Print `np.dot(a,b)` and `1 - np.sum((a-b)**2)/2`. They must match. Then print `1 - np.linalg.norm(a-b)/2` to see what the formula would give if Chroma returned plain (not squared) L2.
Self-test:
- Q1. What does Chroma return as "distance" here? A: squared L2 distance, because the collection uses `hnsw:space = "l2"`.
- Q2. Which line of code destroys the existing index and who calls it? A: `SecReqGenVectorStore.clear` (vectorstore.py:346); `_ingest_project` in `scripts/run_cross_family_winning_config.py:308`. Never run two scripts at once.

### Stop 4. Retriever and reranker (1.25 h)
Files: `src/retrieval/retriever.py` 15-65 (keyword map), 90-198 (retrieve), 220-283 (query building), 310-349 (formatting); `src/retrieval/reranker.py` 37-124.
What it does:
- `retrieve_for_user_story` builds ONE query string: "Security requirements: <keywords> Feature: <title> Requirements: <acceptance criteria>" (lines 237-250). The keywords come from a hand-made dictionary `SECURITY_KEYWORD_MAP` (lines 17-65), at most 3 per matched concept (line 281).
- `retrieve` embeds the query, asks the store for `rerank_candidates` (30) or `top_k` (5) hits (173-180), then filters by `similarity >= self.similarity_threshold` (line 183).
- If a reranker is set, a cross-encoder scores each (query, chunk) pair and re-sorts (reranker.py:99-124). The threshold is applied BEFORE rerank (comment at 144-147). The final order is the cross-encoder score, not cosine.
- Default doc types: POLICY, ARCHITECTURE, STANDARD (lines 161-166). SYSTEM_CONTEXT is excluded.
- `format_context` returns the 41-character fallback when the list is empty (line 324-325).
Why an examiner asks: "How is the query made?" "Why a cross-encoder? What is the difference from a bi-encoder?" "Why 30 candidates?"
Exercise (pure Python, no Ollama, no ingestion, 15 min): I ran this and it works. File: `/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/ex/audit_demo.py`. Run from the secreqgen folder: `PYTHONDONTWRITEBYTECODE=1 TOKENIZERS_PARALLELISM=false PYTHONPATH=src .venv/bin/python <that path>`. It uses a fake store with one hit at cosine 0.586. Output I saw: at threshold 0.7, `above_threshold=0`, context length 41, text "No relevant security documentation found."; at 0.4, `above_threshold=1`, context length 79. Then edit the fake distance to see where the cut-off falls.
Self-test:
- Q1. Where in the file is the threshold compared? A: retriever.py:183 (`r.similarity >= self.similarity_threshold`).
- Q2. Does the cross-encoder see the threshold? A: No. The threshold filters dense candidates first. The cross-encoder only reorders what remains.

### Stop 5. The audit bug, end to end (1.0 h)
Files: see section 2 of this report. Lines: `retriever.py:108,183,324-325`; `prompts.py:76-83,344-362`; `config.py:86-101`; `generator.py:150-153`; `scripts/run_study2.py:318`.
Exercise (read-only, 15 min): open `docs/RAG_RETRIEVAL_AUDIT_2026-05-19.md` lines 225-275 and compare its table of cosine bands with `vectorstore.py:52-56`. Then write the five-line story of the bug in your own words from memory.
Self-test:
- Q1. Why did the pipeline not crash? A: A threshold filter returning an empty list is normal code flow. `format_context` converts empty to a fixed string. Nothing raises or logs (retriever.py has no logger).
- Q2. What guard exists now? A: `run_study2.py:318` prints "!! 41-char fallback" when the context is 41 chars or shorter. The workspace CLAUDE.md also lists a one-line check of `retrieval_context` lengths in raw runs. Nothing in `src/` guards it yet.

### Stop 6. Prompts (0.75 h)
Files: `src/generation/prompts.py` 54-143 (default templates), 184-317 (builder); `data/winning_prompts/{system_prompt,rag_user_prompt,zero_shot_user_prompt}.txt` (17, 140, 124 lines); `data/winning_prompts_idea21/` (23, 182, 166 lines).
What it does:
- Three templates: a system prompt, a RAG user prompt (docs shown BEFORE the story, lines 76-117) and a zero-shot user prompt (120-143). They use Python `string.Template` with `$placeholder` and `safe_substitute` (line 317), so a missing variable stays as literal text instead of raising.
- `SecurityRequirementsPromptBuilder(prompts_dir=...)` loads `system_prompt.txt`, `rag_user_prompt.txt`, `zero_shot_user_prompt.txt` from a folder if present, else falls back to the built-in text (lines 213-227). A wrong folder name silently gives the default.
- The RAG template says "CRITICAL - You MUST use this" about the documentation (line 79-81). In the bug, that sentence sat above the text "No relevant security documentation found."
- The winning prompts add two worked examples (few-shot) with fictional content. `tests/unit/test_prompt_leakage.py` checks that prompts contain no evaluation-corpus identifiers.
Why an examiner asks: "Is the RAG arm different only in retrieved text?" Answer honestly: the zero-shot and RAG templates differ in more than the context block (lines 96-111 add extra instructions). This is the template confound in the review findings. In Study 2 the arms were made to differ only in supplied project information (run_study2.py docstring lines 5-8), but verify that for the current prompts.
Exercise (pure Python, 15 min): `SecurityRequirementsPromptBuilder(prompts_dir=Path("data/winning_prompts")).build_zero_shot_prompt(UserStory(id="X",title="t",story="s"))` and the same for `build_rag_prompt(..., retrieved_context="DOC")`. Diff the two outputs with `difflib`.
Self-test:
- Q1. What happens if `prompts_dir` points to a folder with a typo? A: `_load_template` finds no file and returns the built-in default with no warning.
- Q2. Why `safe_substitute`? A: JSON braces and `$` in documentation text would break strict substitution. The cost is that a typo in a placeholder name stays in the prompt unnoticed.

### Stop 7. LLM client and generator (1.0 h)
Files: `src/generation/llm_client.py` 66-300; `src/generation/generator.py` 65-350.
What it does:
- `OllamaClient.generate` sends a POST to `/api/generate` with `stream:false`, `think:false`, `temperature`, `num_predict`, optional `num_ctx`, optional `format:"json"` (lines 190-230). `structured_output=False` suppresses `format` because the MLX runner returned 501 (lines 100-106).
- `SecurityRequirementsGenerator.generate` (generator.py:111-193): get system context, retrieve (RAG only), build prompt, call `_generate_with_retry` (3 tries, exponential delay, retry only on JSON decode errors, lines 232-279), then `_parse_response`.
- `_extract_json` tries a fenced block, then the first `{...}` span, then the whole text (281-309).
- `_parse_response` builds each requirement in a try/except. A bad requirement is dropped with a warning only (lines 332-338). So a model can return 6 items and 3 may vanish with no error in the result.
- `GenerationMetrics` (generator.py:47) is defined but `generate` does not fill it (INFERRED from reading lines 111-193; it returns `GenerationResult` only).
Why an examiner asks: "How do you get structured output? What if the JSON is invalid? What is temperature and is the run deterministic?" (Temperature 0.1 and no seed, so runs differ. That is why N runs exist.)
Exercise (pure Python, 15 min, no model call): create `SecurityRequirementsGenerator(llm_client=None)` (the constructor only stores it) and call only `_extract_json`. Try three strings: fenced JSON, JSON with prose around it, and broken JSON. Watch which raises `JSONDecodeError`.
Self-test:
- Q1. What triggers a retry? A: only `json.JSONDecodeError` from `_extract_json` (generator.py:265).
- Q2. What happens to one requirement that fails Pydantic validation? A: It is skipped and a warning is logged (generator.py:336-338). The other requirements stay.

### Stop 8. Semantic matcher and metrics (1.0 h)
Files: `src/evaluation/semantic_matcher.py` 89-310; `src/evaluation/metrics.py` 125-230.
What it does:
- Each generated requirement becomes the text "title. description" (`_requirement_to_text`, line ~302), same for ground truth (`text_for_matching`, line 84-86). Both are embedded with the same all-mpnet-base-v2 and compared by dot product.
- Greedy 1-to-1 matching in the ORDER of the generated list: each generated item takes the best still-free ground-truth item (lines 266-303). Cosine >= 0.85 is MATCH, 0.70 to 0.85 is PARTIAL, below is NO_MATCH.
- `MetricsCalculator.calculate`: TP = MATCH only. FP = NO_MATCH. PARTIAL counts in neither TP nor FP but it does use up one ground-truth item (metrics.py:~165-190). FN = ground truth minus unique matched ids. Precision, recall, F1 and hallucination rate (FP / generated) follow.
- `compare_conditions` asks whether RAG F1 >= 1.20 x baseline F1 (the thesis target) (metrics.py:~232-262).
Why an examiner asks: "How do you know a generated requirement matches ground truth?" "Why 0.85?" "Is a hallucination the same as a false positive?" It is not. Here "hallucination rate" is only "did not match ground truth above 0.70". A true but undocumented requirement counts as a false positive. Say this before the examiner does.
Exercise (pure Python, loads the embedder only, 20 min): use `SemanticMatcher().compute_similarity(a, b)` on three pairs: a paraphrase, a related-but-different requirement, an unrelated one. Note which fall above 0.85 and which fall between 0.70 and 0.85. This loads all-mpnet-base-v2 but writes nothing.
Self-test:
- Q1. Is a partial match a true positive? A: No. It is neither TP nor FP, but it uses one ground-truth item so FN is lower (metrics.py:~165-190).
- Q2. Why can order of generated items change the score? A: Greedy matching hands the best free ground-truth item to the first generated item that wants it, not to the globally best pair (semantic_matcher.py:266-303).

### Stop 9. Runner, pipeline and multi-run statistics (1.0 h)
Files: `src/evaluation/baseline.py` 103-340; `src/evaluation/pipeline.py` 171-260, 467-520; `src/evaluation/multi_run.py` 113-240, 280-340, 367-420.
What it does:
- `BaselineRunner` builds two generators on one Ollama client: one with no retriever (zero-shot), one with the retriever (baseline.py:140-160). `run_comparative` runs all stories zero-shot, then all stories RAG (lines 250-290). A failed story is logged and skipped (330-345).
- `EvaluationPipeline.run` loads stories and ground truth, runs both arms, matches per story, pools matches into dataset-level metrics, then compares (pipeline.py:~225-300). Ground-truth count for the dataset includes stories whose generation failed, so a failure lowers recall without any message.
- `multi_run.py`: `run_multi_evaluation` calls the pipeline N times in sequence (367-420). `per_story_paired_values` averages each story over runs, giving one pair per story (the PRIMARY test axis). `_per_run_paired_values` gives one pair per run (SENSITIVITY axis). `paired_test_with_sensitivity` runs Wilcoxon signed-rank (primary), paired t-test, Shapiro-Wilk and Cohen d_z (lines 150-240). d_z = mean(diff) / std(diff, ddof=1) (line ~137).
Why an examiner asks: "What is your unit of analysis? Are runs independent? Why Wilcoxon?" With 8 stories per project, a per-story test has at most 8 pairs, which limits power.
Exercise (pure Python, no models, 15 min): call `cohens_d_z_paired([0.2,0.3,0.25,0.4],[0.3,0.4,0.3,0.5])` and `paired_test_with_sensitivity(...)` with the same lists. Then make all differences equal and watch the `inf` branch (lines ~133-139).
Self-test:
- Q1. What is the primary pairing axis and why? A: Per story, averaged over runs, because runs on the same story are not independent samples (multi_run.py:~310-340).
- Q2. What does d_z measure? A: The mean paired difference in units of the standard deviation of the paired differences.

### Stop 10. The winning configuration script (1.5 h)
File: `scripts/run_cross_family_winning_config.py` lines 85-130 (paths), 134-229 (code search), 232-300 (Idea19Retriever), 307-322 (ingest), 333-460 (run_cell).
What it does:
- Paths are hard-coded to `/Users/georgeg/Documents/Uni Docs/Thesis/coded_project` (line 85). `PROJECTS` maps each project to its docs folder (92-98). `REPO_DIR_OVERRIDE` maps bitwarden to `bitwarden-server` (104-106).
- Code agent: a second LLM (mistral-small3.2 or the other family) outputs three grep patterns as JSON (113-131). `_code_search` runs `grep -rEnI --max-count=3` with `--include` filters on source extensions, 20 s timeout, and turns each hit into a pseudo-chunk (159-229). Pseudo-chunks get a FIXED score of 0.55 (line 221), so "Relevance: 0.55" in the prompt is made up for code hits.
- `Idea19Retriever` duck-types the retriever (232-300). It does doc retrieval (top_k 5, reranked) plus code hits, interleaves them doc1, code1, doc2, ... and cuts to `max_chunks=8` (268-276). `format_result_for_prompt` just calls the doc retriever's `format_context` (295-297).
- `_ingest_project` clears the shared index, loads every `**/*.md`, chunks, embeds, stores everything as type ARCHITECTURE (307-322). Any file that fails to load is skipped by `except Exception: pass` (line 316-317), with no log.
- Monkey patch: after building `EvaluationPipeline`, the script replaces `pipeline._runner._baseline_generator.prompt_builder` and `_rag_generator.prompt_builder` with a builder that reads `data/winning_prompts` (413-422). Both arms then get few-shot exemplars. This reaches into private attributes (leading underscore) so it breaks if the runner is refactored.
- Agent errors return `[]` and print one line (174-180), so a broken agent silently turns idea 19 into plain doc RAG. That already happened on 2026-11-03 (comment at 146-150) and for Bitwarden before the repo-name fix (101-103).
Why an examiner asks: "Show me where the code search happens." "How do you know it ran?" "Is your RAG arm really RAG plus code?"
Exercise (read-only, 20 min): in a scratch script import `_parse_agent_json` and `_make_pseudo_chunk` from the script (add `sys.path.insert(0, "scripts")`). Feed `_parse_agent_json('```json\n{"patterns":["a","b"]}\n```')`. Then print `_make_pseudo_chunk("x","code:a.py:1").similarity`. Importing the module does not run `main()`. Do not call `_ingest_project` or `run_cell`.
MODEL-RUN (do not do this week unless needed): smoke test `--models <one model> --projects mastodon --n 2`, about 30 to 60 min, and it clears the vector store.
Self-test:
- Q1. Where is the monkey patch and what does it change? A: lines 418-421; both generators' `prompt_builder` now read `data/winning_prompts`.
- Q2. How can a code-search failure go unnoticed? A: `_code_search` returns `[]` on every error path (lines 164-165, 178-180, 181-182, 223-228). Only a printed line remains.

### Stop 11. Idea 21 and the Study 2 driver (1.25 h)
Files: `src/generation/grounded_citation.py` 93-190; `scripts/run_study2.py` 1-33, 126-157, 206-400.
What it does:
- `Idea21Generator` adds Stage A (a helper model lists project-specific tokens found in the retrieved text) and Stage B (those tokens are put above the retrieved text before generation) (grounded_citation.py:140-185). Zero-shot is passed to the parent unchanged.
- `run_study2.py` runs arms A (no docs), B (frozen RAG), C (B plus tokens), D (whole corpus in context). Retrieval runs once per story and is saved to `retrieval_frozen.json`; B and C reuse it (283-320). `FrozenRetriever` serves those saved passages (126-155).
- Each record stores the non-document part of the prompt, hashes of prompts and corpus, Ollama digests, and token counts (206-257, 363-396). `records.jsonl` is append-only and resumable (322-331, 392-393).
- Arm D needs a bigger context window (`--num-ctx-d`, default 98304). The code skips D if the estimated corpus does not fit (230-233). Time per story D about 397 s per the state brief.
- `structured_output=False` for all clients, so JSON comes from the prompt alone plus parse-and-retry (269-281).
- `n_code_chunks_guess` is a string search for "code" in metadata (line 309). It is a guess, named as one.
Why an examiner asks: "Why freeze retrieval?" "What is arm D for?" "How do you know arms differ only in documents?"
Exercise (read-only, 20 min): open one `records.jsonl` line from `real_test_cases/study2/mastodon/results/*/records.jsonl` with `head -n 1 | python3 -m json.tool | head -60` (read only). Find `prompt_user_non_doc`, `doc_context_sha256`, `n_threat_mappings`. Do not open `real_test_cases/study2/review/review_key.json`.
Self-test:
- Q1. Why is C minus B a clean test of extraction? A: B and C use the same frozen passages, so only Stage A differs (run_study2.py docstring 14-17).
- Q2. How does a rerun avoid repeating finished work? A: it reads `records.jsonl`, collects (story, arm, run) keys with no error, and skips them (323-331, 358-359).

### Stop 12. The command line (0.5 h)
File: `src/cli.py` command map: `config` 52, `ingest_documents` 82, `ingest_system_context` 266, `ingest_stats` 377, `ingest_clear` 413, `check_ollama` 447, `generate_requirements` 478, `generate_single` 725, `evaluate_run` 859, `evaluate_compare_runs` 1117, `evaluate_compare` 1414, `evaluate_report` 1640.
What it does: It wires the same classes together for a user. `generate` builds a plain `SimpleRetriever` with NO reranker and a default `SecurityRequirementsPromptBuilder()` with no prompts folder (cli.py:657-668; `grep -n "reranker\|prompts_dir\|winning" cli.py` returns nothing). So the shipped command line does not run the thesis's winning configuration.
Why an examiner asks: "Can I reproduce your headline result with your tool?" The honest answer: with the scripts, not with the `secreqgen` command.
Exercise (read-only, 5 min): `PYTHONPATH=src .venv/bin/python -m secreqgen --help`, then `... evaluate --help`. This starts the app only. Do not run `ingest`.
Self-test:
- Q1. Which doc types can `ingest documents --type` take? A: policies, architecture, standards (cli.py:35-42, 118-121).
- Q2. Which features of the winning config are missing from `generate requirements`? A: cross-encoder reranker, code-search agent, few-shot prompts, frozen retrieval.

(Stop 5 is the audit stop. I count 12 numbered stops above plus this note: Stop 1 to Stop 12. Total hours: 0.75+1.0+1.0+1.25+1.0+0.75+1.0+1.0+1.0+1.5+1.25+0.5 = 12.0.)

## 2. Audit bug walkthrough

### 2.1 The exact lines
- Threshold default in the class: `src/retrieval/retriever.py:108` `similarity_threshold: float = 0.7`. It is STILL 0.7 today. It is harmless only because callers pass 0.4 from config (cli.py:661, 827, 1030, 1281; scripts pass `cfg.retrieval.similarity_threshold`). Anyone who builds `SimpleRetriever(vs, emb)` with no argument gets the bug back (see finding F1).
- Threshold in config: `src/config.py:101` `similarity_threshold: float = 0.4` (was 0.7 before 2026-05-19).
- The comparison: `src/retrieval/retriever.py:183` `filtered = [r for r in results if r.similarity >= self.similarity_threshold]`.
- Where the list becomes the fallback: `retriever.py:324-325` (`if not chunks: return "No relevant security documentation found."`). A second copy of the same string sits in `src/generation/prompts.py:362` inside `format_retrieved_context`. Length: 41 characters (checked with `printf '%s' "..." | wc -c`).
- Where the string is used: `generator.py:150-153` calls `retrieve_for_user_story` then `format_result_for_prompt`, and the result is pasted into `$retrieved_context` in the RAG template (`prompts.py:83`). It is also stored in `GenerationResult.retrieval_context` (generator.py:192), which is how the audit could see it afterwards.

### 2.2 Why there was no error and no log line
1. An empty list after a filter is a normal result, not an exception.
2. `format_context` turns "no chunks" into a friendly sentence, so downstream code always receives a string.
3. `retriever.py` has no logger at all (grep for "logger|warn" in that file found nothing).
4. The LLM still produced valid JSON, so parsing, matching and scoring ran as usual. The prompt still said "CRITICAL - You MUST use this" (prompts.py:79) above the fallback sentence, so the model saw an instruction to use documentation followed by "none found".
5. The RAG arm still differed from the zero-shot arm (longer template, extra instructions), so F1 differences appeared. They measured prompt structure, not retrieval.

### 2.3 How the fix changes behaviour
Threshold 0.4 admits chunks in the "topically related" band (0.30 to 0.55) and above. The audit doc (lines 225-240) shows a real Keycloak query: top cosine 0.586, five hits between 0.532 and 0.586. At 0.7 that is 0 hits (fallback). At 0.4 it is 5 hits. I reproduced the same logic offline with a fake store: at 0.7 context length 41, at 0.4 context length 79 (Stop 4 exercise).
Other fixes in the same audit: cross-encoder rerank (retrieval/reranker.py), front-matter stripping (chunker.py:155-170) and `max_chunking_level=3` (chunker.py:76), and a guard in the Study 2 driver (run_study2.py:318).
Remaining weakness: nothing in `src/` yet fails loudly when retrieval is empty. See finding F1 and task T3.

### 2.4 Cosine similarity with all-mpnet-base-v2, in plain words
- Each text becomes a point on a sphere (a vector of length 1 with 768 numbers). Cosine similarity is how close two points are in direction. 1 means same direction, 0 means unrelated.
- This model was trained to put paraphrases close together. Two sentences that say the same thing score 0.85 to 0.95. Texts on the same topic but saying different things score 0.3 to 0.55.
- A retrieval query here is a short mix of keywords plus a title plus acceptance criteria (retriever.py:237-250). A chunk is up to 512 tokens of documentation prose with a section path in front. These two texts have different shapes and different lengths. Averaging a long text washes out detail, so even a very good chunk rarely scores above 0.6.
- The repo's own measurements (audit doc lines 225-275): top hits around 0.55 to 0.60, for corpora of 10 to 548 chunks, "never crossing 0.7". The doc-line table at `vectorstore.py:52-56` gives the same bands. Those numbers come from the audit and the code comments; I did not recompute them (INFERRED from docs, one logic check re-run offline with a fake store).
- Threshold 0.7 therefore asked for "near-paraphrase", which a query-to-paragraph search almost never gives. 0.4 asks for "on topic", and the cross-encoder then sorts by true relevance.

## 3. Glossary (20 terms)
1. Chunk: a piece of a document (here up to 512 tokens, cut at markdown headers) that is stored and retrieved as one unit.
2. Token: a piece of text a model reads (a word or part of a word). Chunker uses tiktoken cl100k_base tokens. Ollama counts its own tokens.
3. Embedding: a list of 768 numbers that represents the meaning of a text. Made by all-mpnet-base-v2.
4. Bi-encoder: a model that embeds query and chunk separately. Fast. all-mpnet-base-v2 is one.
5. Cross-encoder reranker: a model that reads query and chunk together and gives one relevance score. Slower but more accurate. Here `ms-marco-MiniLM-L-6-v2`, applied to 30 candidates.
6. Cosine similarity: closeness of direction of two vectors, 0 to 1 here.
7. Squared L2 distance: what Chroma returns. For unit vectors it equals 2 x (1 - cosine).
8. Vector store (ChromaDB): a database that finds the nearest vectors to a query vector. Stored at `data/vectordb`.
9. Top-k: keep only the k best hits. Here k = 5.
10. Similarity threshold: minimum cosine a chunk needs to be kept. 0.4 now. The audit bug was 0.7.
11. Fallback string: "No relevant security documentation found." (41 characters), returned when nothing passes the threshold.
12. RAG (retrieval-augmented generation): put retrieved project text in the prompt before the model answers.
13. Zero-shot: ask the model with no examples and, here, no project documents. Also called baseline or arm A.
14. Few-shot exemplar: a worked example inside the prompt that shows the wanted format and depth. Idea 15 uses two, from `data/winning_prompts`.
15. System context: a YAML file describing the project's technology (language, database, auth). It is put into every prompt (`system_context.yaml`).
16. Ground truth: the human-written list of requirements for each story that the generated text is compared to (`ground_truth.json`, 3 to 4 per story).
17. Semantic match threshold: cosine at or above 0.85 between a generated and a ground-truth requirement counts as a match. 0.70 to 0.85 is partial.
18. Precision, recall, F1: precision = TP/(TP+FP), recall = TP/(TP+FN), F1 is their harmonic mean. Here TP means a match at 0.85 or more.
19. Wilcoxon signed-rank test and Cohen d_z: a paired test that uses the ranks of differences, and an effect size in units of the paired difference spread. Paired by story.
20. Frozen retrieval and extract-then-cite: retrieval is run once and saved so arms use identical passages; extract-then-cite (idea 21) first lists project-specific names from the passages, then asks the model to cite them.
Bonus: Monkey patch (replace an object's attribute at runtime); Idea19 (doc retrieval plus code-grep agent); Idea15 (few-shot prompts); Idea21 (extract-then-cite); ASVS (OWASP Application Security Verification Standard, categories V1 to V14).

## 4. Fragile or surprising parts (details behind the findings)
- F1 default 0.7 in `SimpleRetriever.__init__` (retriever.py:108 and docstring line 119). No warning when `above_threshold == 0`.
- F2 threat modelling is schema and parser only. Parser: generator.py:340-348. Output: formatter. Prompts: `prompts.py:68` ("Consider THREATS") and the category name "V1: Architecture, Design and Threat Modeling" (prompts.py:165). No prompt asks for `threat_mappings`. `run_study2.py:377` records `n_threat_mappings`, so you can show the count is 0.
- F3 the shipped CLI does not run the winning setup (cli.py:657-668; no reranker, no prompts_dir).
- F4 monkey patch of private attributes (run_cross_family_winning_config.py:418-421).
- F5 hard-coded absolute paths (`THESIS_ROOT`, line 85; also run_study2.py:69). Scripts break on any other machine or folder name.
- F6 `_ingest_project` wipes the shared index and swallows load errors (lines 308, 316-317). Two scripts at once corrupt each other.
- F7 silent-failure pattern repeats: code agent returns [] on errors; template loader falls back to defaults; unparsable requirements are dropped (generator.py:336-338); failed stories lower recall without a message (pipeline.py: total_gt counts all stories).
- F8 `verification/judge.py` (307 lines) is orphaned: only `verification/__init__.py` imports it. The real judge is `scripts/judge_content_quality.py`. The judge's agreement with a human (kappa) was never scored.
- F9 fake relevance score 0.55 for every code hit (run_cross_family_winning_config.py:221). The prompt shows "Relevance: 0.55" for them.
- F10 chunk size vs embedder limit: 512 GPT-4 tokens vs the mpnet input limit (INFERRED, see Stop 2).
- F11 tests and docs: `pytest` has `pythonpath=["src"]` only (pyproject.toml:55-56). The marker `slow` is used (tests/unit/test_semantic_matcher.py:460, test_retriever.py:543, tests/integration/test_llm_client_integration.py:15) but not registered, which causes a pytest warning. `tests/unit/test_config.py:57-62` ALREADY expects 0.4, so the CLAUDE.md line "test_config expects 0.7" looks stale (I did not run pytest; the repo instructions say to use `tests/unit` with `PYTHONPATH=src`). The brief says `test_cli.py` fails at collection; the conftest guard at `conftest.py:69-93` checks for `mix_stderr` first, so this is UNCLEAR until you run it.
- F12 README.md (48 lines) says nothing about: the audit, the threshold, `PYTHONPATH=src`, Python 3.13 only (it says 3.13 but pyproject allows ^3.11,<3.14), the `scripts/` folder, Ollama models needed, or that the shipped command is not the winning configuration. Its Usage block lists `secreqgen ingest documents <directory> --type policies`, which matches cli.py:35-42, but it does not mention `ingest system-context`, `evaluate run` or `compare-runs`. `CLAUDE.md` inside secreqgen still tells readers to log to `docs/log.md` and says "Similarity threshold: 0.85", which mixes up two different thresholds (match threshold vs retrieval threshold).

## 5. Tasks for the week (code and documentation)
See the structured list. Highlights: add a loud warning when retrieval is empty; change the class default to 0.4; fix README with a one-page "how the thesis runs were made"; register the `slow` marker; run the unit tests once and record the true state; write a short "code tour" page for the defence from this report; add a `--dry-run` style script that prints the prompt for one story and arm (no model call).

## 6. What I did not do
- I did not run pytest, ingestion, or any generation. The only command that imported project code was the fake-store demo in the scratchpad.
- I skimmed, not read in full: `cli.py` (1836 lines; only the ingest and generate sections), `ingestion/metadata.py`, `output/`, `evaluation/report.py`, `chunker.py` PDF paths, `run_adversarial_probe.py`, `run_idea21_grounded_citation.py`, `judge_content_quality.py`.
- Some line numbers marked with "~" are approximate to within a few lines because I read those blocks by range, not by grep.
