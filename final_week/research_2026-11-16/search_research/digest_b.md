# Research on the search step: digest of group b

## Topic agentic-docs: Agentic search (LLM-driven grep, glob, read loops) versus vector retrieval, and a bounded form for a local 27B model with 16K context

**Best idea:** Add a no-LLM exact-name grep channel over the 45 to 70 doc files that returns whole sections with the page path, and merge it with the dense results. Then, if the no-LLM test shows misses, add one bounded LLM round that picks sections by name from a heading map.

### Bounded two-round 'map, then open' search [candidate]

- What: Round 1: the LLM sees a short list of page names and headings (the map) plus the story. It picks sections by name. Round 2: the tool returns those sections whole. Optional round 3: the LLM asks for one more section. Hard limit on rounds and tokens.
- Change here: Add a heading map (about 1,500 to 2,500 tokens for 45 to 70 files) before step 3. Replace the dense top 5 with sections the LLM names. Keep dense plus rerank as a fallback and as a second source of candidates.
- Small corpus: Yes. 45 to 70 files fit in a heading map. This is the size where a map works best. | Exact names: Partly. The LLM can match a name in a heading. Names inside section bodies are not in the map. Combine with method 2.
- One Mac: Uses the same 27B model through Ollama. The map plus story is about 3K to 4K tokens, which fits 16,384. Slow part is one extra LLM call, about 10 to 30 s on Apple silicon (my estimate, no source).
- Build: 6 to 8 | Run cost: 1 to 2 extra LLM calls per story (one is enough), about 3K to 4K extra input tokens
- Risks: Weak models may pick generic pages and miss the right one. Headings alone may hide the setting name. The LLM can pick the same-word component page (truststore of adapter), so show the page path in the map. No evidence found for 27B quality here.
- Test with no LLM: Replace the LLM with a stand-in: select sections by BM25 or by a hosted model once, then count how many of the 100 answer-key names appear in the returned text within 3,000 to 6,000 tokens. Also measure the share of returned text from pages not named in the key. Hosted model tests give an upper bound for the 27B.
- Why: Cheap, bounded, fits 45 to 70 files, and fixes wrong-page picks if the map is good. Evidence is from hosted models and other data. Test with a hosted model first.
  - Evidence (2026): A link to a compact page index cut failed page fetches by agents (404s per task 2.23 for HTML to 0.11 for markdown plus index) and used fewer tokens than inlining the whole index. Accuracy stayed in the mid to high 90s for every format. | 2,400 runs; 404s per task 2.23 to 0.11 | 20 documentation sites, 5 questions each, Claude Code and Codex with hosted frontier models; compares page formats, not search methods | Mintlify: llms.txt agent benchmark | https://www.mintlify.com/blog/llms-txt-agent-benchmark
  - Evidence (2026): Agentic navigation over documents beat one-shot RAG on long documents. A search summary reports 46% against 6% on DocFinQA and 26.7% against 86% on FinanceBench (vendor claim). I could not read the ACL paper text, and the Mistral page only through a search snippet. | 46% vs 6% (DocFinQA); 26.7% to 86% (FinanceBench) | Financial long documents, hosted frontier models, not code, not Markdown docs, no local 27B | Mistral: agentic search (and ACL 2026 industry paper 133) | https://mistral.ai/news/agentic-search

### Deterministic name grep on the docs, with the enclosing section returned [strong candidate]

- What: A script, not an LLM, takes exact names from the story (quoted words, camelCase, kebab-case, dotted keys, UPPER_CASE) and greps the docs for them. Each hit returns its whole section and the page title. Then it merges with the dense results.
- Change here: Add a lexical channel beside dense search. Extract names from the story text and criteria. Grep the 45 to 70 files, map each hit line to its chunk, and rank by name count. Show page path in each passage to separate components.
- Small corpus: Yes. Grep over 1 MB is instant. It was made for this size. | Exact names: Yes. It is the best fit for exact names. It fails for stories with no literal name in them, so keep dense search.
- One Mac: Pure Python, no model. Milliseconds.
- Build: 3 to 5 | Run cost: 0 LLM calls, under 1 s
- Risks: More distractors: a common word like 'truststore' hits many pages. Limit to rare tokens (low document frequency) and rank by rarity. Template source with macros may hide names.
- Test with no LLM: For each of the 15 stories, extract names from the story only, run the grep, and count answer-key names present in the top 6,000 tokens. Compare with the current 87, 46 and 31 of 100. Also count tokens from pages not in the key.
- Why: No LLM, tiny build, directly aimed at exact names. Evidence is indirect (other data) but the logic is firm and the no-LLM test is exact.
  - Evidence (2025): Semantic search added to grep raised answer accuracy by 12.5% on average (6.5% to 23.5% by model). Best results came from both tools together. | +12.5% (range 6.5 to 23.5) | Cursor Context Bench, offline questions on codebases, hosted models, agent with grep versus agent with grep plus semantic search; no sample size given | Cursor: Improving agent with semantic search | https://cursor.com/blog/semsearch
  - Evidence (2026): With results given inline, grep beat vector search in all 10 model and harness pairs, for example 93.1 against 83.6 and 86.2 against 62.9 (small model). Authors say vector fails with topical false friends, and grep fails when the agent never guesses the right word. | grep 86.2 vs vector 62.9 (Flash-Lite, Chronos, inline) | 116 LongMemEval questions (chat memory, not code), 5 hosted models, 4 harnesses | Is Grep All You Need? How Agent Harnesses Reshape Agentic Search | https://arxiv.org/html/2605.15184v1

### Repair the code agent: inline hits with context, no tests, enclosing scope [candidate]

- What: Keep an LLM or script that greps code, but change delivery. Skip test files. Return the matched line with 10 to 20 neighbour lines or the enclosing function or class. Put results straight into the prompt. Cap rounds at 2.
- Change here: Change step 4: exclude test paths, use grep -C or a scope finder, rank hits by exact story names first, and cap the total code tokens. Optionally run one second round with names found in round 1.
- Small corpus: Applies to the code repositories (12,000 to 100,000+ files), not the docs. | Exact names: Yes for names in the story. The weak part is patterns the 3-pattern LLM guesses.
- One Mac: grep is native. A scope finder can use tree-sitter (small Python package, CPU).
- Build: 4 to 8 | Run cost: Same LLM call as today, plus under 2 s of grep
- Risks: Larger snippets use tokens that docs need. A budget split (for example 4,000 docs, 1,500 code) is required. Names common in code give noise.
- Test with no LLM: Take names from the answer keys that are code names. Count how many appear in code hits with and without test filtering and context lines. Measure share of hits in test files (now 43 of 100).
- Why: Targets two measured faults (test hits, no neighbours). Evidence on delivery is indirect. Code hits matter less than docs for the 3 products.
  - Evidence (2026): Giving search results inline in context beat writing them to files for the model to read: for GPT-5.4 in Codex grep fell from 93.1 inline to 55.2 programmatic. Same backbone scored 93.1 or 76.7 depending on the harness. | 93.1 to 55.2; 93.1 vs 76.7 | 116 LongMemEval questions, hosted models; not code | Is Grep All You Need? How Agent Harnesses Reshape Agentic Search | https://arxiv.org/html/2605.15184v1
  - Evidence (2026): Logged coding-agent search runs missed every gold file on 27 to 35% of samples. Retrieval-derived starting context gave higher file F1 and less later exploration than random context. | 27 to 35% total miss | Agent Retrieval Bench, 427 samples, 25 repositories, file-level retrieval for coding agents; abstract only | Agent Retrieval Bench | https://arxiv.org/abs/2607.24882v1

### Repo map or outline for the code side (symbol index) [weak]

- What: Build a compact list of files with their class and function names (as Aider does). Give the LLM or the script this map to find where a named setting or class lives. It shows structure, not whole files.
- Change here: Replace blind grep patterns with a map lookup: match story names to symbols, then return those definitions with context. Build the map once per repo with tree-sitter and cache it.
- Small corpus: Made for large repos. Fits the code side, not the docs. | Exact names: Yes for symbol names. Settings in config files or YAML need extra parsing.
- One Mac: CPU only, tree-sitter packages, minutes to index 100,000 files.
- Build: 8 to 12 | Run cost: 0 to 1 LLM call; seconds
- Risks: Build cost near the 10 hour line. Five languages need five parsers. Gain is likely on code names, which are a smaller part of the keys.
- Test with no LLM: Count code names from the answer keys that the map resolves to a definition from story names alone.
- Why: Costly for the gain. Docs are the main fault. Do it only if the code names in the keys are many.
  - Evidence (2026): RepoMap had the best context yield at an 8K token budget. No single method won: embedding models led on MRR and Recall@20, and winners changed by task. | best yield at 8K tokens (exact value not read) | Agent Retrieval Bench, 392,000 files, file-level retrieval; abstract only | Agent Retrieval Bench | https://arxiv.org/abs/2607.24882v1

### Open-ended ReAct search loop (grep, glob, read) by the 27B model [not for this tool]

- What: The LLM calls search tools many times and decides when to stop, as Claude Code does.
- Change here: Replace steps 3 and 4 with a free loop of 5 to 15 tool calls that fills the context with what the LLM reads.
- Small corpus: Not needed for 1 MB of docs. It is made for large code. | Exact names: Yes, but it also loops and drifts. No exact name guarantee.
- One Mac: A 27B with 16,384 tokens fills quickly: each read of a section costs 500 to 1,700 tokens, so 5 to 8 reads fill the window. Local tool-calling failures (loops, bad JSON) are reported only in informal blogs.
- Build: 12 or more | Run cost: 5 to 15 LLM calls, 1 to 5 minutes per story on a Mac (my estimate)
- Risks: Loops, shallow search, context overflow, silent wrong answers. Many more distractor reads.
- Test with no LLM: Cannot be tested without an LLM. Needs a hosted model run with logging of tool calls.
- Why: Mixed evidence, high cost, and the 16K window and local 27B are against it. Use bounded rounds (method 1) instead.
  - Evidence (2026): On repository code QA, deep agentic search scored 46.2% against 65.2% for semantic search, cost more than twice per correct answer, and 41.8% of its failures were silent hand-off errors. Abstract only. | 46.2% vs 65.2%; 41.8% of failures | SWE-QA, Python repositories, planner and subagent design; models not read | Deep Agentic Search for Repository-Level Code Question Answering | https://arxiv.org/abs/2608.01507
  - Evidence (2026): Opposite result: agents beat standard RAG on SWE-QA (OpenHands 70.79 with GPT-5.1). Weaker model Haiku 4.5 scored 55.2 grep against 44.0 vector, authors guess weaker models refine queries less well but did not measure it. | 70.79 (OpenHands); 55.2 vs 44.0 | SWE-QA v2, 720 questions, 15 Python repos; LongMemEval for Haiku | SWE-QA: Can Language Models Answer Repository-level Code Questions? | https://arxiv.org/pdf/2509.14635

Key claims:
- [high] Semantic search plus grep beat grep alone by 12.5% on average (6.5 to 23.5% by model) in an offline codebase question test; best results use both | +12.5% | https://cursor.com/blog/semsearch
- [high] Inline grep beat vector in all 10 model and harness pairs on chat-memory QA (for example 86.2 vs 62.9 for a small model), but file delivery reversed 5 of 10 pairs. Delivery and harness matter as much as the search method. Not code data. | 10 of 10 inline; 5 of 10 reversed | https://arxiv.org/html/2605.15184v1
- [high] Deep agentic search scored 46.2% against 65.2% for semantic search on repository code QA, at more than twice the cost per correct answer; 41.8% of failures were silent hand-off errors (abstract only) | 46.2 vs 65.2 | https://arxiv.org/abs/2608.01507
- [medium] Agent Retrieval Bench: no method wins; RepoMap gave the best yield at 8K tokens; logged agent runs missed every gold file on 27 to 35% of samples | 27 to 35% miss | https://arxiv.org/abs/2607.24882v1
- [medium] A compact page index link cut failed fetches from 2.23 to 0.11 per task and used fewer tokens than inlining it, with accuracy in the mid to high 90s in every format (hosted models, 2,400 runs) | 2.23 to 0.11 404s per task | https://www.mintlify.com/blog/llms-txt-agent-benchmark

Notes: Looked for: head-to-head grep agent versus vector on code and docs (found only mixed results, mostly hosted models and Python or chat data); costs in calls and tokens (almost none reported with numbers; Is Grep paper reports none, Deep Agentic paper gives only "less than half the cost per correct answer"); small local model results (found only informal blogs on loops and bad tool calls, no controlled test with a 27B model and 16K context); evidence for the bounded map-then-open design with a local model (not found). Not read in full: Deep Agentic paper (abstract only), Agent Retrieval Bench (abstract only), ACL 2026 industry paper (PDF unreadable), Mistral, Snowflake MADQA (403), Augment post (no numbers; it says grep and find were enough on SWE-bench Verified, whose repos are small). Claims that Claude Code dropped vector search came from blogs only, no primary source found. The Zansara blog (Django: vector about 60%, grep agent about 68%) is one informal test, no models named. Handling of 'same word in a different component': no study measures it; the only support is the Is Grep paper noting vector false friends. My fix (show page path, rank by rare tokens) is likely, not shown. Build hours and Mac timings are my estimates.

## Topic distractors: Keeping wrong-component (distractor) passages out of the prompt

**Best idea:** Give every chunk a page title, heading path and component label (in both dense and BM25 indexes), then run one LLM grader with a component-aware rubric that always keeps the top reranked passages, so wrong-component passages are demoted before generation and recall is guarded. Use Provence-style sentence pruning only to pack more pages into the same 3,000 to 6,000 tokens, and test every step first with the answer keys (names kept, share of non-key text) before any generation.

### Component and page labels on every chunk (contextual headers plus a scope filter) [strong candidate]

- What: Before indexing, add a short header to each chunk: page title, heading path and the component it describes (server, adapter, CLI). At query time, find the story's component and down-rank or drop chunks of other components. A passage about an adapter option then cannot pose as a server passage.
- Change here: Ingestion: put page title and heading path in front of the text that is embedded and BM25-indexed. Add a component field per file or section (path rules, or one LLM call per file, once). Query: map the story to components; penalise or drop mismatches.
- Small corpus: Yes. It works at any size. For 45 to 70 files the labels can be checked by hand. | Exact names: Yes. It keeps BM25 and dense search and only adds labels, so exact-name matching stays. A header with the component name also makes 'truststore (adapter)' differ from 'truststore (server)' in both indexes.
- One Mac: Yes. No new model at query time. Label building can use the local LLM once per file (45 to 70 calls).
- Build: 4 to 6 | Run cost: 0 to 1 small LLM call per story (story to component). Index time only: about 70 labelling calls.
- Risks: Wrong label drops a needed passage (hard filter). Use a soft penalty first. Pages that cover several components need section-level labels. Does not help if the distractor is in the right component but the wrong feature.
- Test with no LLM: Re-run the answer-key script: names found in top-k, and share of retrieved text from pages or components not named by the key, with and without headers and with soft and hard component filter. Compare at equal token budget.
- Why: Cheap, no new model, aimed at the exact fault (same words, other component). Gain on this corpus is not measured; the 35 to 67% is other data. Label errors are the risk.
  - Evidence (2024): Adding a short situating context to each chunk before embedding and BM25 cuts failed top-20 retrievals | 5.7% to 3.7% (35% less) with contextual embeddings; to 2.9% (49% less) with contextual BM25; to 1.9% (67% less) with reranking | Several datasets incl. codebases, fiction, arXiv and science papers; Gemini text-004 embeddings, top 20 chunks, Cohere reranker over top 150; baseline is plain chunks. Vendor blog, not peer reviewed; context made by Claude 3 Haiku. | Introducing Contextual Retrieval | https://www.anthropic.com/news/contextual-retrieval
  - Evidence (2024): Entity disambiguators in titles help the LLM separate same-name entities (I read only a search-result summary, not the paper text) | no number read | Entity-ambiguity study of generated biography text (arXiv 2402.05629) | Search summary of arXiv 2402.05629 | https://arxiv.org/html/2402.05629v4

### LLM relevance grader on a component-aware scale (pointwise or one listwise call) [candidate]

- What: A small LLM reads the story and all candidate passages and gives each a grade from 1 (unrelated) to 5 (essential). The rubric asks: same component and feature as the story? Passages below the cut are dropped. Top reranked passages are kept regardless, to protect recall.
- Change here: Between rerank and prompt: one grading call over about 15 to 20 candidates (docs and code hits). Rubric names component, feature and 'same words, other component = grade 1'. Keep the top 2 by rerank always. Fill the freed budget with next-best pages.
- Small corpus: Yes. It works on any candidate list; with 15 to 20 candidates the cost is small. | Exact names: Indirect. It does not search, so it cannot find a name. It can keep a passage that holds an exact name if the rubric says to keep a passage that defines a name from the story.
- One Mac: Yes, with the same 27B model through Ollama, but slow: expect tens of seconds for a long listwise prompt (my estimate, not measured). A 7B to 8B model of another family is faster and weaker. 16k context holds about 15 passages of 300 tokens.
- Build: 5 to 8 | Run cost: 1 extra LLM call per story (listwise), or 15 to 20 short calls (pointwise). Likely 10 to 40 s locally.
- Risks: Recall loss: about 1 question in 25 lost a needed chunk in the only measure found. The grader may share the generator's blind spots, so use a different model family. Over-pruning leaves few passages. The grader can be fooled by the same distractor words.
- Test with no LLM: Not fully. Use the 15 answer keys with a grader call (a hosted model is fine): names kept versus names in candidates (recall loss), and share of dropped text from non-key pages. A cutoff sweep gives a recall-versus-compression curve.
- Why: Targets the fault directly and has the best published recall-versus-drop curve, but that data is a vendor blog. Needs a recall guard. Local speed and recall loss on this corpus are unknown.
  - Evidence (2025): A cheap LLM grader on a 5-level scale drops many chunks and keeps most needed ones; it beat rerank-score cutoffs and plain LLM selection | about 68% of chunks dropped, about 96% of needed chunks kept; at 98% recall only about 30% or more dropped, against 7% for top-N truncation; about 0.7 s extra per query | One vendor's production support questions, about 15 chunks per query, undisclosed small hosted model. Blog post, not peer reviewed, sample size not given. | How we taught a small LLM to throw away 68% of our RAG context | https://kapa.ai/blog/how-we-prune-rag-context
  - Evidence (2025): One hard distractor added to the gold passage lowers answer accuracy; an LLM can score distraction from one passage with one forward pass | Llama-3.2-3B 82.6 to 71.5; Llama-3.1-8B 80.6 to 73.9; Llama-3.3-70B 81.1 to 75.2 (6 to 11 points, p<0.01) | Natural Questions (1,926 queries after filtering), exact-match accuracy, gold only versus gold plus one hard distractor; also PopQA, TriviaQA, WebQA | The Distracting Effect: Understanding Irrelevant Passages in RAG | https://arxiv.org/html/2505.06914

### Sentence-level pruning with Provence (a trained pruner and reranker) [candidate]

- What: A 430M-parameter model reads the story and one passage and keeps only the sentences that matter for it. It also gives a rerank score. It cuts text inside a passage; it does not remove a whole off-topic page by itself.
- Change here: After retrieval, run Provence on each candidate with the story as the query (long pages split to 512 tokens). Keep pruned text at threshold 0.1 (conservative). Use the freed tokens to add more pages, or a neighbour section. Never prune code hits.
- Small corpus: Yes. It works one passage at a time, so corpus size does not matter. | Exact names: Unknown. A sentence that holds a setting name and default is kept if it matches the story. It was trained on Wikipedia QA, English only, never on config docs or macro templates. Risk of cutting the defining sentence.
- One Mac: Yes. 430M parameters, CPU or Apple GPU through transformers with trust_remote_code. Paper: 25 s for 50 samples on GPU. The model page gives a non-commercial licence (two variants listed), fine for a thesis. Max 512 tokens.
- Build: 4 to 6 | Run cost: No LLM call. About 0.1 to 0.5 s per passage on CPU (my estimate).
- Risks: A distractor sentence that shares words with the story is kept (pruning is by relevance, not by component). A needed sentence can be cut. Template macros may confuse it. It may hide the context that the per-passage note step needs.
- Test with no LLM: Yes. For each story: names from the key found before and after pruning at fixed thresholds; tokens before and after; names per 1,000 tokens. Then refill the budget with extra pages and re-count names found.
- Why: Real, local, cheap, good at budget packing (about 60% fewer tokens at no loss on QA data). It does not remove wrong-component text. Its value here is to fit more pages in 3,000 to 6,000 tokens.
  - Evidence (2025): Provence prunes about half to three quarters of context with little or no accuracy loss | NQ: full context 71.8, Provence 72.3 to 72.6 at 62 to 76% compression; HotpotQA 57.0 vs 54.8 to 56.7 at 66 to 84%; TyDi QA 73.9 vs 70.2 to 73.6 | English QA, LLM-judged, DeBERTa-v3-large trained on MS MARCO and NQ; top-5 passages, threshold 0.1 or 0.5; baseline is unpruned context | Provence: efficient and robust context pruning for retrieval-augmented generation | https://arxiv.org/html/2501.16214
  - Evidence (2025): Other compressors lose more on the same test | NQ: LLMLingua2 59.5 at 74% compression; LongLLMLingua 61.3 at 69%; RECOMP extractive 70.6 at 44%; Provence 72.3 to 72.6 | Same Natural Questions setup as above | Provence: efficient and robust context pruning for retrieval-augmented generation | https://arxiv.org/html/2501.16214

### Calibrated score cut-off and abstention on weak evidence [weak]

- What: Turn raw reranker scores into a comparable scale (sigmoid, or relative to the top score). Keep a passage only above a cut set on the 15 labelled stories. If no passage is strong, say so in the prompt so the LLM writes generic requirements and does not invent product facts.
- Change here: Replace the fixed 'top 5 with cosine 0.4' rule: use cross-encoder logits, sigmoid, then keep passages within a margin of the best one and above a floor. Pass a 'weak evidence' flag when all are below the floor.
- Small corpus: Yes, and it is the only tuning needed; but 15 labelled stories is a thin sample for a cut-off. | Exact names: No effect on matching. The ms-marco MiniLM scores query-passage match; a same-word wrong-component passage can score high.
- One Mac: Yes. No new model.
- Build: 2 to 3 | Run cost: None.
- Risks: A score cannot tell 'same words, other component'; it is weak against this fault. An over-tight cut drops needed text; the 0.7 threshold bug of this project came from exactly this. The prompt already writes notes per passage, so the flag adds little.
- Test with no LLM: Yes. Sweep the cut-off on the 15 keys: names kept versus passages kept, and share of non-key text. Use leave-one-product-out to avoid tuning on the test.
- Why: Cheap and safe to try, but a score cannot see the component. Do it as hygiene (sigmoid plus margin), not as the distractor fix. The sufficiency numbers come from QA, not from this task.
  - Evidence (2024): With insufficient context LLMs often still answer; abstaining on a sufficiency signal improves the share of correct answers | hallucination with insufficient context 15.4% (GPT-4o) to 40.4% (Gemini 1.5 Pro); selective generation +2 to 10% correct among answered | FreshQA, Musique-Ans, HotpotQA (500 each), context cut to 6,000 tokens; sufficiency rater Gemini 1.5 Pro 93% accurate on 115 hand-labelled cases | Sufficient Context: A New Lens on Retrieval Augmented Generation Systems | https://arxiv.org/html/2411.06037
  - Evidence (2024): A query-dependent mapping of cosine scores allows one global cut-off with a small recall loss (abstract only; no numbers read) | no number read | MS MARCO and one retailer's product search, plus an online A/B test | Relevance Filtering for Embedding-based Retrieval | https://arxiv.org/abs/2408.04887

### NLI entailment filter (drop passages that do not entail the answer) [not for this tool]

- What: An NLI model (for example BART-large, 407M) checks whether a passage supports the question and its answer. Passages that do not entail are dropped before generation.
- Change here: Needs a hypothesis. A story has no single answer to test, so one would test 'passage supports a security statement about this story'. This is vague and weak.
- Small corpus: Works at any size, but needs a testable answer; this task has none. | Exact names: No. Entailment judges meaning, not names.
- One Mac: Yes, 407M model on CPU.
- Build: 3 to 5 | Run cost: About 20 short NLI calls per story, under 5 s on CPU (my estimate).
- Risks: High recall loss (evidence above). Background documentation does not 'entail' a requirement, so many useful passages are dropped. Does not detect a wrong component.
- Test with no LLM: Yes: names kept after the filter against the keys. I expect a large loss.
- Why: Measured to lose the gains it protects (2WikiMQA 53.1 to 39.0). Documentation passages rarely entail a story. A grader with a component rubric does the same job better.
  - Evidence (2023): An NLI filter stops harm from irrelevant context but throws away useful passages | 2WikiMQA 53.1 (plain retrieval) to 39.0 (NLI filter), no-retrieval 32.0; NQ 40.6 to 37.0; StrategyQA 59.6 to 66.2 | Llama-2-13B few-shot, Google top-1 passage, EM/F1; the paper notes 83% of 2WikiMQA examples fall in the low-entailment bin where retrieval still helped | Making Retrieval-Augmented Language Models Robust to Irrelevant Context | https://arxiv.org/html/2310.01558

### Token-level or abstractive compression (LLMLingua-2, RECOMP abstractive) [not for this tool]

- What: A model drops tokens, or writes a short summary, so the prompt is shorter. LLMLingua-2 labels each token keep or drop. RECOMP abstractive writes a summary of the passages.
- Change here: Would compress the 3,000 to 6,000 token block before generation. Not suited: names, defaults and macro text must stay exact.
- Small corpus: Not needed: the block is already only 3,000 to 6,000 tokens. | Exact names: No. Token dropping or summaries can change or lose names and numbers; an abstractive summary may state a wrong fact.
- One Mac: LLMLingua-2 yes (XLM-RoBERTa-large size). RECOMP abstractive needs a trained T5-size model per task; no off-the-shelf version found for this task.
- Build: RECOMP: 10 or more (needs training data); LLMLingua-2: 2 to 3 | Run cost: Under 1 s for LLMLingua-2; RECOMP abstractive adds a generation step.
- Risks: Loses exact names and defaults. Adds a summary step that can invent facts. No training data for RECOMP.
- Test with no LLM: Yes: names kept after compression against the keys.
- Why: The tool needs exact names and defaults kept word for word. Token dropping and summaries break that, and the prompt budget is not the main fault.
  - Evidence (2025): Token-dropping compressors lose accuracy at high compression on QA, while a sentence-level pruner does not | NQ: LLMLingua2 59.5 at 74% compression, against 71.8 for full context | Natural Questions, top-5 passages, LLM-judged, from the Provence paper's comparison | Provence: efficient and robust context pruning for retrieval-augmented generation | https://arxiv.org/html/2501.16214
  - Evidence (2023): RECOMP can compress retrieved text to about 6% with minimal loss and can return an empty string when the text is irrelevant (abstract; per-dataset numbers not read) | compression as low as 6% | Language modelling and open-domain QA, summarisers trained per task | RECOMP: Improving Retrieval-Augmented LMs with Compression and Selective Augmentation | https://arxiv.org/abs/2310.04408

Key claims:
- [high] One hard distractor added to the gold passage lowers answer accuracy by 6 to 11 points on every model tested (NQ, 3B to 70B, exact match, p<0.01). | Llama-3.2-3B 82.6 to 71.5; Llama-3.3-70B 81.1 to 75.2 | https://arxiv.org/html/2505.06914
- [high] Related but non-answering passages hurt far more than random ones; random text even raised accuracy (gold-only Llama2 0.564; one near distractor 0.428; random docs up to +35%). | 0.5642 to 0.4283 with one distractor | https://arxiv.org/abs/2401.14887
- [medium] A small LLM grader on a 5-level scale dropped about 68% of chunks and kept about 96% of needed ones; at 98% recall only about 30% or more could be dropped (vendor data, not peer reviewed). | 68% dropped, 96% recall kept | https://kapa.ai/blog/how-we-prune-rag-context
- [medium] Prepending a short context to each chunk before embedding and BM25 cuts failed top-20 retrievals by 35% (embeddings), 49% (plus BM25), 67% (plus reranking). Other data, vendor blog. | 5.7% to 1.9% failure | https://www.anthropic.com/news/contextual-retrieval
- [high] Provence (430M, local) prunes 62 to 76% of tokens with NQ score 72.3 to 72.6 against 71.8 full context; LLMLingua2 gets 59.5 at 74%. | 72.3 to 72.6 vs 71.8 | https://arxiv.org/html/2501.16214
- [medium] The NLI filter removes the harm of noise but also the gain: 2WikiMQA 53.1 with plain retrieval, 39.0 with the filter. | 53.1 to 39.0 | https://arxiv.org/html/2310.01558

Notes: Looked for and not found: any published test of these filters on technical product documentation or configuration docs, or on code plus docs; any measure of recall loss from an LLM grader on documentation (only the vendor blog gives one, with undisclosed data); any test of Provence on config text or macro templates (trained on MS MARCO and NQ, English only); any paper that tests component-level metadata filters for same-word passages. I did not read the full text of RECOMP, CRAG, Chain-of-Note, ChunkRAG or the Cosine Adapter paper (abstracts or search summaries only), so I give no per-dataset numbers for them. Chain-of-Note (per-passage reading notes, reported +7.9 EM with fully noisy documents, a trained 7B model, from a search summary) is already in the fixed prompt, so it is not a new method; its note step comes after the passage is in the prompt, so it cannot free tokens. CRAG's evaluator is a trained small model with a web fallback; not suited here. Reranker calibration advice on blogs is anecdotal; I gave it no weight. Build-hour, local speed and run-time cost figures are my estimates. Provence's model page lists two licences (both non-commercial); fine for a thesis, check before any release. The Power of Noise numbers (Llama2, Phi-2, Falcon, MPT at 2.7 to 7B, Natural Questions, 100-word Wikipedia passages) are small-model results on other data.

## Topic mac: Local embedding and reranking models on an Apple Silicon Mac (late 2026)

**Best idea:** Put a Qwen3-Reranker (0.6B first, 4B if time allows) at Q8 behind a hybrid BM25 plus long-context-dense candidate pool of 50 to 100 whole sections, and fill the 3,000 to 6,000 token budget from that ranking. Measure each step by name recall on the 15 answer keys with no LLM before any generation run.

### Qwen3-Reranker (0.6B or 4B) as the second stage, served by llama.cpp [strong candidate]

- What: A small LLM reads the query and one passage together and gives a relevance score. It replaces the old MiniLM cross-encoder. It reads up to 32K tokens, so long sections are not cut. It takes a task instruction.
- Change here: Replace ms-marco-MiniLM with Qwen3-Reranker. Raise the candidate pool to 50 to 100 (dense plus BM25). Run it with llama-server --reranking or in Python. Rerank whole sections, then pack the best into the token budget.
- Small corpus: Yes. A reranker needs no index and works at any corpus size. The gain is shown on large benchmarks; for 45 to 70 files it is only likely. | Exact names: Partly. It sees the exact tokens, so a passage with the name can score high. It can still rank a same-word distractor high. Test it.
- One Mac: Q4_K_M files: 0.6B about 0.4 GB, 8B about 4.7 GB (community uploads, not checked). 4B is about 2.5 GB. Ollama has no native rerank API (issue 4510 is closed with no linked change); use llama-server or sentence-transformers. No Mac speed number found. Likely: 0.6B scores 100 passages of 500 tokens in a few seconds, 4B in tens of seconds. Measure it.
- Build: 4 to 6 | Run cost: No LLM calls. Roughly 2 to 30 s per story for 100 candidates (estimate, unmeasured). Runs in a second llama-server next to the 27B model; 4B Q4 needs about 3 GB plus cache.
- Risks: Some community GGUF conversions give wrong scores (near 0 for all); check that scores separate. A better reranker may rank distractor pages higher if the query is vague. A fork build was needed at first for some cards.
- Test with no LLM: For each of the 15 stories, build the candidate pool, rerank, pack to 3,000 and 6,000 tokens, and count the answer-key names in the packed text. Count off-key pages. Compare MiniLM, 0.6B and 4B.
- Why: Best-evidenced, cheap swap, long input, runs through llama.cpp. It fixes the ranking step but not the recall of the candidate pool. Gain here is unproven.
  - Evidence (2025): Qwen3-Reranker beats BGE-reranker-v2-m3 and gte/jina rerankers on text and code retrieval; 4B is about equal to 8B on English retrieval | MTEB-R: 0.6B 65.80, 4B 69.76, 8B 69.02, BGE-v2-m3 57.03. MTEB-Code: 0.6B 73.42, 4B 81.20, BGE 41.38 | Public retrieval benchmarks, top-100 candidates from Qwen3-Embedding-0.6B, Qwen's own report; baseline is other rerankers, not MiniLM | Qwen3 Embedding blog, reranker table | https://qwenlm.github.io/blog/qwen3-embedding
  - Evidence (2026): llama.cpp server has a rerank endpoint (/rerank, /v1/rerank; Jina and TEI request formats). Decoder rerankers such as Qwen3 have no ubatch input limit; BERT-style ones must fit it | scores 0 to 1; no speed number | Official server README | llama.cpp server README | https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md

### Better first-stage embedder with long input: Qwen3-Embedding-0.6B/4B, EmbeddingGemma-300M, bge-m3 [candidate]

- What: A newer embedding model replaces all-mpnet-base-v2. Mpnet reads only 384 pieces. These read 2K to 32K tokens, so the end of a long section is not lost. Some take an instruction prefix for the query.
- Change here: Re-embed the docs with the new model. Use the story text with the model query prefix. Keep chunks at page or section level. Use the result as one input list beside BM25, not as the only list.
- Small corpus: Yes for model size. Gains on big benchmarks may be small for 50 files; the main gain here is no truncation at 384. | Exact names: Weak by itself. Dense models blur exact option names. Use with BM25.
- One Mac: Ollama serves embeddinggemma and Qwen3-Embedding through /api/embed (docs name embeddinggemma; Qwen3 tags seen in guides). Qwen3-Embedding-4B GGUF Q4_K_M 2.5 GB, Q8_0 4.28 GB. 0.6B is about 0.4 to 0.6 GB. 1 to 2 MB of text is about 300K to 600K tokens: likely seconds to a few minutes on Apple GPU for 0.3 to 0.6B, a few minutes for 4B (estimate; no measured Mac embedding speed found).
- Build: 3 to 5 | Run cost: None per story except one query embed. One-time index build per product.
- Risks: Query prefix errors lower quality silently. Ollama embedding output depends on num_ctx. A stronger dense model still gives same-word distractors. Mpnet cosine 0.4 threshold does not transfer; re-tune it.
- Test with no LLM: Embed sections with mpnet and the new model. For each story, rank sections and measure recall of answer-key names at top 5 and top 10 and share of off-key pages.
- Why: Real and cheap fix for the 384 cut-off. Gain over mpnet on this data is only likely, not shown. Should feed a hybrid, not replace BM25.
  - Evidence (2025): Qwen3-Embedding is stronger than older small embedders and supports 32K context and instructions | MTEB English v2: 0.6B 70.70, 4B 74.60, 8B 75.22 | MTEB English v2 mean task score, Qwen's report; no mpnet baseline read | Qwen3 Embedding technical report | https://arxiv.org/pdf/2506.05176
  - Evidence (2025): EmbeddingGemma 300M has 2,048-token context; quantized versions lose little | MTEB English v2 69.67 full; Q8_0 69.49; Q4_0 69.31. MTEB Code 68.76; Q4_0 67.99 | MTEB, Google quantization-aware checkpoints | EmbeddingGemma model card | https://huggingface.co/google/embeddinggemma-300m

### Code-aware embedder for the code side: jina-code-embeddings 0.5B or 1.5B [weak]

- What: An embedding model trained on code and docs pairs. It matches a natural-language query to a code chunk. It reads 32K tokens.
- Change here: Index code chunks (a function or file window found by the grep hits, with neighbour lines), not only one-line hits. Embed the story with the nl2code prefix. Rank the chunks and drop test files.
- Small corpus: Not made for it. A repo of 12K to 100K files is too big to embed fully in a short run; use it only on grep candidate files. | Exact names: No. Exact names are better found by grep. Use it to rank, not to find.
- One Mac: 0.5B about 1 GB at fp16. GGUF 1 to 4 bit builds exist. Licence seen in one search result: CC-BY-NC-4.0 (not verified here; fine for thesis, check).
- Build: 8 to 12 | Run cost: Embed a few hundred code windows per story: seconds to tens of seconds.
- Risks: More build work. Can pull in more test files and wrong-component code that looks similar. Benchmarks are about code search, not about finding config facts.
- Test with no LLM: Take answer-key names that live in code. Check if the ranked windows hold them with the new method versus the first 3 grep lines.
- Why: Evidence is on code benchmarks only. Grep with context lines and test-file filter is cheaper and fits exact names better. Try only after that.
  - Evidence (2025): Code embedder beats a general embedder of similar size on code retrieval | MTEB Code avg: jina 0.5B 78.72, 1.5B 78.94, Qwen3-Embedding-0.6B 74.69 | 25 code benchmarks, Jina's own table; not security or product-doc queries | Jina Code Embeddings: SOTA Code Retrieval at 0.5B and 1.5B | https://jina.ai/news/jina-code-embeddings-sota-code-retrieval-at-0-5b-and-1-5b

### BGE-M3 sparse plus dense (and multi-vector) in one model [candidate]

- What: One 8K-context model gives a dense vector and a learned word-weight (sparse) vector for each text. The two scores are added. It gives lexical matching of exact terms inside the same index.
- Change here: Index sections with bge-m3 (FlagEmbedding package). Score with dense plus sparse weights, then rerank. It can stand in for or add to BM25.
- Small corpus: Yes, sparse part needs no large corpus. | Exact names: Better than dense. Still plain BM25 is likely as good for names; learned sparse is not shown to beat it on option names.
- One Mac: About 0.57B (size not on card; known as XLM-R large). GGUF exists (Q4_K_M cosine 0.98 versus f16, Q8_0 0.999; one SciFact nDCG@10 0.6458). Sparse and multi-vector heads need the Python package, not Ollama.
- Build: 4 to 6 | Run cost: None per story.
- Risks: Extra dependency. Gain over BM25 beside a dense model is likely small. Distractors with same word stay.
- Test with no LLM: Compare BM25+mpnet, BM25+bge-m3 dense, bge-m3 dense+sparse on the 15 stories by name recall at 3,000 and 6,000 tokens.
- Why: Evidence fits long text and lexical need, but the numbers are secondary and from other data. BM25 already on the main list may cover most of the gain.
  - Evidence (2024): Dense plus sparse beats dense alone, most on long documents | MLDR nDCG@10: dense 52.5, sparse 62.2, dense+sparse 64.8, all three 65.0. MIRACL dense 67.8, all 70.0 | Multilingual long-document and Wikipedia benchmarks; figures from a secondary summary of the paper, not checked; the model card shows them only as images | emergentmind BGE-M3 summary | https://www.emergentmind.com/topics/bge-m3

### Small ColBERT late-interaction models (answerai-colbert-small, mxbai-edge-colbert) [weak]

- What: Each word piece gets its own vector. The query matches word by word (MaxSim). This keeps exact terms better than one vector per chunk. A 33M model is very small.
- Change here: Index passage-size pieces (a paragraph or a definition) with a ColBERT model through PyLate. Use as a third list or as the reranker before the cross-encoder. Gives passage-level hits inside a section.
- Small corpus: Yes. Index is small for 1 MB of text. | Exact names: Better than one-vector dense, still unproven for option names.
- One Mac: 33M parameters: fast on CPU or MPS (no number found). Python via PyLate; not in Ollama or llama.cpp.
- Build: 6 to 8 | Run cost: None per story.
- Risks: New library and index format; limited sources for Mac speed. Gain over BM25 plus a good reranker may be low.
- Test with no LLM: Name recall at fixed budget for ColBERT alone and fused with BM25, on the 15 stories.
- Why: Interesting but evidence is general BEIR only. BM25 plus Qwen3 reranker likely gets most of the gain with less new code.
  - Evidence (2025): A 33M ColBERT matches or beats small dense models on BEIR | BEIR subset average 0.533 versus bge-small-en-v1.5 0.517; model card BEIR avg 53.79 versus ColBERTv2 50.02 | BEIR (7 datasets in the mixedbread report); no code or product-doc data | Fantastic (small) Retrievers and How to Train Them: mxbai-edge-colbert-v0 Tech Report | https://arxiv.org/pdf/2510.14880

### Quantized models and Mac runtime choice (GGUF via llama.cpp, MLX, MPS) [candidate]

- What: Store embedding or reranking weights in 4 to 8 bits to save memory. Choose the runtime: llama.cpp (Metal), MLX, or PyTorch MPS.
- Change here: Use Q8_0 for embedders and rerankers (Q5 or Q6 if tight). Run them in a separate llama-server or sentence-transformers process. Do not run them at the same time as the 27B model if memory is short; run search first, then generate.
- Small corpus: Not relevant (a runtime issue). | Exact names: Not relevant.
- One Mac: Memory: a 27B model at Q4 needs about 16 to 18 GB plus KV cache for 16K (my estimate, no source read). On a 32 GB Mac that leaves about 8 to 10 GB: fits 0.6B to 4B Q4 or Q8 models. 8B reranker Q4 (4.7 GB) is possible but tight on 32 GB; fine on 48 GB or more. No measured Mac speeds for embedding were found.
- Build: 2 to 3 (mostly a benchmark script) | Run cost: Model load of a few seconds each time if models are unloaded.
- Risks: Quant effects on retrieval are not measured independently; cosine drift does not give nDCG. Bad GGUF conversions of Qwen3 rerankers have been reported. MLX embedding and reranking ports exist (mlx-embeddings, zerank-2 MLX) but no head-to-head speed data was found.
- Test with no LLM: Run f16 versus Q8 versus Q4 of the chosen model and compare name recall on the 15 stories. If equal, use Q8 or Q4.
- Why: Needed to make methods 1 and 2 fit the Mac. Safe rule: Q8 for small models, measure Q4 for 4B+. Speeds must be measured here.
  - Evidence (2026): Q8_0 is near lossless; Q4_K_M loses more in vector drift | bge-m3 mean cosine to f16: Q4_K_M 0.980, Q8_0 0.999. Qwen3-Embedding-0.6B Q4_K_M 0.975, min 0.943 | Cosine drift only, not retrieval scores, community model cards | bge-m3 GGUF model card (smarttasks) | https://huggingface.co/smarttasks/bge-m3-GGUF
  - Evidence (2025): EmbeddingGemma quantization-aware checkpoints lose little | MTEB English v2 drop: Q8_0 0.18, Q4_0 0.36 points | MTEB, Google | EmbeddingGemma model card | https://huggingface.co/google/embeddinggemma-300m
  - Evidence (2025): On an M2 Ultra, MLX had the highest generation throughput; Ollama trailed; PyTorch MPS was limited on large models and long context | no tokens-per-second in abstract | LLM generation only, Qwen2.5, not embeddings | Production-Grade Local LLM Inference on Apple Silicon (arXiv 2511.05502) | https://arxiv.org/abs/2511.05502v1

### Large 8B embedding or reranker models, and listwise rerankers (Qwen3 8B, jina-reranker-v3) [not for this tool]

- What: Bigger models in the 4 to 8B class. jina-reranker-v3 reads many passages in one context and ranks them together (0.6B).
- Change here: Swap in the 8B model or the listwise reranker at the rerank step only.
- Small corpus: Yes but little extra gain. | Exact names: Same as method 1.
- One Mac: 8B Q4 about 4.7 GB; slow beside a 27B model; 8B embedding at 4096 dimensions is too heavy for no gain.
- Build: 2 (after method 1) | Run cost: About 2 times the cost of 4B.
- Risks: Memory pressure beside the 27B model; no gain over 4B per the data.
- Test with no LLM: Same test as method 1 with 8B added.
- Why: The 8B model brings no measured gain over 4B and takes the memory the 27B needs. Stay at 0.6B to 4B.
  - Evidence (2025): 8B is not better than 4B for reranking English retrieval | MTEB-R: 4B 69.76, 8B 69.02; MTEB-Code 81.20 versus 81.22 | Qwen report, top-100 from Qwen3-Embedding-0.6B | Qwen3 Embedding blog | https://qwenlm.github.io/blog/qwen3-embedding
  - Evidence (2025): jina-reranker-v3 is small and listwise; its code score is below Qwen3-Reranker-4B | BEIR 61.94; CoIR 70.64 versus Qwen3-Reranker-4B 73.91 (Jina's own table) | BEIR with top-100 from jina-embeddings-v3; CoIR from vendor blog | Jina Reranker v3 blog and paper | https://jina.ai/news/jina-reranker-v3-0-6b-listwise-reranker-for-sota-multilingual-retrieval/

Key claims:
- [high] Qwen3-Reranker-4B scores higher than 0.6B and BGE-reranker-v2-m3 on retrieval and code; 8B is not better than 4B on English. Numbers: MTEB-R 69.76 (4B), 65.80 (0.6B), 57.03 (BGE), 69.02 (8B); MTEB-Code 81.20 (4B), 73.42 (0.6B), 41.38 (BGE). | MTEB-R 69.76 vs 65.80 vs 57.03; Code 81.20 vs 73.42 vs 41.38 | https://qwenlm.github.io/blog/qwen3-embedding
- [high] llama.cpp server supports reranking (/v1/rerank, flag --reranking). Ollama has no native rerank API; issue 4510 is closed with no linked pull request. | no number | https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md
- [medium] Q8_0 is near lossless for embeddings; Q4_K_M drifts more (cosine to f16 0.975 to 0.980, min 0.943). EmbeddingGemma QAT Q4_0 loses 0.36 MTEB points. | Q8_0 0.999; Q4_K_M 0.980; QAT Q4_0 -0.36 pts | https://huggingface.co/smarttasks/bge-m3-GGUF
- [medium] Qwen3-Embedding models read 32K tokens and take instructions; mpnet reads 384. Qwen3-Embedding-4B Q4_K_M file is 2.5 GB, Q8_0 4.28 GB. | 32K context; 2.5 GB / 4.28 GB | https://huggingface.co/Qwen/Qwen3-Embedding-4B-GGUF
- [medium] BGE-M3 adding sparse to dense helps most on long documents (MLDR nDCG@10 52.5 dense to 64.8 dense+sparse); source is secondary. | 52.5 to 64.8 | https://www.emergentmind.com/topics/bge-m3

Notes: Not found: any measured Mac speed (seconds) for embedding 1 to 2 MB of text or for reranking 50 to 100 candidates; the MLX versus MPS versus llama.cpp embedding comparison (the only study found, arXiv 2511.05502, covers LLM generation on an M2 Ultra and gives no numbers in the abstract). Not found: an independent measure of nDCG loss from Q4 versus Q8 for embedders (only cosine drift on community cards). Memory figures for the 27B model are my estimate. Qwen3 embedding tags in Ollama were seen only in third-party guides; official Ollama docs name only embeddinggemma. Ollama rerank: issue 4510 closed, reason not shown; treat as unsupported. MLX embedding and reranker ports exist (mlx-embeddings, zerank-2 MLX) but no evidence of speed or quality. The jina-code license (CC-BY-NC) came from a search snippet. BGE-M3 figures are secondary (the card shows images). I could not read the Qwen3 technical report text itself; numbers come from the Qwen blog table. Advise: the first job is a 1 hour speed test on the real Mac with 0.6B, 4B and mpnet. All gains here are results from other data; for this tool they are likely, not shown.

## Topic name-index: placeholder

**Best idea:** x

Notes: x

## Topic negative: Negative results and failure cases of popular retrieval methods, and what to build instead for a small technical corpus with exact names

**Best idea:** Add a BM25 index beside the dense index, extract exact names from the story, and send those names to BM25 only, then put the heading path in front of every chunk so that the component is clear. Then cut the final list by a score margin and a token budget, so fewer passages about other things reach the LLM.

### Exact-name router: BM25 for names, dense for prose (with RRF as fallback) [strong candidate]

- What: A tiny rule finds exact names in the story (CamelCase, snake_case, dotted keys, UPPER_CASE, flags). Queries with such names go to word search (BM25). Other queries use dense plus BM25 merged by reciprocal rank fusion (RRF, k about 60).
- Change here: Add a BM25 index over the doc sections (rank_bm25 or SQLite FTS5). Extract names from title, sentence and criteria. Names go to BM25 only; the rest goes to dense plus BM25 with RRF. Keep the cross-encoder after the merge.
- Small corpus: Yes. BM25 needs no training and no index service. On 45 to 70 files it runs in milliseconds. | Exact names: Yes. This is the main reason to build it. Weak when a name is made of common words (for example 'timeout').
- One Mac: Yes. Pure Python (rank_bm25, bm25s) or SQLite FTS5. No model, no GPU, a few MB of memory.
- Build: 4 to 6 | Run cost: 0 extra LLM calls; under 50 ms per story
- Risks: Name extraction can miss names that the story does not contain. A common word can pull many sections that use it (more distractors). Splitting identifiers (camelCase to words) must be tested. The router gain was measured on code search, not on docs.
- Test with no LLM: For each of the 15 stories, compute how many of the 100 answer-key names appear in the top 5 to 8 passages and in the token total. Compare dense only, BM25 only, router, RRF. Also count passages from pages the key does not name.
- Why: Cheap, exact-name focus, and the closest evidence (router +21.8%) is for code and symbol queries. Doc gain is only likely, so measure it first.
  - Evidence (2026): A regex router that sent symbol-name queries to BM25 only beat plain hybrid search; every LLM query expander made hybrid worse | MRR@10 0.430 (hybrid) to 0.524 with router (+21.8%); LLM expanders 0.292 to 0.316 (-26% to -32%); router better in 8 of 9 repos | Code search tool, 860 queries over 12 open-source repos; LLM parts tested on only 2 repos (directional); vendor blog, not peer reviewed | LLM Query Expansion Made Our Code Search Worse. Here's What Didn't | https://madappgang.com/blog/llm-query-expansion-made-our-code-search-worse.-he/
  - Evidence (2021): Dense retrievers lose to BM25 on simple questions about named entities | 49.7% (dense) vs 72.0% (BM25) top-k accuracy | EntityQuestions (Wikidata facts), Wikipedia corpus, off-the-shelf DPR vs BM25. Number from a search snippet; I did not open the paper | Simple Entity-Centric Questions Challenge Dense Retrievers | https://arxiv.deeppaper.ai/papers/2109.08535v3
  - Evidence (2026): Hybrid RRF beat BM25 alone and vector alone on an insurance corpus | Recall@5: vector 0.61, BM25 0.78, RRF 0.89 | 5,000 documents, 200 queries, one blog, no public data. Weak evidence; seen in a search snippet only | Why Hybrid Retrieval Beats Pure Vector Search: BM25, RRF, and Real-World Experiments | https://besthub.dev/articles/why-hybrid-retrieval-beats-pure-vector-search-bm25-rrf-and-real-world-experiments-2430352562f2

### Contextual headers on chunks (heading path first, LLM context optional), indexed in dense and BM25 [candidate]

- What: Before indexing, put the page title and the heading path in front of each chunk. Anthropic also asks an LLM for one or two sentences of context per chunk. Both the dense and the BM25 index use the text with context.
- Change here: Prepend 'Product > Page title > H1 > H2 > H3' to every section before embedding and BM25. Optional: one LLM sentence per chunk, built once offline. This also fixes the 'truststore of the adapter vs server' confusion, because the path names the component.
- Small corpus: Yes for the cheap version. The post itself says a base under about 200,000 tokens may skip retrieval and go into the prompt (it does not fit a 16k window here). | Exact names: Partly. It helps BM25 and dense tell components apart; it does not find a name by itself.
- One Mac: Yes. Heading path needs no model. LLM context for about 60 files with a 27B model through Ollama is a one-time job of minutes to an hour.
- Build: 2 for heading path; 5 to 6 with LLM context | Run cost: 0 at run time (all work is at index time)
- Risks: The gain is shown for LLM-written context, not for plain heading paths: this part is only likely. Long headers eat into the 384 word-piece limit of the embedder. A wrong LLM context sentence can add false facts to the index.
- Test with no LLM: Rebuild the index with and without the header. Compare the count of answer-key names in the top passages and the count of passages from non-key pages, for the 15 stories.
- Why: Large effect in the vendor test and very cheap in the heading-only form. The evidence is for LLM context, and the vendor is the author, so test the plain-heading form first.
  - Evidence (2024): Adding chunk context cuts failed retrievals; BM25 on the context text adds more; reranking adds more | Top-20 failure rate 5.7% to 3.7% (embeddings, -35%), to 2.9% (plus BM25, -49%), to 1.9% (plus reranking, -67%) | Anthropic internal sets: codebases, fiction, ArXiv and science papers; Gemini and OpenAI embeddings; vendor post, not peer reviewed; the LLM-written context was used, not only headings | Introducing Contextual Retrieval | https://www.anthropic.com/news/contextual-retrieval

### Grep hits with merged neighbour lines, test-file filter and identifier-weighted ranking [candidate]

- What: Keep the grep agent, but fix its output. Drop test paths, merge hits that overlap, show the lines around each hit (or the whole function), and rank hits by how rare the matched identifier is.
- Change here: Skip tests, spec, fixtures and mocks in grep. Take 10 to 20 lines around each hit; merge overlaps; deduplicate across the 3 patterns. Put the story's own exact names first as patterns, before the LLM-made patterns. Rank by identifier rarity.
- Small corpus: Not relevant: the repo is large; grep needs no index. | Exact names: Yes. It is exact-string search by design. Fails on links without a shared name (interfaces, inheritance).
- One Mac: Yes. grep or ripgrep, no model. Language-aware function bounds need tree-sitter (a pip package, runs on CPU).
- Build: 4 to 6 (8 with tree-sitter) | Run cost: 0 extra LLM calls; about 1 to 3 s for grep on a big repo
- Risks: More lines per hit means more tokens: cap the total. Common names still give noise. The study is code completion, not requirement writing, so the gain here is only likely. Your own measure (a hit for a story name is useful with neighbours) supports it.
- Test with no LLM: Check how many answer-key names (and the sentence that defines them) appear in the code passages before and after the change; count the share of passages from test files (today 43 of 100).
- Why: Fixes measured faults (tests, one-line hits) at low cost. Direct proof for the QA setting is missing; the likely gain is on names plus defaults in code.
  - Evidence (2026): Plain grep retrieval is as good as graph-based code retrieval; adding identifier-weighted re-ranking and structure-aware dedup gives more | +7.04% to +15.58% relative exact match over the best baseline | CrossCodeEval, code completion (not question answering); the paper also names fixed truncation and common-identifier noise as the main faults. Read from search snippets only | GrepRAG: An Empirical Study and Optimization of Grep-Like Retrieval for Code Completion | https://arxiv.org/abs/2601.23254

### Evidence budget with score cut-off (fewer, cleaner passages) [candidate]

- What: Instead of always filling 5 doc sections, keep only passages whose rerank score is close to the best one, and stop at a token budget. The aim is to remove passages about other things.
- Change here: After the cross-encoder, keep passages with score above (best score minus a margin) or above a relative cut-off; cap at 3,000 to 6,000 tokens; drop a passage whose page is not in the top pages; merge repeats.
- Small corpus: Yes. It works on any list. | Exact names: No. It only removes passages; it does not find names.
- One Mac: Yes. Uses scores that you already compute.
- Build: 2 to 3 | Run cost: 0
- Risks: A cut can drop a passage that holds a needed name (recall loss). The distractor evidence is from QA with natural questions; that it holds for requirements is only likely. The cross-encoder is itself weak on distractors (same words, other component).
- Test with no LLM: Sweep the margin and the budget. Plot needed names kept vs passages from non-key pages and tokens, on the 15 stories. Pick the knee.
- Why: Directly attacks the distractor harm. Cheap to test. It only trims, so the first-stage recall must be fixed by other methods.
  - Evidence (2024): Related passages that do not hold the answer hurt the LLM more than random ones | Accuracy dropped by more than 0.38 (up to -67%) in some cases when high-scoring non-answer passages were added; random passages raised accuracy up to 35% when few passages were used | Natural-question QA with several LLMs and retrievers (Contriever, ADORE, BM25); I read only the abstract; the exact drop figure comes from a search snippet | The Power of Noise: Redefining Retrieval for RAG Systems | https://arxiv.org/abs/2401.14887
  - Evidence (2026): Using several LLM-made queries with fusion did not help once a reranker and a fixed context were used; it added near-copies | Hit@10 0.51 to 0.48 in several settings; about 0.89 s extra latency; no significant gain in Top-3 | Industry knowledge-base QA, hybrid search plus cross-encoder plus RRF, two queries (original plus rewrite); read from search snippets | Scaling RAG with RAG Fusion: Lessons from an Industry Deployment | https://arxiv.org/abs/2603.02153

### HyDE, query rewriting, multi-query and LLM query expansion [not for this tool]

- What: An LLM writes a fake answer, a rewritten query, or several queries; the search uses them in place of or beside the real query.
- Change here: Would add 1 or more LLM calls before search. Do not build it. Use the story text as the query instead (already on the list).
- Small corpus: No gain shown. | Exact names: No. Paraphrases lose the exact name.
- One Mac: Yes, but each call costs seconds on a 27B model.
- Build: 3 to 5 | Run cost: 1 to 3 extra LLM calls per story
- Risks: Drift to the wrong component; more distractors; the LLM may invent names that then match wrong text.
- Test with no LLM: Not needed. Skip it.
- Why: Evidence is negative where names matter and where a reranker exists. Both hold here.
  - Evidence (2023): Expansion helps weak retrievers and generally hurts strong ones; extra text adds noise and false positives | Strong negative correlation between retriever strength and gain; 11 methods, 12 datasets, 24 retrievers (no single figure on the page) | Generative query and document expansion across BEIR-style sets; authors advise to avoid expansion unless the retriever is weak or the data is far from its training data | When do Generative Query and Document Expansions Fail? | https://arxiv.org/abs/2309.08541
  - Evidence (2026): Every LLM expander and a LLM reranker lowered quality on symbol queries | MRR@10 0.430 to 0.292 to 0.316 (-26% to -32%); full LLM pipeline 0.255 (-40.6%) | Code search, 860 queries, 12 repos; small expanders (0.7B to 2.6B) | LLM Query Expansion Made Our Code Search Worse. Here's What Didn't | https://madappgang.com/blog/llm-query-expansion-made-our-code-search-worse.-he/

### GraphRAG, RAPTOR summary trees and agentic file-system search [not for this tool]

- What: GraphRAG builds an entity graph and community summaries with an LLM. RAPTOR builds trees of LLM summaries. Agentic search lets an LLM loop over search and read steps.
- Change here: Would add heavy offline LLM building (graph or summary trees) or many LLM turns per story. Not for this corpus size and a 27B local model.
- Small corpus: Graph and tree: made for global questions over big corpora. Agent: works at small size but costs tokens. | Exact names: No. Summaries blur exact names and defaults.
- One Mac: Graph and tree build: many LLM calls on a 27B model, hours. Agent: 16k window is tight.
- Build: 15 to 40 | Run cost: Agent: several LLM calls per story; graph and tree: none at run time but a large build
- Risks: Summaries replace facts with paraphrase (wrong-statement risk); more passages about other things; build cost.
- Test with no LLM: Not worth testing.
- Why: Your faults are exact names and wrong sections, not global questions. Evidence favours plain search with BM25 here.
  - Evidence (2025): Plain RAG is better for single-hop and detail questions; GraphRAG only for multi-hop and summaries | no single figure on the page I read; the paper reports 'distinct strengths' and failure modes | Unified comparison on QA and query-based summarisation; same LLM and embeddings | RAG vs. GraphRAG: A Systematic Evaluation and Key Insights | https://arxiv.org/abs/2502.11371
  - Evidence (2026): BM25 beats dense, graph RAG and a file-system agent as the corpus grows; the agent leads only at the smallest tiers and uses about 39x more query tokens; graph variants stay below BM25 | BM25 leads at all tiers above about 10M tokens, margin near 20 points at full scale; agent 39x query tokens | 28 nested corpus tiers (450-fold range), one reader model; the small tiers favour the agent, your corpus is about 0.2M tokens, so this does not show a loss for agents at your size | BM25 Wins at Scale: A Scaling Study of Retrieval-Augmented Generation Paradigms | https://arxiv.org/abs/2607.26497
  - Evidence (2026): A RAPTOR-style tree scored far below a flat dense index; I found no head-to-head replication of the original gains | MuSiQue F1 30.50 (flat) vs 17.17 (basic RAPTOR-style tree) | Cross-document QA case study in a 2026 preprint; search snippet only | Hierarchical Abstract Tree for Cross-Document RAG | https://arxiv.org/pdf/2605.00529

Key claims:
- [high] LLM query expansion and rewriting lowers quality when the retriever is already strong or the query is an exact name | Code search MRR@10 0.430 to 0.292-0.316 with expanders (-26% to -32%); a symbol router to BM25 gave 0.524 (+21.8%) | https://madappgang.com/blog/llm-query-expansion-made-our-code-search-worse.-he/
- [high] Expansion helps weak retrievers and hurts strong ones across many datasets | 11 methods, 12 datasets, 24 retrievers; strong negative correlation between retriever strength and gain | https://arxiv.org/abs/2309.08541
- [high] Related but non-answer passages harm the LLM answer | accuracy drop of more than 0.38 (up to -67%) in some cases | https://arxiv.org/abs/2401.14887
- [medium] Contextual chunk text plus BM25 plus reranking cuts failed retrievals | 5.7% to 1.9% top-20 failure (-67%); vendor data, LLM-written context | https://www.anthropic.com/news/contextual-retrieval
- [medium] BM25 is the strongest default as corpora grow; graph RAG and dense stay below it; agents cost about 39x more query tokens | BM25 margin near 20 points at full scale; crossover with agent at about 10M tokens | https://arxiv.org/abs/2607.26497
- [medium] Multi-query fusion adds near-duplicate chunks and gave no gain once reranking and a fixed context were used | Hit@10 0.51 to 0.48; about 0.89 s extra per query | https://arxiv.org/abs/2603.02153

Notes: What I did: about 17 web searches and 10 page fetches, on HyDE and expansion, multi-query, long context, GraphRAG, RAPTOR, chunking, rerankers, hybrid, agentic search, code grep, distractors. Pages I opened and read: 2309.08541, the Mnemex blog, 2502.11371 (abstract only), Anthropic contextual retrieval, 2607.26497, 2509.04820 (abstract has no numbers), 2401.14887 (abstract only), 2501.01880. Other claims come from search-result snippets and are marked so; check the full text before you cite a number in the thesis.

Other negative or mixed results (from snippets): long context beat RAG on many QA sets, but chunk retrieval lagged and summary retrieval matched it (2501.01880, https://arxiv.org/abs/2501.01880); this does not help here, because 16k tokens cannot hold the corpus. Semantic chunking was not worth its cost and fixed-size chunking won on real documents (Vectara, https://arxiv.org/abs/2410.13070; snippet only), so do not build semantic chunking. Rerankers: a general cross-encoder lowered BM25 on patents (0.153 to 0.140, https://arxiv.org/pdf/2605.24297; snippet only) and cannot recover what the first stage missed; this fits your fault (wrong sections in the candidates), so a better first stage matters more than a better reranker. Agentic search by small models: adaptive search often degraded performance (https://www.alphaxiv.org/abs/2604.04651.md; snippet only).

Not found: a clean study that shows bigger embedding models fail to help on exact names (I found only the dense-versus-BM25 gap); a replication that shows RAPTOR fails (only one preprint); a study on requirement writing or configuration-name retrieval from product docs; any paper on macro-heavy template source. No negative result found for: heading-path prefixing alone (no study isolates it, so its gain is only likely); BM25 over whole small pages for exact names (the evidence is positive; your own simulation says 94 to 99 of 100); grep with merged context (only a code-completion study). The hybrid RRF numbers come from blogs, not peer-reviewed work. Long-context in place of retrieval is not possible at 16k tokens. Late chunking, long-context embedders (to remove the 384-piece limit) and learned sparse models (SPLADE) were not checked: I have no source for them."

## Topic packing: How many passages, how long, and in which order, for a mid-size (about 27B) local LLM with a 16K window

**Best idea:** Stop using a fixed top-5 and fill a measured token budget of about 3 to 5k tokens from a reranked list, with a score-gap cutoff and a component filter so that passages from other components do not enter. Choose the budget, chunk size and cutoff with a no-LLM script that counts the needed names and the off-key tokens on the 15 stories.

### Token budget of 3,000 to 5,000 tokens, filled by rank (not a fixed top-5) [strong candidate]

- What: Fix the size of the passage block in tokens, not in passages. Fill it from the best-ranked sections down until it is full. Raise it from 1,000-2,000 tokens to a measured value, then stop where the recall of needed names stops rising.
- Change here: Replace 'top 5 with cosine >= 0.4' by 'add reranked sections until the budget is full'. Pick the budget by a sweep (2k, 3k, 4k, 6k tokens) on the 15 stories. Keep the prompt block under about 6k tokens, far below the 16K window.
- Small corpus: Yes. It does not need a big corpus. It is only a rule for packing. The tool now uses about 1-2k tokens, so the likely gain is more needed names (recall 31 to 87 of 100), not fewer. | Exact names: Neutral. Depends on the ranker. A bigger budget can only add names that the ranker puts in the list.
- One Mac: Yes. No model. Only a token counter. 4-6k tokens of prompt is easy for a 27B model at 16K context in Ollama.
- Build: 2 to 3 | Run cost: No extra LLM call. Slightly longer prompt (about 3x more tokens to read).
- Risks: All studies use other models (Llama 3.1, Mixtral, DBRX) and QA, not a 27B model writing requirements. A bigger budget brings more distractor passages if the ranking is poor. Peaks reported at 4-8k are for passages that are mostly relevant.
- Test with no LLM: For each budget, build the block and count how many of the 100 answer-key names appear in it. Also count the share of tokens from pages that the key does not name. Plot both against budget. Choose the knee.
- Why: Cheapest change. Evidence says mid models peak at 4-8k tokens and the tool is at 1-2k with recall as the main fault. Evidence is from other models, so pick the value by sweep.
  - Evidence (2024): RAG accuracy peaks at a short context, then falls. Open models peak early. | Peak average answer correctness at 4k tokens for Llama 3.1 8B (0.547), DBRX (0.539), Mixtral 8x7B (0.518); 8k for Llama 3.1 70B (0.527); 16k for Llama 3.1 405B (0.623). Llama 3.1 8B falls to 0.15 at 125k tokens. | RAG over 3 datasets (DocsQA 139, FinanceBench 150, NQ 534 queries); passages by dense retrieval; 2k to 125k tokens of context | Long Context RAG Performance of Large Language Models | https://arxiv.org/html/2411.03538
  - Evidence (2024): Giving more passages helps at first, then hurts, because of hard negatives. | No exact peak count in the text (shown in figures). Gemma-2-9B-Base with 8,192 tokens fits about 40 passages. | NQ and PopQA; Gemma-7B/Gemma-2-9B/Mistral-Nemo-12B; retrievers e5 and BM25 | Long-Context LLMs Meet RAG | https://arxiv.org/html/2410.05983
  - Evidence (2023): After about 20 passages the reader gains very little, even if retriever recall grows. | Beyond 20 documents: about +1.5% (GPT-3.5-Turbo) and about +1% (Claude-1.3) | NaturalQuestions-Open multi-document QA, 10/20/30 documents | Lost in the Middle | https://ar5iv.labs.arxiv.org/html/2307.03172

### Right-size passages: short chunks with a heading path, expand to the full section after the hit [candidate]

- What: Index small pieces (about 100 to 300 tokens) that each start with the page title and heading path. When a piece matches, show it with its section or neighbours. Short pieces match exact names better and fit the 384-piece limit of the embedder.
- Change here: Cut sections longer than about 300 tokens into pieces by paragraph. Add 'page > h1 > h2 > h3' as a prefix to each piece. Retrieve pieces, then merge pieces of the same section in the prompt. Keep whole small pages as one unit.
- Small corpus: Yes. Chunking is about the unit of text, not corpus size. The 15-story set is too small to tune finely. | Exact names: Likely yes. A short piece with one option name is not diluted by 1,500 tokens of other text. Only shown in other settings, not for option names.
- One Mac: Yes. Same embedder (all-mpnet-base-v2, about 110M parameters, CPU is fine). Index of a few thousand pieces is tiny. A heading-path prefix needs no LLM (the vendor method used an LLM per chunk; the heading path is the cheap version).
- Build: 5 to 8 | Run cost: No extra LLM call. Re-index once per product.
- Risks: Small pieces lose the sentence that gives the default or the condition. A narrow window can drop the antecedent or the exception (practitioner note, no controlled study found). Needs the expand step. Template-macro pages need care when cutting.
- Test with no LLM: Re-chunk, then compare name recall inside a fixed 3k to 5k token block for 3 settings: current sections, 150-token pieces, 300-token pieces with heading prefix. Add a check that the 'name plus its defining sentence' sit in the same unit.
- Why: Matches the fault (wrong sections picked, long sections cut at 384 pieces). Evidence is on other data and the best size varies, so test it on the 15 stories first.
  - Evidence (2025): Best chunk size depends on the data. Small chunks are best for short fact answers. | 64 to 128 tokens best for datasets with concise fact answers; 512 to 1024 for long-document sets with a large-context embedder | Multi-dataset study of long-document retrieval, several embedders (Stella, Snowflake) | Rethinking Chunk Size For Long-Document Retrieval: A Multi-Dataset Analysis | https://arxiv.org/abs/2505.21700
  - Evidence (2024): Adding a short context line to each chunk cuts retrieval failures. | Failed top-20 retrievals: 5.7% to 3.7% (contextual embeddings), 2.9% (plus BM25), 1.9% (plus reranking). The context line is 50 to 100 tokens. | Vendor test on codebases, fiction, arXiv and science papers; top-20 chunks; Gemini Text 004 embeddings | Introducing Contextual Retrieval (Anthropic) | https://www.anthropic.com/news/contextual-retrieval

### Score-gap cutoff and distractor control (adaptive k) [candidate]

- What: Do not keep a fixed number of passages. Look at the reranker scores. Stop where the scores fall off. Also drop passages from components that the story does not name, using the page path.
- Change here: After the cross-encoder, cut the list at the largest score gap or at a relative score (for example 50% of the top score), inside the token budget. Optional: penalise pages in other components (for example 'adapter' pages for a server story) when the story names no such component.
- Small corpus: Yes. Works on one ranked list. With only 45-70 files the score gap may be small, so a hard cap still matters. | Exact names: Neutral. It is a filter. It helps with the 'truststore of the adapter' distractor only if the page path or heading shows the component.
- One Mac: Yes. Reranker MiniLM-L6 (about 22M parameters) already runs on CPU. The cutoff is a few lines of Python.
- Build: 3 to 4 | Run cost: None. Possibly a few ms.
- Risks: Cross-encoder scores from ms-marco are not tuned for option names; a cutoff may drop a needed page. Component penalty rules may fail when the story is about two components. The abstract gives no accuracy numbers for adaptive-k. Evidence on distractors uses small old models.
- Test with no LLM: For each cutoff rule, count needed names kept and tokens from pages not named in the key. Keep the rule that has equal recall at fewer off-key tokens. Count passages from the wrong component by page path.
- Why: Targets the measured distractor fault at almost no cost. Distractor harm is shown on older models, adaptive-k only by its abstract. Test with the no-LLM script.
  - Evidence (2025): Choose k from the score distribution, no fine-tuning, no extra LLM call. | Up to 10x fewer tokens than full context while retrieving 70% of relevant passages; matches or beats fixed k (no accuracy figures in the abstract I read) | Factoid and aggregation long-context QA; 5 long-context LLMs and 2 embedders (not named on the page) | Adaptive-k Retrieval for Long-Context QA | https://arxiv.org/abs/2506.08479
  - Evidence (2024): Related passages that do not answer the question hurt more than random ones. | One related distractor, gold near the query: accuracy 0.564 to 0.428 (Llama2-7B), 0.433 to 0.360 (Falcon). With 18 distractors and the gold in the middle, Llama2 falls to 0.180. | NQ-open; Llama2-7B, MPT, Phi-2, Falcon; distractors are top retrieved non-answer passages | The Power of Noise | https://arxiv.org/html/2401.14887
  - Evidence (2024): Hard negatives from a stronger retriever hurt more. | Accuracy falls as hard negatives rise; e5 negatives hurt more than BM25 or random. No numbers in the text (figures only). | NQ and PopQA; Gemma-2 and others | Long-Context LLMs Meet RAG | https://arxiv.org/html/2410.05983

### Order and position: strongest passages first and last, nearest to the question [candidate]

- What: Models read the start and the end of the prompt best. Put the best passages at those two ends. Do not bury them in the middle, and do not sort only by raw score.
- Change here: Keep the block as is but reorder: best passage first, second best last (the question follows), weakest in the middle. Keep the doc passages together and the code hits in a separate group. Passage numbers stay stable for the citation step.
- Small corpus: Yes, but the gain is for long lists. The block has only about 8 to 12 passages and 3-6k tokens, so the effect is likely small. One test (Chroma) found no notable position effect in a simple needle task. | Exact names: Not about finding names. It only affects use of what is found.
- One Mac: Yes. Only list order. No model.
- Build: 1 to 2 | Run cost: None.
- Risks: Effect shown on older models and QA, not on a 27B model that writes a note for each passage. The fixed prompt makes the model read every passage, which may remove the effect. If it puts weak passages in the middle, a needed one may be there.
- Test with no LLM: Cannot measure the gain without a generator. Only check that the needed names are in the first or last third. Use the LLM judge on 1 or 2 runs for the real test (same stories, only order changed).
- Why: Almost free and safe, but the evidence is for long lists and old models. Do it last. Do not expect a large gain.
  - Evidence (2023): Accuracy depends strongly on where the answer passage sits. | GPT-3.5-Turbo, 20 documents: 75.8% at first position, 53.8% at position 10, 63.2% at last. Closed-book 56.1%; oracle 88.3%. | NaturalQuestions-Open multi-document QA, 20 documents | Lost in the Middle | https://ar5iv.labs.arxiv.org/html/2307.03172
  - Evidence (2024): Reordering helps only when the list is long. | Negligible gain with small sets; clear, consistent gain with many passages (figure only; no numbers in the text) | NQ and PopQA; 2 retrievers, 2 LLMs, 8 settings | Long-Context LLMs Meet RAG | https://arxiv.org/html/2410.05983
  - Evidence (2024): Gold passage nearest the query is best. | Llama2-7B with 18 distractors: 0.37 near, 0.23 far, 0.17 middle | NQ-open, gold plus related distractors | The Power of Noise | https://arxiv.org/html/2401.14887

### Near-duplicate removal and diversity (MMR) inside the budget [candidate]

- What: When two passages say nearly the same thing, keep one. Choose each next passage for being relevant and different from those already chosen. This frees tokens for other needed facts.
- Change here: After the rerank, run MMR on the embeddings of the candidates (lambda about 0.7), or drop a passage with cosine >= 0.9 to a kept one. Apply to code hits too (same line in several files, test copies).
- Small corpus: Yes, with a caveat. With only 45-70 files there may be few true duplicates. Value is mostly in the code hits and in overlapping doc sections. | Exact names: Neutral. Pure embedding MMR can drop a passage with a rare option name if it looks like another one. Use BM25 or name overlap as a protect rule.
- One Mac: Yes. Numpy on a few dozen vectors. No extra model.
- Build: 2 to 3 | Run cost: None.
- Risks: Removes needed passages that look alike (two settings with similar pages). Gains reported are on QA recall at small budgets. The paper is from a vendor lab; I read only its text, not tables in full. I found no controlled study of MMR on end-to-end answer quality.
- Test with no LLM: Count needed names in the block with and without MMR at the same budget. Count duplicate lines or near-duplicate sections removed.
- Why: Cheap and targets wasted tokens, mainly in code hits. The gain is shown for recall under a small budget, but after the LLM it was small. Keep it small and test it.
  - Evidence (2025): MMR raises the recall of the answer in a fixed small budget. | SQuAD, 512-token chunks, 2k-token budget: recall 86.6 to 96.7 with MMR. Natural Questions, sentence level, 5% budget: 46.28 to 50.43. | Pre-LLM recall; Sentence-BERT and E5; sentence and chunk selection; GPT-3.5/GPT-4 downstream | Diversity Enhances an LLM's Performance in RAG and Long-context Task | https://arxiv.org/html/2502.09017v2
  - Evidence (2025): The gain after the LLM is small. | TriviaQA stays near 64% (GPT-3.5) and 76% (GPT-4) whatever the retrieval | Same paper, post-LLM recall | Diversity Enhances an LLM's Performance in RAG and Long-context Task | https://arxiv.org/html/2502.09017v2

### Extractive trimming of long passages to the sentences that match (no summaries) [candidate]

- What: When a section is long, keep the sentences that score best against the story and the names in it, plus the sentence before and after. Do not rewrite the text. This keeps the 'name plus its defining sentence' and drops the rest.
- Change here: For sections over the budget share, split into sentences or lines, score them with the cross-encoder, keep the top ones in the original order, plus the heading path. For code hits, show 5 to 10 neighbour lines around an exact-name hit.
- Small corpus: Yes. It works per passage, so corpus size does not matter. It matters most if budgets are tight (the 384-piece limit already cuts text). | Exact names: Partly. Sentence scoring with a cross-encoder may rank a sentence with the option name low. Add a rule: always keep sentences that contain a story term or an identifier-like token.
- One Mac: Yes with the existing cross-encoder (22M) over sentences: tens of ms per story. Trained compressors (RECOMP) or LLMLingua models need more setup; skip them.
- Build: 6 to 8 | Run cost: None for the extractive rule (cross-encoder on a few hundred sentences, a second or less).
- Risks: Cutting may remove the default value or a condition and so cause a wrong fact, which is the worst case here. Evidence is on QA with other models. Table rows and macro-heavy template text split badly.
- Test with no LLM: After trimming, check that each needed name still comes with its defining sentence (string match of the key sentence). Compare name recall per 1,000 tokens before and after.
- Why: Fits the goal 'name with its sentence in 3-6k tokens'. Only worth it if packing whole pages fails the budget. Evidence is from other tasks and models, and risk of cut facts is real.
  - Evidence (2023): Extractive compression of retrieved text is possible with little loss. | Compression to as low as 6% of tokens with minimal loss; beats off-the-shelf summarisers (no scores in the abstract I read) | Language modelling and open-domain QA; trained compressors; passages from retrieval | RECOMP: Improving Retrieval-Augmented LMs with Compression and Selective Augmentation | https://arxiv.org/abs/2310.04408
  - Evidence (2023): Prompt compression can raise accuracy with fewer tokens. | Up to +21.4% on NaturalQuestions with about 4x fewer tokens | GPT-3.5-Turbo; about 10k-token prompts; LongLLMLingua | LongLLMLingua | https://arxiv.org/abs/2310.06839
  - Evidence (2025): A model that copies the key evidence first, then answers, does better in long inputs. | Up to +4% for GPT-4o on RULER. Input length alone cost 13.9% to 85% accuracy in 5 LLMs, even with perfect retrieval. | Math, QA and code tasks, inputs inside the claimed window | Context Length Alone Hurts LLM Performance Despite Perfect Retrieval | https://arxiv.org/abs/2510.05381

Key claims:
- [high] For open mid-size models, RAG accuracy peaks at 4k to 16k tokens of passages and then falls. Peaks: Llama 3.1 8B at 4k, DBRX at 4k, Mixtral 8x7B at 4k, Llama 3.1 70B at 8k, Llama 3.1 405B at 16k. So 3-6k tokens fits a 27B model, and 1-2k is below the peak. | Llama 3.1 70B 0.527 at 8k; Llama 3.1 8B 0.547 at 4k, 0.15 at 125k | https://arxiv.org/html/2411.03538
- [high] A related passage that does not answer the question costs far more than a random one. This matches the measured 'truststore of the adapter' fault. (Older small models, NQ-open.) | Llama2-7B: 0.564 to 0.428 with 1 distractor; 0.180 with 18 distractors in the middle | https://arxiv.org/html/2401.14887
- [medium] Position matters. A passage in the middle of a 20-passage prompt gets much lower accuracy than at the start or end. At the middle position the result was below closed-book. | GPT-3.5-Turbo: 75.8% first, 53.8% middle, 63.2% last; closed-book 56.1% | https://ar5iv.labs.arxiv.org/html/2307.03172
- [medium] Quality first, then count: more passages give little once the list is long, and the 3 to 5 best passages work best in one study. In a Wikipedia QA test, passages beyond 20 gave about +1% to +1.5%. | +1.5% (GPT-3.5-Turbo), +1% (Claude-1.3) beyond 20 documents; 3-5 best in Power of Noise | https://arxiv.org/html/2401.14887
- [medium] Length alone hurts even with perfect retrieval, so a block of 3-6k tokens is better than 15k, and the model should restate the key evidence (the fixed notes step already does this). | 13.9% to 85% drop across 5 LLMs; recite-then-solve gives up to +4% (GPT-4o, RULER) | https://arxiv.org/abs/2510.05381
- [high] Hard negatives, not the count alone, cause the decline when more passages are added. A stronger retriever makes the harm bigger. Reordering helps only for long lists. | No exact figure in the text; e5 hard negatives hurt more than BM25 or random | https://arxiv.org/html/2410.05983

Notes: Answer to '4 precise or 12 mixed': published work supports neither extreme as a rule. The evidence is for few, high-quality passages (3 to 5 best in Power of Noise, on old 7B models) inside a total of 4-8k tokens (Databricks, other open models). Mixed-quality passages that are related but wrong hurt most. But here the main fault is low recall (31 to 87 of 100 names), so 4 precise passages would lose names. Aim for about 6 to 10 short units of about 3-5k tokens, ranked, with distractors cut. This is likely, not shown, for a 27B model writing requirements. What I could not find: (1) any study of a 27B-class model (Gemma, Qwen, Mistral Small) with context sweeps for RAG; the Databricks paper has Llama 3.1, Qwen 2 72B, Mixtral, DBRX only. (2) Exact numbers for Jin et al. (figures only) and for Chroma Context Rot (charts only, no values in text); Chroma also found no notable position effect in a needle task, which does not match Lost in the Middle. (3) A controlled study of MMR or dedup on end-to-end answer quality. (4) Controlled numbers for sentence-window or parent-document retrieval; only blog posts, so no number is given. (5) Any study on retrieval for security requirements or product config documentation. Many papers were read as abstract or arXiv HTML text only; PDFs did not parse, so some tables were not checked. The 'Lost in the Middle' numbers come from an ar5iv copy of the paper. Sufficient-context (arXiv 2411.06037) and Chain-of-Note (arXiv 2311.09210) were read as abstracts: small models like Gemma 2 and Mistral hallucinate or refuse often even with sufficient context, and Chain-of-Note gave +7.9 EM with noisy documents after training a 7B model. I did not list them as methods because the fixed prompt already writes a note per passage, and a note step does not repair missing facts. Anthropic advice to put a small knowledge base (under 200k tokens) wholly in the prompt does not apply: the docs here are about 0.5-1 MB and the window is 16K. Build-hour numbers are my estimates.

## Topic preprocess: Cleaning, converting and structure-aware parsing of documentation before indexing

**Best idea:** Fix the corpus first: render the docs with the product's own build and generate one small record per option (name, flag, env var, default, description, component) from the same option objects the build uses. Then cut by heading, put the heading path in front of each chunk, and measure with the answer keys how many of the 100 needed names reach the top 6,000 tokens.

### Generate the missing option tables from the product's own build [strong candidate]

- What: The AsciiDoc product builds its docs with a Maven plugin. The plugin fills FreeMarker macros from the Java option classes. You run the same step, or read the same option classes, and get every option with its CLI flag, env var, type and default.
- Change here: Add an offline step before indexing. It makes one small record per option (name, flag, env var, default, description, condition) and adds these records to the index. Exact option names then match by word search and by dense search.
- Small corpus: Yes. It adds a small, exact set of records. The gain is fact coverage, not ranking. | Exact names: Yes. The record starts with the exact key, flag and env var.
- One Mac: No model needed. Maven plus JDK build, or a short script that reads option definition files. A published all-config page on keycloak.org is a fallback source to scrape. Seconds to minutes, offline.
- Build: 6 to 10 for Keycloak (try the Maven build, else parse the option classes). 2 to 4 more for each other product that has config defaults in code (for example Go or Ruby config files). | Run cost: None. All work is offline. No extra LLM call.
- Risks: The Maven build may fail on a Mac or need the exact commit. The doc version and the repo version may differ, so defaults could be wrong. Many option records can add distractors (a Truststore option of an adapter next to the server one). Add the component and category to each record and keep the top few only. No source found that measures a retrieval gain for this exact step.
- Test with no LLM: For each of the 15 answer keys, count how many of the 100 needed names occur as text in the generated records and in the current passages. Then run search over the old index plus the records and count needed names in the top 6,000 tokens.
- Why: The sources show the tables exist only after the build and hold name plus default. Needed names are missing from the 46 and 31 products. It is exact and cheap at run time. The gain is likely, not measured by others.
  - Evidence (2026 (current main)): Keycloak docs are FreeMarker-enabled AsciiDoc. A Maven plugin turns them into plain AsciiDoc and links the option objects from the server configuration into the templates. | Command: mvn clean install -am -pl docs/guides -DskipTests writes target/generated-guides (plain AsciiDoc). Note: this is a build description, not a retrieval number. | Keycloak repository, docs/guides, GENERATE-DOCS.md | Keycloak GENERATE-DOCS.md | https://raw.githubusercontent.com/keycloak/keycloak/main/docs/guides/GENERATE-DOCS.md
  - Evidence (2026 (current main)): The options.adoc macro renders, for each option: key, description, CLI flag, env var, enabledWhen, deprecation, type or expected values, and default value. Data comes from ctx.options.getOptions(...). | 9 fields per option. No retrieval number. | Keycloak docs/guides/templates/options.adoc | Keycloak options.adoc | https://raw.githubusercontent.com/keycloak/keycloak/main/docs/guides/templates/options.adoc

### Render docs with the original toolchain (asciidoctor or Hugo) and resolve attributes, includes and macros [strong candidate]

- What: Do not parse the raw source. Run the real build that the product team uses. It resolves includes, attribute names like the product name, shortcodes and macros. You get clean HTML or plain AsciiDoc, which you then convert to Markdown.
- Change here: Replace the macro-filled Markdown with the output of the build (generated-guides for Keycloak, hugo output for the Hugo product). Command names then appear as real text. Index the clean text instead of text with macro calls.
- Small corpus: Yes. Fixes only the 45 to 70 files that matter. | Exact names: Yes. Macro calls hide command names. Rendering puts real names into the text.
- One Mac: Yes. asciidoctor is a Ruby gem, Hugo is one binary, pandoc is one binary. No models.
- Build: 3 to 8 per product (build problems are the main cost). | Run cost: None. Offline.
- Risks: The build may need Java, Maven or theme files. Rendering may drop content that the macros hide. The rendered text may differ from the old Markdown that the answer keys came from. No source found that measures retrieval gain from rendering, so the gain is likely, not shown.
- Test with no LLM: Count the 100 needed names found as text in the old Markdown and in the rendered text, per product. Also count leftover macro tokens such as '<#' or '{{<'.
- Why: It fixes the fault at the source for the macro product and is cheap to test. The needed names are the main target. No published retrieval number, but the text-level test is direct.
  - Evidence (2026): The Keycloak build writes plain AsciiDoc guides and single-file HTML guides from the FreeMarker source. So the macro-free text exists as an official build product. | Output paths: target/generated-guides and target/generated-docs/<guide>/index.html. No retrieval number. | Keycloak docs build | Keycloak GENERATE-DOCS.md | https://raw.githubusercontent.com/keycloak/keycloak/main/docs/guides/GENERATE-DOCS.md

### Heading-path prefix in each chunk (structure-aware chunks) [candidate]

- What: Cut at headings, and put the path (page title > section > subsection) at the top of each chunk before embedding and before word search. The model then sees which page and component the text is about.
- Change here: Prepend 'Title > H1 > H2 > H3' to each chunk text in the dense index and in BM25. Count the prefix in the 384 word-piece limit. This helps to tell the server truststore from the adapter truststore.
- Small corpus: Yes. Chunks are small in number. The gain size in papers is small, so expect a small gain. | Exact names: Partly. Helps with component context. It does not add names that are missing from the text.
- One Mac: Yes. Pure Python (a Markdown header splitter or a 40-line script). No model.
- Build: 2 to 4 | Run cost: None. Slightly longer chunk text. It uses part of the 384 word pieces.
- Risks: The prefix may use word pieces, so the end of long sections is cut. Repeating a heading may pull in more chunks from the same page (more distractors). Gains in the papers are small (dz 0.06 to 0.11) and come from other data.
- Test with no LLM: Build two indexes (with and without prefix). For each answer key, count needed names in the top-5 chunks and the share of retrieved text from pages not named by the key.
- Why: Cheap and has a placebo-controlled result, but the effect is small and from Wikipedia and science papers. Likely helps with distractors, not shown for code docs.
  - Evidence (2026): Structure-aligned chunks with real heading paths beat contextualized fixed windows and beat shuffled heading paths. The gain is small. | cov-nDCG@10 +0.022 (Wikipedia) and +0.012 (QASPER) vs fixed windows; +0.010 and +0.016 vs shuffled-path placebo; Cohen's dz 0.06 to 0.11 | 200 Wikipedia articles with 951 queries, 1,585 papers with 4,303 questions; size-matched chunks | Does Document Structure Help Dense Retrieval? A Placebo-Controlled Ablation of Four Mechanisms Across Two Corpora | https://arxiv.org/abs/2610.10170
  - Evidence (2026): Content-aware chunking beats fixed-size character chunks. | Best method nDCG@5 about 0.459, Hit@5 about 59%; fixed-size chars nDCG@5 below 0.244 | 36 chunking methods, 6 domains, 5 embedding models, LLM-graded relevance | A Systematic Investigation of Document Chunking Strategies and Embedding Sensitivity | https://arxiv.org/abs/2603.06976
  - Evidence (2026): Prefixing metadata to chunk text beats plain text retrieval. The abstract gives no number. | no number in the abstract | RAGMATE-10K, repetitive structured corpora such as regulatory filings | Metadata-aware retrieval paper (arXiv 2601.11863) | https://arxiv.org/abs/2601.11863

### Header-per-row records for tables and option lists [candidate]

- What: Do not embed a big table as one blob. Make one text line per row, and repeat the column names in each row (for example 'option: x; default: y; description: z'). Keep code blocks whole.
- Change here: When the chunker meets a Markdown table, emit each row as its own small passage with the header and the heading path. Group rows of one table into the prompt only if several match. Keep fenced code with its intro sentence.
- Small corpus: Yes. It only changes chunk shape. | Exact names: Yes. A row begins with the exact option name, which BM25 can match.
- One Mac: Yes. Pure Python (markdown-it-py or mistune to parse tables).
- Build: 3 to 5 | Run cost: None.
- Risks: Many tiny row passages can fill the top 5 with rows of one table (diversity loss). Needs a cap per table. Evidence comes from other data and I did not read the full papers. Gain is large only if the docs still hold tables (the generated ones are missing, so pair with method 1).
- Test with no LLM: Count needed names in the top-k for old section chunks and for row chunks. Count how many different pages appear in the top 5.
- Why: Sound idea with large reported gains in other table corpora. Only helps where tables exist. Becomes strong when paired with the generated option records.
  - Evidence (2025): Row-level text with the table header in each cell raised retrieval over a whole-table embedding. The number is not in the text I read. | no number retrieved; the result summary says it 'improves the performance' | Ericsson study of 3GPP telecom specifications, 278 expert questions (one domain). I read only a search summary, not the paper. | Table retrieval study on 3GPP specs (search result, arXiv 2504.01346 as listed) | https://arxiv.org/pdf/2504.01346v4
  - Evidence (2026): Row-to-key-value chunking with whole rows raised BM25-only Recall@1 from 0.366 to 0.754. The same paper gives a different hybrid figure in the body, so check the full text. | Recall@1 0.366 to 0.754 (BM25 only); hybrid MRR 0.3576 to 0.5945 (abstract) | Structure-aware tabular chunking preprint, May 2026. I read only a search summary. | Structure-aware tabular chunking (alphaxiv 2605.00318) | https://alphaxiv.org/abs/2605.00318v1

### Docling or unstructured for conversion and hybrid chunking [weak]

- What: Docling is an open package that converts PDF, Word, HTML, Markdown and AsciiDoc into a structured document. Its chunkers keep headings and captions as metadata, repeat table headers, and split by token limit. unstructured does similar work.
- Change here: Feed the rendered files to Docling's HybridChunker with the embedding model's tokenizer, and embed the contextualized text. This gives token-safe chunks (under 384 word pieces) with heading metadata and intact tables.
- Small corpus: Yes, but it brings no gain for files that are already Markdown. Its strength is PDF layout. | Exact names: Neutral. It does not add missing names.
- One Mac: Yes. Python package, CPU or Apple GPU. For text files no layout model runs, so it is fast.
- Build: 4 to 6 | Run cost: None.
- Risks: Heavy dependency for a gain that a 40-line splitter gives. AsciiDoc and Markdown input support: official page I read did not list it, mirrors did. It does not resolve FreeMarker macros. No evidence of a retrieval gain on Markdown input.
- Test with no LLM: Compare its chunks with the simple heading splitter on the same files: needed names in top-5 and share of off-key text.
- Why: Made for PDFs and layout. Our input is already text. The useful parts (heading path, table header repeat, token limit) are easy to write by hand.
  - Evidence (2026): HybridChunker splits only above the token limit, merges small peers that share headings, repeats table headers, and gives heading-enriched text through contextualize. The docs give no retrieval number. | repeat_table_header default True; no retrieval number | Docling chunking concepts page | Docling chunking concepts | https://docling-project.github.io/docling/concepts/chunking/
  - Evidence (2024): The table model TableFormer scores far above Camelot on table structure, for PDFs only. | 93.6 TEDS vs 73.0 (Camelot); source is a model card copy of the paper table, not the paper text I read | PDF tables, Docling technical report | Docling Technical Report (model card copy) | https://huggingface.co/adapan/docling-models

### LLM-written context line for each chunk (contextual retrieval) [candidate]

- What: An LLM reads the whole page and each chunk, and writes 50 to 100 tokens that say where the chunk fits. This text is put before the chunk for embedding and for BM25. It is done once, offline.
- Change here: For each of the few hundred chunks, one hosted-LLM call writes a context line that names the product component and the topic. Index the line plus the chunk. Use it to separate server, adapter and operator text.
- Small corpus: Yes. The corpus is small, so offline cost is tiny (about 1 MB of text). | Exact names: Partly. The context line can name the component. It does not add missing exact names.
- One Mac: The offline step may use a hosted model, or the local 27B model (slow but done once). Run time needs nothing extra.
- Build: 3 to 5 | Run cost: None at run time. Offline: one LLM call per chunk (a few hundred calls).
- Risks: The LLM may invent a wrong component or wrong fact in the context line. That text then enters the prompt as if documented, which is the worst case for this tool. Keep the line out of the prompt text and use it only for the index. Gain measured with top-20, not top-5.
- Test with no LLM: Same count of needed names in top-5 with and without the context line. Check by hand a sample of lines for wrong claims.
- Why: Measured gain in code and science text, cheap at this size. The invention risk is real. Use for indexing only. The heading path (method 3) gives part of the gain with no LLM.
  - Evidence (2024): Contextual embeddings and contextual BM25 cut the share of failed top-20 retrievals. With reranking the cut was larger. | Failure rate 5.7% (baseline) to 3.7% (embeddings), 2.9% (plus BM25), 1.9% (plus rerank); one-time cost 1.02 USD per million document tokens | Anthropic internal sets: codebases, fiction, arXiv, science papers; top-20 chunks; baseline Gemini Text 004 embeddings | Introducing Contextual Retrieval | https://www.anthropic.com/engineering/contextual-retrieval

Key claims:
- [high] The product's own build turns FreeMarker AsciiDoc into plain AsciiDoc, so macro-free text can be made without guessing. | Maven command writes target/generated-guides (build fact, no retrieval number) | https://raw.githubusercontent.com/keycloak/keycloak/main/docs/guides/GENERATE-DOCS.md
- [high] The option table macro reads option objects from the server configuration and prints name, flag, env var, type and default. The same data can be dumped as one record per option. | 9 fields per option | https://raw.githubusercontent.com/keycloak/keycloak/main/docs/guides/templates/options.adoc
- [medium] Real heading paths help a little more than shuffled ones, and structure-aligned chunks help more than size-matched windows. Expect a small gain. | cov-nDCG@10 +0.010 to +0.022; dz 0.06 to 0.11 | https://arxiv.org/abs/2610.10170
- [medium] Contextual chunk text for both embeddings and BM25 cuts failed top-20 retrievals. | 5.7% to 2.9% (49% cut), 1.9% with rerank | https://www.anthropic.com/engineering/contextual-retrieval
- [medium] Content-aware chunking beats fixed-size chunking in a broad test. | nDCG@5 about 0.459 vs below 0.244 | https://arxiv.org/abs/2603.06976
- [medium] Row-level table chunks with the header repeated raised BM25 recall in one preprint (check the full text, numbers differ inside the paper). | Recall@1 0.366 to 0.754 | https://alphaxiv.org/abs/2605.00318v1

Notes: Looked for: asciidoctor and pandoc retrieval-gain studies, Hugo shortcode rendering studies, studies that measure RAG gain from cleaning macros out of docs, and methods to recover generated option tables from repositories. Found no source with a retrieval number for rendering or macro cleanup, and none for option-table recovery. Those two methods rest on build facts from the Keycloak repository plus the missing-names measurement in this project, so the gain is likely and not shown by others. I did not find how the Keycloak option classes are listed in source (I read GENERATE-DOCS.md, which names no class, and options.adoc). The Docling AsciiDoc and Markdown support claim comes from mirror pages, not the official page. The two table papers and the metadata paper (2601.11863) were read only as abstracts or search summaries, and one gives two different hybrid numbers. Did not cover the Hugo product's shortcodes in depth, and did not search for how to recover defaults for Mattermost, GitLab or Bitwarden config (generic idea: parse config structs or settings files for names and defaults). I did not test any of this on a Mac. Heading-path and contextual-retrieval evidence comes from Wikipedia, science papers and other data, not from software product docs.

## Topic tooling: Ready components for a fast, correct local hybrid search with rerank and an offline test for a product-docs and code search step

**Best idea:** Build a no-LLM bench first (names found within 3,000 and 6,000 tokens, plus the share of tokens from pages outside the key), then add a BM25 index with an identifier-aware tokenizer, query it with the story text, and fuse it with the dense list by RRF before the cross-encoder. About 100 lines of code, no new service, and every step can be measured against the answer keys before any LLM call.

### BM25 index with bm25s over whole small pages and over code-aware tokens, fused with the dense search by RRF (hand-written, about 15 lines) [strong candidate]

- What: BM25 scores a page by how often the query words appear in it, weighted by rarity. It finds exact names well. Reciprocal rank fusion (RRF) merges two ranked lists by rank only: score = sum of 1/(k+rank). You need no score scaling.
- Change here: Add a bm25s index next to ChromaDB. Use a tokenizer that keeps whole identifiers (for example keycloak.truststore) and also adds the split parts (camelCase, snake_case, dots). Build the query from the story sentence, title and criteria. Fuse the BM25 top 30 and the dense top 30 with RRF (k=60). Feed the fused list to the cross-encoder.
- Small corpus: Yes. At 45 to 70 files the index builds in well under a second. Your own simulation (BM25 on whole pages finds 94 to 99 of 100 names in 6,000 tokens for two products) is the best local evidence. It is optimistic because the stories came from these pages. | Exact names: Yes, if the tokenizer keeps dots, hyphens and underscores in tokens. The default bm25s tokenizer splits on punctuation, so you must pass your own token function. Only a general source supports the exact-name claim for BM25 (BEIR); no source found for the gain on setting names.
- One Mac: Pure NumPy and SciPy. No GPU, a few MB of memory. bm25s page says no Java or PyTorch. Python 3.13 and macOS: no problem expected, but I did not see a 3.13 statement. PyPI page showed version numbers that disagree between fetches (0.3.9 on 13 May 2026 in one source); check with pip. MIT licence. Note: the page now suggests a separate package named BM25 for beginners.
- Build: 3 to 5 | Run cost: No LLM call. Under 50 ms for each story.
- Risks: Query with many generic security keywords can pull long generic pages (more distractors). Keep the fixed keyword list out of the BM25 query or give it a low weight. A word shared with another component (truststore) pulls its page in; fusion does not remove that. Raw RRF treats both lists as equal, so a bad list can dilute a good one.
- Test with no LLM: For each of the 15 stories, run the search and count how many of the 100 answer-key names appear in the top passages within a 3,000 and a 6,000 token budget. Also count tokens from pages not named in the key. Compare today, dense plus rerank, BM25 only, and fused. Use leave-one-product-out so settings are not tuned on the same stories.
- Why: Cheap, no new service, targets the exact-name fault, and your own no-LLM simulation already shows 94 to 99 of 100 for two products. Fusion gain is only likely, not shown on your data.
  - Evidence (2021): BM25 is a robust zero-shot baseline; re-ranking and late interaction give the best average zero-shot score; dense models often underperform | 18 public datasets, 10 retrieval systems (no single score in the abstract) | BEIR benchmark, zero-shot, many domains | BEIR: A Heterogenous Benchmark for Zero-shot Evaluation of Information Retrieval Models | https://arxiv.org/abs/2104.08663
  - Evidence (2023): RRF of a learned sparse model and BM25/dense gives a small but steady gain; best and worst parameter set differ by only about 5 percent | RRF raised average NDCG@10 by 1.4 percent over ELSER alone and by 18 percent over BM25 alone; k=20, N=1000 | Subset of BEIR datasets, Elastic's own test, ELSER as the second ranker (not mpnet) | Improving information retrieval in the Elastic Stack: Hybrid retrieval | https://www.elastic.co/blog/improving-information-retrieval-elastic-stack-hybrid
  - Evidence (2024): bm25s computes scores at index time and reaches large speed gains over rank-bm25 | up to 500x faster than rank-bm25; msmarco 12.20 queries/s against 0.07 (single thread) | 5 BEIR datasets, project's own benchmark, CPU | BM25S: Orders of magnitude faster lexical search via eager sparse scoring | https://arxiv.org/abs/2407.03618

### Offline retrieval test bench with ranx (and a recall-at-token-budget metric) plus a rank-fusion sweep [candidate]

- What: ranx is a Python library that scores ranked lists against labelled answers (recall, nDCG, MRR), does paired significance tests, and has 25 fusion methods including RRF and weighted sum. It lets you compare search variants in seconds with no LLM.
- Change here: Turn the answer-key names into relevance labels (page or chunk contains the name and its describing sentence). Write each search variant as a ranx Run. Score recall@k and a custom 'names found within N tokens'. Pick the fusion weight by leave-one-product-out. Keep an eye on small N.
- Small corpus: Yes. It is only a measuring tool. With 15 stories, treat differences as hints and use paired tests carefully. | Exact names: Not a retrieval method. It measures whether names are found, if you write the labels from the key.
- One Mac: Pure Python with Numba. Numba on Python 3.13 and Apple silicon: not confirmed on the page I read. Test pip install first. A 40-line custom script with plain Python sets would do the same for recall; use ranx only for fusion sweeps and significance tests.
- Build: 2 to 3 | Run cost: None.
- Risks: Labels at the level of 'name appears in chunk' reward long chunks. Add the token budget to the metric. Tuning on 15 stories overfits. Numba install can fail on a new Python.
- Test with no LLM: This is the test. Report names-found, names-found per 1,000 tokens, share of tokens from pages not in the key, and the rank of the page that holds each name.
- Why: You need this bench for every other method. A plain script may be enough, so the library is optional. Numba support on 3.13 is not confirmed here.
  - Evidence (2025): ranx offers evaluation, comparison and fusion in one package; MIT licence; Numba-based | 25 fusion methods listed (RRF, CombSUM, weighted sum, BordaFuse and others); latest 0.3.21 released 7 Aug 2025 | PyPI project page (library description, not a measured gain) | ranx on PyPI | https://pypi.org/project/ranx/
  - Evidence (2023): A tuned weighted score fusion can beat RRF but needs labels, and was less consistent than RRF | about 40 annotated queries were enough to beat RRF in Elastic's test | Elastic's BEIR subset test; different models than yours | Improving information retrieval in the Elastic Stack: Hybrid retrieval | https://www.elastic.co/blog/improving-information-retrieval-elastic-stack-hybrid

### Cross-encoder upgrade through sentence-transformers CrossEncoder (bge-reranker-v2-m3) with pages split into passages and a passage-to-page fold [candidate]

- What: A cross-encoder reads the query and one passage together and gives a relevance score. The current MiniLM reranker is small and limited to 512 tokens. bge-reranker-v2-m3 has 0.6 billion parameters and loads through the same CrossEncoder class.
- Change here: Replace ms-marco-MiniLM with bge-reranker-v2-m3 (or compare both). Rerank the fused top 30 to 50 passages. Use the story sentence in the rerank query. Drop passages under a score floor chosen from the key, in place of the fixed cosine 0.4 on dense scores.
- Small corpus: Yes. A rerank of 30 to 50 short passages is cheap. Gains depend on the first stage finding the page. | Exact names: Partly. A cross-encoder can match an exact option name in text, but it was trained on natural questions, not on config names. No source found for this case.
- One Mac: Runs on CPU or MPS with sentence-transformers. About 2.3 GB in fp32 (0.6B x 4 bytes). On CPU about 0.1 to 0.5 s per pair batch of 30 short passages is likely, not measured. For 6,000 tokens of passages, fine.
- Build: 1 to 2 | Run cost: 1 to 5 seconds on CPU for 30 to 50 passages (estimate, not measured). No LLM call.
- Risks: A better reranker ranks a distractor with the same words higher if the first stage returns it. It cannot add a page that was not retrieved. 512-token limit means long sections are cut again. The gain over MiniLM on config text is unmeasured.
- Test with no LLM: Keep the candidate list fixed. Swap only the reranker. Compare names found in the top 6,000 tokens and the share of non-key tokens. Also check a 'distractor' list: pages known to cause wrong facts.
- Why: One-line swap and cheap to test. Evidence is from other data and other models. Likely gain is moderate; the first stage matters more.
  - Evidence (2024): bge-reranker-v2-m3 is a 0.6B multilingual cross-encoder, Apache-2.0, usable with sentence-transformers CrossEncoder; the card shows charts, no text numbers | 0.6B parameters; example truncates at max_length 512 | Hugging Face model card; charts on llama-index, BEIR, CMTEB, MIRACL reranking top 100 of other retrievers | BAAI/bge-reranker-v2-m3 model card | https://huggingface.co/BAAI/bge-reranker-v2-m3
  - Evidence (2024): Reranking the top 150 and keeping 20 cut retrieval failures a lot when added to hybrid retrieval | failure rate at top 20: 5.7 percent to 2.9 percent (hybrid contextual) to 1.9 percent (with rerank), a 67 percent cut | Anthropic's test on codebases, fiction, ArXiv and science papers; Gemini embeddings; Cohere reranker; not local models | Introducing Contextual Retrieval | https://www.anthropic.com/news/contextual-retrieval

### LanceDB embedded (native full-text plus vector, built-in RRF) in place of ChromaDB for the doc index [weak]

- What: LanceDB is an embedded database. It stores vectors and a full-text index in one table. A hybrid query with RRF is one call: table.search(text, query_type='hybrid').rerank(RRFReranker()).
- Change here: Move the doc chunks and their embeddings to a LanceDB table. Create the full-text index on the text column. Run one hybrid query per story. Keep the cross-encoder. Remove ChromaDB and the separate BM25 object.
- Small corpus: Works, but built for large tables. For 70 files the gain over bm25s plus a list is only convenience. | Exact names: Depends on the full-text tokenizer. I did not verify how it treats dots and underscores. No source found.
- One Mac: Pure local Python package. Python 3.13 wheel status and macOS arm64: not verified by me.
- Build: 4 to 6 (new store, re-ingest, new tests) | Run cost: None extra. Milliseconds.
- Risks: New store means rewriting ingestion and tests. The project wipes the shared index in each run; the same issue remains. Tokenizer control is weaker than a custom function. Doc mirrors of LanceDB show different code, so version drift is possible.
- Test with no LLM: Same bench: compare LanceDB hybrid with the bm25s plus Chroma RRF on names-found within the budget. Any gain must come from the tokenizer, not the store.
- Why: Same result as bm25s plus a 15-line fusion, with more rewriting and risk. Only worth it if the project replaces Chroma anyway.
  - Evidence (2026): LanceDB docs describe hybrid search with default RRF reranker over vector and full-text results, in Python | No benchmark number; about 5 lines of code in the docs | Official docs, embedded use | Hybrid Search in LanceDB | https://lancedb.com/docs/search/hybrid-search

### SQLite FTS5 as the lexical index (built in to Python, with column weights and a custom or trigram tokenizer) [candidate]

- What: SQLite ships a BM25 full-text engine called FTS5. You make a virtual table, insert pages, and query with MATCH. You can weight columns (title vs body) and pick a tokenizer. No new package is needed.
- Change here: Index whole pages with columns: title, headings, body. Use tokenchars '-_.' in unicode61 to keep option names whole. Query with an OR list of story tokens and ORDER BY bm25 with title weighted higher. The same engine can index code files and their path.
- Small corpus: Yes. Also scales to the repo files (tens of thousands) with no memory problem, which bm25s in RAM also handles at this size. | Exact names: Yes with tokenchars and trigram. The trigram tokenizer finds substrings of an exact name. Only the official description is a source; no measured gain.
- One Mac: Part of Python's sqlite3 if the build has FTS5 (the macOS Python normally does; check). No models. Fast.
- Build: 3 to 4 | Run cost: None. Milliseconds.
- Risks: BM25 constants are fixed. Query syntax needs escaping (dots, hyphens break MATCH). Python build may lack FTS5. Whole-page indexing needs a separate passage step.
- Test with no LLM: Same bench as bm25s. Compare tokenizer settings (unicode61 with tokenchars, trigram) on names found.
- Why: Useful for code files (file-name and column weights, no RAM index) and a good alternative to bm25s. It has no clear edge for docs.
  - Evidence (2026): FTS5 has a built-in bm25() with column weights, fixed k1=1.2 and b=0.75, tokenizers unicode61 (with tokenchars), porter and trigram | k1=1.2, b=0.75 fixed; trigram matches no term shorter than 3 characters | Official SQLite FTS5 documentation | SQLite FTS5 Extension | https://www.sqlite.org/fts5.html

### Code search with a real index: Tantivy or FTS5 over source files, replacing the LLM-written grep (with neighbour lines) [candidate]

- What: Tantivy is a fast Rust search engine with a Python package. Index code files once per product with tokens split on camelCase and snake_case, skip test directories, and return a hit with surrounding lines. Replaces random grep lines.
- Change here: Build an index of the repo at ingest (exclude test paths). For an exact name from the story, return the hit with 5 to 10 lines around it and the file path. Keep the LLM-grep only as a fallback. Fuse code hits with doc hits only after dedupe.
- Small corpus: The repo is large (12,000 to 100,000+ files), so an index fits better there than for the docs. Needs one build per product. | Exact names: Yes for exact names, with the identifier tokens. This matches your finding that a hit for an exact name with neighbour lines is useful.
- One Mac: Yes. Index of source text is hundreds of MB at most; build in minutes. Tantivy-py has a Mac arm64 wheel.
- Build: 6 to 10 | Run cost: No LLM call (saves the code-agent call). Milliseconds.
- Risks: More work. Name list for the query must come from the story (regex for CamelCase, dotted, UPPER_SNAKE words). A hit in a generated or vendored file is noise. Hits for a common word flood the prompt. Another source of distractors if names are shared by components.
- Test with no LLM: For each key name that exists in code, check whether the index returns the defining file in the top 5, with test files filtered. Compare with the three LLM-grep patterns saved from past runs. Count share of hits from test paths.
- Why: Targets the 43 of 100 test-file hits and the missing neighbour lines. Costs 6 to 10 hours. No measured gain exists. Test on the key first.
  - Evidence (2026): tantivy-py: MIT licence, version 0.27.0 on 22 Oct 2026, abi3 wheels for CPython 3.11 and later, macOS arm64 wheel | Python >=3.11; wheel cp311-abi3 macosx_11_0_arm64 | PyPI project page (packaging facts only, no gain) | tantivy on PyPI | https://pypi.org/project/tantivy/
  - Evidence (2026): Code-aware tokenizers split identifiers on case and underscore and keep the full token for exact match boost | No evaluation number found | Open-source crates' docs; description of practice only | BM25 tokenizer notes (codebase-memory-mcp and Rust crates) | https://instagit.com/DeusData/codebase-memory-mcp/what-is-the-bm25-full-text-search-implementation-with-camelcase-snake-case-tokenizer-in-codebase-memory-mcp/

### Late interaction and multi-vector (RAGatouille ColBERT, BGE-M3 sparse+dense+multi-vector, FlagEmbedding) [not for this tool]

- What: ColBERT keeps one vector for each word piece and matches query words to document words. BGE-M3 gives dense, sparse and multi-vector scores from one 568M model with an 8,192-token input.
- Change here: Replace mpnet (384-piece limit) with BGE-M3 so long sections are read whole, and use its sparse head for exact words. Or use ColBERT through RAGatouille as a second ranker.
- Small corpus: BGE-M3 helps with long sections, since mpnet misses text after 384 pieces. ColBERT index for 70 files is tiny, but there is no evidence it beats BM25 on config names. | Exact names: BGE-M3 sparse head: probably, no source on config names. ColBERT: some, no source.
- One Mac: BGE-M3 is 568M parameters (about 2.3 GB in fp32); works on CPU and MPS but slower than mpnet. RAGatouille: Python 3.13 is not on its list, risky.
- Build: 6 to 12 for BGE-M3 and re-ingest; 10+ for ColBERT with possible install fights | Run cost: Embedding 70 files once; per story under 1 second.
- Risks: Whole-pipeline change for a gain that a lexical index already gives for names. RAGatouille looks stale for Python 3.13. Longer chunks bring more distractor text.
- Test with no LLM: Embed pages with BGE-M3 and compare names-found at the 6,000-token budget with bm25s alone and with mpnet.
- Why: Big change, fashionable, little evidence for config names. BM25 already shows 94 to 99 of 100 on two products in your own test. RAGatouille supports only Python up to 3.11 on its README.
  - Evidence (2024): BGE-M3 combines three retrieval modes and accepts input up to 8,192 tokens | Input up to 8,192 tokens; per third-party summaries MIRACL nDCG@10: dense 67.8, dense+sparse 68.9, all 70.0 (not verified against the paper table) | MIRACL, 18 languages, not technical docs | M3-Embedding paper abstract (arXiv 2402.03216); numbers from a summary site | https://arxiv.org/abs/2402.03216
  - Evidence (2026): RAGatouille page lists Python 3.9 to 3.11 only, no release listed, says Windows not supported, 90 open issues | badge Python 3.9, 3.10, 3.11 | GitHub README as read on 16 Nov 2026 | AnswerDotAI/RAGatouille | https://github.com/AnswerDotAI/RAGatouille

Key claims:
- [high] BM25 is a robust zero-shot baseline; reranking and late interaction best on average; dense models often underperform out of domain | 18 datasets, 10 systems | https://arxiv.org/abs/2104.08663
- [high] RRF of two rankers gives a small steady gain with low parameter sensitivity; weighted fusion can beat it with about 40 labelled queries | +1.4 percent over ELSER, +18 percent over BM25 (NDCG@10); best vs worst setting about 5 percent | https://www.elastic.co/blog/improving-information-retrieval-elastic-stack-hybrid
- [high] Hybrid (dense plus BM25) plus a reranker cut top-20 retrieval failures from 5.7 percent to 1.9 percent in a test that included codebases | 5.7 to 2.9 to 1.9 percent; top 150 reranked to top 20; Gemini embeddings and Cohere reranker | https://www.anthropic.com/news/contextual-retrieval
- [medium] bm25s is a pure NumPy/SciPy BM25 with large speed gains, MIT licence, no Java or Torch | up to 500x faster than rank-bm25 | https://arxiv.org/abs/2407.03618
- [medium] rank-bm25 has had no release since 22 Feb 2022 (0.2.2); do not use it as a base | last release 16 Feb 2022 | https://pypi.org/project/rank-bm25/
- [medium] SQLite FTS5 gives BM25 with column weights and lets you keep '-_.' inside tokens or use trigram; k1 and b are fixed | k1=1.2, b=0.75 fixed | https://www.sqlite.org/fts5.html

Notes: Looked for and not found: any measured gain from identifier splitting (camelCase, snake_case, dots) in BM25; any benchmark of hybrid search on product config docs; a primary table for BGE-M3 hybrid numbers (I got them only from summary sites, flagged as unverified); a confirmed statement that Chroma sparse/BM25 hybrid (Search API, Rrf) works in local embedded mode (the docs I read are Chroma Cloud docs; the sparse page used CloudClient), so Chroma 2025/2026 hybrid is not recommended until tested locally; Python 3.13 statements for bm25s, ranx (Numba), LanceDB and RAGatouille (README lists 3.9 to 3.11); numbers for FlagEmbedding, Qdrant local, Weaviate embedded, ir_measures, pytrec_eval and RAGAS (not read; RAGAS needs an LLM judge so it does not fit a no-LLM test). The bm25s PyPI fetch gave a version (0.3.16, Oct 2026) that disagrees with a search result (0.3.9, May 2026): check with pip. Rank-bm25 last release 2022 is read from PyPI. Line counts are my estimates: bm25s plus custom tokenizer plus RRF plus CrossEncoder rerank is about 40 to 60 lines. Reranker speeds on Mac are estimates, not measured. All gains from other data (BEIR, Elastic, Anthropic) show only that the idea can work; they do not prove a gain on these three products. Note: the Anthropic test mixed contextual embeddings, which this tool does not use, with hybrid and rerank; I cite it for the rerank and hybrid stages only, as a likely effect.

