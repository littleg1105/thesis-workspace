# Research on the search step: digest of group a

## Topic chunking: How the documents are cut and enriched before the search (chunking, chunk headers, contextual retrieval, small-to-big, propositions, late chunking, RAPTOR, dedup)

**Best idea:** Cut the documentation at structure borders into paragraph-size pieces, put the file title and heading path in the indexed text of each piece, index it for both BM25 and dense search, and give the LLM the parent small page or section of the best pieces. This costs no LLM calls and attacks both faults, and only after it is measured on the answer keys should you pay for LLM context lines or fact-level rewrites.

### Structure-aligned small chunks with a heading-path header (file title > H1 > H2 > H3) in the indexed text [strong candidate]

- What: Cut at headings and paragraphs. Put the real path, for example 'Server admin > Truststore > Options', as the first line of each chunk. Use that text for both the embedding and the BM25 index. The path tells the model which component the chunk is about.
- Change here: Replace the chunk text for embedding and BM25 with 'title + heading path + body'. Split sections longer than the 384 word-piece limit at paragraph borders and keep the same path. Keep the header in the stored text so the LLM sees it too. No LLM needed.
- Small corpus: Yes. It needs no corpus statistics. The gain is small (about 0.01 to 0.02 nDCG), so do not expect it to fix the 46 and 31 of 100 coverage alone. | Exact names: Partly. A heading path with the component name helps BM25 and the reranker to separate 'adapter truststore' from 'server truststore'. It adds no new names to a chunk.
- One Mac: Yes. Pure Python, no model. Seconds for 70 files.
- Build: 3 to 5 | Run cost: None. No extra LLM call and no extra seconds per story.
- Risks: The prefix uses part of the 384 word-piece limit; keep the path under about 30 tokens. A path that names the wrong component (for example an 'Adapters' page) can pull in more distractors for a story about the server. Gain measured on other corpora, so only likely here.
- Test with no LLM: Build two indexes (old text, header text). For each of the 15 stories, take the retrieved top-k and count how many of the 100 answer-key names appear in the passages and what share of retrieved tokens come from pages the key does not name. Compare at equal token budget (3,000 and 6,000).
- Why: Cheap, no LLM, and the only enrichment here with a placebo-controlled gain. Gain is small, so use it together with BM25 and smaller chunks, not alone.
  - Evidence (2026): Real heading-path prefix beats a placebo prefix of shuffled paths from other documents, so the gain comes from true content and not from extra tokens | cov-nDCG@10 0.413 vs 0.403 (Wikipedia, +0.010) and 0.125 vs 0.109 (QASPER, +0.016); Holm-significant | 200 Wikipedia articles (951 queries) and 1,585 QASPER papers (4,303 questions); bge-large embedder, no reranker; baseline is the same chunks with a shuffled path | Does Document Structure Help Dense Retrieval? A Placebo-Controlled Ablation of Four Mechanisms Across Two Corpora | https://arxiv.org/html/2610.10170v1
  - Evidence (2026): Where the cut is placed gives the largest effect of the four mechanisms tested; structure-aligned cuts beat fixed windows | +0.041 (Wikipedia) and +0.019 (QASPER) cov-nDCG@10 over fixed windows with no prefix | same study; A2 (structure-aligned chunks) vs A0 (fixed windows) | Does Document Structure Help Dense Retrieval? A Placebo-Controlled Ablation of Four Mechanisms Across Two Corpora | https://arxiv.org/html/2610.10170v1

### Small-to-big retrieval (parent-document and sentence-window) [candidate]

- What: Index small pieces (a paragraph, a table row, a sentence group) so that matching is precise. When a piece matches, give the LLM its larger parent: the section or the whole small page. You can also return the matched sentence with its neighbours.
- Change here: Index paragraph-size children with their heading path. Retrieve children, then group them by parent page or section, rank parents by best child score, and fill a 3,000 to 6,000 token budget with parents. Pages under about 1,500 tokens go in whole. Drop duplicate parents.
- Small corpus: Yes. Pages are small, so the parent step is cheap. It matches your BM25 whole-page simulation, which is an optimistic limit. | Exact names: Yes if the child index also has BM25. A name in a one-line table row is found on its own, and its parent page brings the sentence that describes it.
- One Mac: Yes. Plain Python and ChromaDB metadata. No extra model.
- Build: 6 to 8 | Run cost: None. Only a few ms to group and merge.
- Risks: Big parents carry distractors: a parent page about the adapter brings its 'truststore' text. Use a page-level score gate and a cap of tokens per page. Evidence from other data is weak; no clean benchmark was found.
- Test with no LLM: For each story, compare three return modes at the same token budget: children only, parent sections, whole pages. Count answer-key names in the prompt text, plus the 'name together with its description sentence' count (name and a sentence within 200 characters), plus the share of tokens from non-key pages.
- Why: Fixes 'right page, wrong section' and 'name without its sentence' by design. Evidence is thin and from other tasks, so measure with the answer keys first.
  - Evidence (2025): Thin evidence: the one paper with numbers reports a better hit rate and MRR than a plain retriever and than child-to-parent or sentence-to-parent baselines | 100% hit rate, MRR 96.15% on one dataset; about 25% above the base retriever (secondary summary, not checked in the paper) | Hierarchical Re-ranker Retriever paper, its own datasets; I read only the search summary of it | Hierarchical Re-ranker Retriever (HRR) | https://arxiv.org/pdf/2503.02401
  - Evidence (2025): Code RAG at small token budgets prefers small chunks; whole-file retrieval becomes competitive only near 16,000 tokens | 32 to 64 line chunks best at small budgets; whole file competitive at 16,000 tokens | Code completion, not documentation, from a search summary of a 2025 study (title in the summary: Practical Code RAG at Scale) | Practical Code RAG at Scale: Task-Aware Retrieval Design Choices under Compute Budgets (summary page) | https://www.themoonlight.io/review/practical-code-rag-at-scale-task-aware-retrieval-design-choices-under-compute-budgets

### Contextual retrieval (LLM-written context line per chunk, used for embedding and BM25) [candidate]

- What: For each chunk, an LLM reads the whole page plus the chunk and writes one or two sentences that say where the chunk sits and what it is about. That text is put in front of the chunk before embedding and before BM25.
- Change here: At indexing time, for each chunk call a local LLM with the page and the chunk. Store 'context + chunk' for both indexes. Show the LLM the context line too. Needs about 400 to 1,200 calls for 70 files at 250 to 600 tokens a chunk (my estimate).
- Small corpus: Yes, the cost is small for 70 files. But for under about 200,000 tokens the vendor itself says you can put the whole knowledge base in the prompt. Here that is not possible (16,384 context), so the idea does not carry over. | Exact names: Partly. The context line can name the component ('this is the adapter truststore, not the server one'), which may cut distractors. A small LLM can also invent wrong names in the line, which BM25 then indexes.
- One Mac: A 27B model through Ollama is slow for this (estimate: 10 to 30 s per call with a long page, so 1 to 4 hours once). A 7 to 8B model is faster. Index once, not per story. Tests can use a hosted model.
- Build: 6 to 9 | Run cost: None per story. One-time: about 400 to 1,200 LLM calls. Vendor cost estimate $1.02 per million document tokens with prompt caching.
- Risks: Wrong or generic context text lowers precision. The independent test shows the gain over structure-only cuts is not proven. Needs a check that context lines hold no invented names. Adds text, so fewer real words fit in 384 word pieces.
- Test with no LLM: Needs an LLM only at indexing, not at generation. Run once with a hosted model, store the lines, then compare indexes on the answer keys: names found in the top 6,000 tokens, with and without the line, with and without BM25.
- Why: Strong vendor numbers, mixed independent numbers. Try it only after heading paths and BM25 are in, and keep it if it adds names in the answer-key test.
  - Evidence (2024): Contextual embeddings plus contextual BM25, then a reranker, cut the share of missed top-20 chunks | 5.7% to 3.7% (embeddings only), 2.9% (with BM25), 1.9% (with reranking); that is 35%, 49%, 67% fewer failures | Vendor test on codebases, fiction, arXiv and science papers; Gemini Text 004 embeddings; Claude 3 Haiku wrote the context; baseline is plain chunks | Introducing Contextual Retrieval | https://www.anthropic.com/news/contextual-retrieval
  - Evidence (2026): In a placebo-controlled test, LLM chunk context beat fixed windows but lost to plain structure-aligned cuts and to the placebo on one corpus | vs fixed windows +0.029 / +0.016 cov-nDCG@10; vs placebo -0.012 (Wikipedia) / +0.005 (QASPER); below plain windows at a 512-token budget | Wikipedia articles and QASPER papers; bge-large; no reranker | Does Document Structure Help Dense Retrieval? A Placebo-Controlled Ablation of Four Mechanisms Across Two Corpora | https://arxiv.org/html/2610.10170v1

### Fact-level (proposition) indexing, or a name-and-description index [candidate]

- What: An LLM rewrites each chunk as short stand-alone statements, one fact each, with names spelled out ('The server option X sets Y; default Z'). The search matches these statements. Each hit points back to its source chunk or page.
- Change here: Add a second index of statements next to the section index. Hits map to their parent section (small-to-big). The LLM can then see the exact option, its default and its sentence. Needs about one call per chunk, so about 400 to 1,200 calls (estimate).
- Small corpus: Not tested on small corpora. Gains are largest for weak retrievers and rare entities, which matches this tool's problem, but the setting is Wikipedia QA. | Exact names: Likely yes for the question-to-statement match, since each statement holds the name and its sentence. Exact-name match still needs BM25.
- One Mac: A 7 to 27B model through Ollama; the rewriting is one-time. Statement index is 5 to 10 times larger than the section index but still small (thousands of rows).
- Build: 8 to 10 | Run cost: None per story; one-time 400 to 1,200 calls.
- Risks: Rewriting can drop a condition or invent a value, which makes a wrong fact in the prompt: the worst case. Many near-identical statements bring duplicates. Statements lose the page context unless you keep the parent link.
- Test with no LLM: After the one-time rewrite, run the answer-key test: names in the top 6,000 tokens when hits are mapped back to parents, against the section index. Also check 30 statements by hand for invented values.
- Why: Targets 'name with no description' directly and has strong rare-entity numbers, but on Wikipedia. Build cost is high and the rewrite can add errors. Try after the cheap methods.
  - Evidence (2023): Retrieval by propositions beats retrieval by passages, most on rare-entity questions | Recall@5 gain: unsupervised retrievers about +9 to +12 (SimCSE +12.0, Contriever +9.3); supervised +2.6 to +2.8; on EntityQuestions SimCSE +21.1, Contriever +15.4, DPR +11.9 | Wikipedia index, five open-domain QA datasets (NQ, TriviaQA, WebQ, SQuAD, EntityQuestions); baseline is 100-word passages | Dense X Retrieval: What Retrieval Granularity Should We Use? | https://arxiv.org/html/2312.06648v3

### Late chunking [weak]

- What: A long-context embedding model reads the whole page first. Then the token vectors are cut into chunks and averaged. Each chunk vector then 'knows' the rest of the page. No LLM and no extra text.
- Change here: Replace all-mpnet-base-v2 with a long-context embedder (for example a jina-embeddings-v2 or v3 model, 8,192 tokens) and pool per section. Pages longer than the window need splitting. The cross-encoder stays.
- Small corpus: It works at any size, but it only changes the vector. It does not help BM25 or exact names. | Exact names: No. It adds page context to a dense vector. It adds no names.
- One Mac: Yes. Small jina models run on CPU or Apple GPU through sentence-transformers or transformers. Slower than mpnet on long pages.
- Build: 6 to 8 | Run cost: None per story beyond one query embedding with a larger model.
- Risks: Changing the embedder changes the 0.4 cosine gate (needs new calibration). Gain is small and the weak point of this tool is names and wrong sections, not vector context.
- Test with no LLM: Embed with old and new model on the same chunks; run the answer-key name count at equal token budget. Needs no LLM at all.
- Why: Small gains on other data. It does not fix names, and it forces a new model and a new threshold. Heading headers give most of the same context for free.
  - Evidence (2024): Late chunking raised nDCG@10 on short BEIR documents, mostly for small chunks | NFCorpus 23.5 to 30.0 (256-token fixed chunks), SciFact 64.2 to 66.1, FiQA 33.3 to 33.8, TRECCOVID 63.4 to 64.7 | BEIR, jina-embeddings-v2-small, nDCG@10 in %, baseline is naive chunking with the same model | Late Chunking: Contextual Chunk Embeddings Using Long-Context Embedding Models | https://arxiv.org/html/2409.04701
  - Evidence (2026): A 2026 re-test says late-chunking style methods help search across the corpus but hurt search inside one document, and simple structure-based cuts beat LLM-guided chunking for corpus search | no numbers on the page I read (abstract only) | reproduction of chunking studies; in-corpus and in-document benchmarks | Beyond Chunk-Then-Embed: A Comprehensive Taxonomy and Evaluation of Document Chunking Strategies | https://arxiv.org/abs/2602.16974

### RAPTOR (tree of cluster summaries) and semantic chunking [not for this tool]

- What: RAPTOR groups chunks, has an LLM summarise each group, and repeats upward, so search can hit summaries. Semantic chunking cuts text where the embedding meaning changes.
- Change here: Would add summary nodes to the index. Summaries hold few exact names and defaults, so they would bring generic text, not the facts that the requirements need.
- Small corpus: RAPTOR is made for long single documents. Semantic chunking is not made for headed Markdown that already has structure. | Exact names: No. Summaries drop exact names.
- One Mac: Possible but slow (many LLM calls for clustering and summaries).
- Build: 10 or more | Run cost: None per story; many one-time calls.
- Risks: Summary nodes bring generic passages and can state wrong facts. Cut by meaning can split an option name from its description.
- Test with no LLM: Same answer-key name count; but I expect no gain.
- Why: Your faults are missing exact names and wrong sections. Summaries and semantic cuts do not fix them, and the headings already give the structure.
  - Evidence (2024): RAPTOR helps questions that need a whole long document; the abstract gives one number | +20% absolute accuracy on QuALITY with GPT-4 (abstract only) | long-document QA (QuALITY, others); baseline is retrieval of short contiguous chunks | RAPTOR: Recursive Abstractive Processing for Tree-Organized Retrieval | https://arxiv.org/abs/2401.18059
  - Evidence (2024): Semantic chunking gave no consistent gain over fixed-size chunks and costs more | Document retrieval F1@5: TechQA evidence 28.98 fixed vs 28.49 breakpoint; HotpotQA 90.59 fixed vs 87.37 breakpoint; semantic won mainly on stitched, mixed-topic sets (Miracl 69.45 vs 81.89) | 10 document-retrieval, 5 evidence-retrieval and 5 answer-generation datasets | Is Semantic Chunking Worth the Computational Cost? | https://arxiv.org/html/2410.13070
  - Evidence (2026): Two-stage routing (pick a section first, then chunks) lost to flat search | -0.033 (Wikipedia) and -0.015 (QASPER) cov-nDCG@10 | placebo-controlled ablation, bge-large, no reranker | Does Document Structure Help Dense Retrieval? A Placebo-Controlled Ablation of Four Mechanisms Across Two Corpora | https://arxiv.org/html/2610.10170v1

Key claims:
- [high] Placebo-controlled test: where the cut is placed is the largest effect; a real heading path adds a small content-driven gain; LLM chunk context trails plain structural cuts; two-stage section routing hurts. | structure cuts +0.041/+0.019; heading path vs placebo +0.010/+0.016; LLM context vs placebo -0.012/+0.005; routing -0.033/-0.015 (cov-nDCG@10, Wikipedia/QASPER) | https://arxiv.org/html/2610.10170v1
- [high] Vendor test: LLM-written chunk context plus BM25 plus reranking cut missed top-20 chunks. The vendor says a knowledge base under about 200,000 tokens can go whole into the prompt, which is not possible with a 16,384 context. | 5.7% to 1.9% failure (67% fewer); 49% fewer with BM25 and no reranker | https://www.anthropic.com/news/contextual-retrieval
- [medium] Fact-level indexing helps most for rare entities and weak retrievers. | EntityQuestions Recall@5 +21.1 (SimCSE), +15.4 (Contriever), +11.9 (DPR) | https://arxiv.org/html/2312.06648v3
- [medium] Semantic chunking has no consistent gain over fixed-size chunking. | fixed-size best on most of 10 original document-retrieval sets (HotpotQA 90.59 vs 87.37) | https://arxiv.org/html/2410.13070
- [medium] Late chunking gives small nDCG gains on short BEIR documents and needs a long-context embedder. | NFCorpus 23.5 to 30.0; FiQA 33.3 to 33.8 | https://arxiv.org/html/2409.04701

Notes: Looked for and not found: (1) any test of contextual retrieval or LLM context lines on a small technical-documentation corpus with exact-name recall; the closest is the vendor test and the 2026 placebo study on Wikipedia and QASPER. (2) A clean benchmark of parent-document vs sentence-window retrieval; only the HRR paper (read as a search summary) and blog tables with unclear sources. (3) Any source on removing duplicate chunks or near-duplicate pages for retrieval quality; no source found. A cheap idea (my own, not tested): drop a chunk when most of its text already sits in a higher-ranked passage, and merge hits on the same page, but there is no evidence. (4) The 2026 chunking reproduction paper (arXiv 2602.16974): I read only the abstract, no numbers. (5) Doc2query-style document expansion: I saw only search-result excerpts (docT5query about +1.6% average over BM25 on BEIR, MRR@10 18.6 to 21.8 on MS MARCO in the first paper). I did not open the papers, so I did not list it as a method; it is likely weaker than context lines for this tool. (6) Chunk size and overlap numbers (400 to 512 tokens, 10 to 20% overlap) come from blog and vendor pages that I did not open; treat as no source found. All build-hour and LLM-call counts are my estimates. The 2026 placebo paper is a recent preprint (October 2026) and I read it via an HTML view, so treat its numbers as not yet peer-reviewed. Note for the tool: all-mpnet-base-v2 reads only 384 word pieces, so a header and context line reduce the room for body text; this favors smaller chunks.

## Topic code: Search in source code and configuration (symbol indexes, repo maps, code embeddings, config catalogues, agentic grep)

**Best idea:** Replace the LLM-written grep patterns with a script that takes exact names from the story and from the retrieved documentation, finds their definitions in non-test files, and shows the enclosing block with its default and comment. This costs no LLM call, targets the measured faults (one-line hits, test-file noise), and can be scored with the answer keys alone.

### Name-anchored grep with enclosing scope and no test files [candidate]

- What: Take exact names from the story and from the retrieved documentation. Search the repo for those names only. Show the whole enclosing function or block, not one line. Drop test, mock, vendor and generated paths. A script does the work; the LLM does not write patterns.
- Change here: Replace step 4. Extract identifiers (backticked words, snake_case, CamelCase, ENV_NAMES) from story plus top doc chunks. Run grep -rnI -F per name, exclude test paths, show about 20 lines around the hit or the enclosing scope from tree-sitter. Rank definition hits above uses.
- Small corpus: Yes. It works per repo with no index of vectors; the doc side already gives the names. | Exact names: Yes. Exact match by design. Weak when the story has no exact name.
- One Mac: Yes. grep or ripgrep plus py-tree-sitter; no models; under 1 second per name on a 100,000 file repo with a path filter.
- Build: 6 to 10 | Run cost: No extra LLM call (saves one). About 1 to 5 seconds per story.
- Risks: Common names (for example 'timeout') give many hits and can add distractors; limit to names that appear in the docs or story, cap hits per name. Enclosing-scope code is longer, so the token budget needs a cap. No source found for a gain on configuration questions.
- Test with no LLM: For each answer key, check if each needed name appears in the code passages, and measure share of passage tokens that sit in test paths or hold no needed name. Compare to the present 3 grep patterns.
- Why: Matches the measured fault (one-line hits, 43 of 100 from tests) and costs no LLM call. Evidence is indirect: chunk-structure gains are small and from other tasks.
  - Evidence (2025): Structure-aware chunks (whole functions and classes, merged to a size limit) beat fixed line chunks for code retrieval | Recall@5 +1.8 to +4.3 points on RepoEval (for example 83.9 vs 82.1 with CodeSage-small-v2); only +0.7 to +1.1 on SWE-bench Lite | Code retrieval for completion and issue fixing, 3 embedding models, baseline fixed-size line chunks. Authors' own numbers. Not about configuration questions. | cAST: Enhancing Code Retrieval-Augmented Generation with Structural Chunking via Abstract Syntax Tree | https://arxiv.org/html/2506.15655v2
  - Evidence (2026): Whole-symbol retrieval used fewer tokens than chunk RAG | 1.6x to 3.9x fewer tokens per query; fine-grained export task F1 fell from 93.3% to 64.1% | Three web framework repos (Express, FastAPI, Gin), 5 keyword queries, baseline LangChain with MiniLM and FAISS. Written by the tool author; the author says the baseline was not tuned and the test measures tokens, not precision. | Symbols, not chunks: 3.9x less tokens | https://dev.to/jgravelle/symbols-not-chunks-39x-less-tokens-f6e

### Option catalogue built by script from docs and code [candidate]

- What: A script lists every setting, option, flag, route and environment variable. It takes names from the docs, then finds each definition in the code with its default value and comment. The catalogue is a small searchable text file per product.
- Change here: Add a build step per product. Docs give candidate names; grep finds the definition lines (config class, YAML default, env read, route table) with 3 to 5 lines of context. Each entry holds name, default, comment, file. Search it with BM25 on names.
- Small corpus: Yes. The catalogue is small (hundreds of entries) and made for one product. | Exact names: Yes. Names and defaults are the entry key.
- One Mac: Yes. Scripts only. Optional small LLM pass to write one-line summaries, offline.
- Build: 10 to 16 for five languages (a generic grep recipe per language: Ruby ENV and Settings, Java @ConfigProperty and getProperty, C# IConfiguration and Options classes, Go flag and viper, TS process.env and config objects) | Run cost: None at run time. Build is offline, once per product.
- Risks: Extraction rules differ by framework and miss custom config loaders. Over 10 hours. A catalogue entry for a wrong component can act as a distractor, so tag each entry with its module. No source found that tests this on LLM answers.
- Test with no LLM: Count how many of the 100 answer-key names exist as catalogue keys, and how many come with a default value. Then count how many catalogue entries a story query returns in the top 10.
- Why: Matches the goal: each name with its describing line and default. Evidence is old and about name finding only. Highest build cost. Try only if method 1 leaves gaps.
  - Evidence (2011): Static analysis finds nearly all options that Java programs read, more than their docs list | 95% of options found | 7 open source Java projects, over 1 million lines of code, 2011. Java only; old; no LLM. | Static Extraction of Program Configuration Options (Rabkin and Katz, ICSE 2011) | https://2011.icse-conferences.org/content/static-extraction-program-configuration-options.html
  - Evidence (2015): Static extraction of option constraints from C code is weak | about 28% of existing constraints recovered | 4 C systems, constraints (not names). Shows that value rules are harder than names. | Mining configuration constraints (Nadi et al., technical report) | https://gsd.uwaterloo.ca/sites/default/files/constraints-2015-nadi.pdf

### Tree-sitter symbol index with BM25 over symbol names [candidate]

- What: Parse non-test code files with tree-sitter. Store each definition (function, class, constant, config key) with name, path, signature, docstring and body. Search with BM25 over split identifiers (camelCase and snake_case parts).
- Change here: Build once per product into SQLite or a Python BM25 index. At query time, search with story words plus names from retrieved docs. Return the top symbols with their body, capped by tokens, in place of grep lines.
- Small corpus: It works for any size. Indexing 100,000 files takes minutes. | Exact names: Yes for names that are defined as symbols. Weak for names that are only string keys in YAML or JSON, which a catalogue handles better.
- One Mac: Yes. py-tree-sitter with grammar packages (a language pack covers 100+ languages); I did not confirm that tags queries ship for all five languages. No GPU.
- Build: 10 to 14 | Run cost: No LLM call. Under 1 second per story.
- Risks: Parsing quirks per language (the tags queries for some grammars have known errors). Large bodies use tokens. Same-name symbols in other components can be distractors; filter by path.
- Test with no LLM: Rank symbols for each story. Check recall of answer-key names in the top 10 to 20 symbols. Compare to grep hits at the same token budget.
- Why: Gives whole definitions with names. Evidence is one self-reported test with no relevance labels. More work than method 1 for a similar gain.
  - Evidence (2026): BM25 over tree-sitter symbol names returns far fewer tokens than chunk RAG for keyword queries | 924 vs 2,887 tokens (Express), 1,834 vs 2,850 (FastAPI), 1,124 vs 4,352 (Gin) | 5 keyword queries per repo, baseline LangChain MiniLM FAISS 512-token chunks. Self-reported, no relevance labels, author says queries favour BM25. | Symbols, not chunks: 3.9x less tokens | https://dev.to/jgravelle/symbols-not-chunks-39x-less-tokens-f6e

### Function-level code embeddings on a narrowed file set [weak]

- What: Cut code into functions with an AST. Embed them with a code model. Search by meaning. Run it only on files that grep or the doc names already point to, so the cost stays small.
- Change here: After method 1 picks 50 to 300 candidate files, split them into functions, embed with a code model (for example CodeRankEmbed, 137M), and rank by story similarity. Add the top 2 to 3 functions to the prompt, as a second source next to exact hits.
- Small corpus: Yes if restricted to candidate files. Full-repo embedding of 100,000 files is too slow and not needed. | Exact names: No. It is weak for exact names; use it only beside exact search.
- One Mac: Yes. 137M model, about 0.5 GB, CPU or Apple GPU through sentence-transformers. Embedding a few thousand functions takes about a minute.
- Build: 8 to 12 | Run cost: No LLM call. 10 to 60 seconds per story on CPU for candidate embedding (can cache).
- Risks: Adds distractors: functions about similar words in other components. CORE-Bench reports a sharp drop for embedding models from classic code search to agentic repo settings. Config questions often hit YAML and constants, not functions. No source found that tests this for config questions.
- Test with no LLM: Embed candidate functions, rank for each story, and measure answer-key name recall and the share of non-key passages in the top 3, with and without this step.
- Why: Evidence is on other tasks (QA, issue fixing). Exact names are the measured need and embeddings are weak there. Try only after methods 1 and 2, as a small extra.
  - Evidence (2026): Semantic search beat grep-based agent search on repo questions | 65.2% vs 46.2% correct; 41.8% of agent failures were at the planner to sub-agent hand-off | SWE-QA repo question answering, vector index vs planner with grep sub-agent; models not named in the abstract. I read only the abstract. | Deep Agentic Search for Repository-Level Code Question Answering: An Empirical Study | https://arxiv.org/abs/2608.01507
  - Evidence (2025): A code embedding model leads other open code models on code retrieval | 60.1 NDCG@10 on CoIR (Jina-Code-v2 58.4, Voyage-Code-002 56.3, OpenAI Ada-002 45.6) | CoIR code retrieval benchmark, model card numbers, no independent replication found. Not tested on configuration questions. | nomic-ai/CodeRankEmbed model card | https://huggingface.co/nomic-ai/CodeRankEmbed
  - Evidence (2025): Adding semantic search to a grep agent raised accuracy; the effect was larger on big repos | 12.5% average accuracy gain (range 6.5% to 23.5%); code retention +2.6% on repos with 1,000 or more files | Cursor internal context benchmark and online A/B test, several frontier models. Vendor numbers, not public data. | Improving agent with semantic search (Cursor) | https://cursor.com/blog/semsearch

### Repository map (Aider style) [not for this tool]

- What: A short outline of the repo: files and their key definitions, ranked by a graph of which file uses which. It fits a small token budget. The LLM sees the outline and picks where to look.
- Change here: Build a map of the product (tree-sitter definitions, ranked by references, biased to story names). Put about 1,000 tokens of it in the prompt, or use it to pick files for method 1.
- Small corpus: Made for one repo, so yes, but it shows names, not values or sentences. | Exact names: Partly. It lists definition names but no defaults or comments.
- One Mac: Yes. Tree-sitter only.
- Build: 6 to 8 | Run cost: None.
- Risks: The map holds no facts, so the generation step cannot cite a documented fact from it. It adds low-value passages and can invite guessed names.
- Test with no LLM: Check how many answer-key names appear in a 1,000 token map. Expected: few names, no defaults.
- Why: The prompt needs passages that state facts with defaults. A map lists names only, and no source shows a gain for configuration questions.
  - Evidence (2024): Aider ranks files with a graph algorithm and fits the result to a token budget | default budget 1k tokens (--map-tokens) | Aider documentation. No retrieval accuracy number given. Built to help an LLM edit code, not to answer configuration questions. | Aider: Repository map | https://aider.chat/docs/repomap.html

### Agentic multi-step ripgrep search [weak]

- What: An LLM agent runs search commands in a loop, reads files, and decides when to stop, as coding agents do.
- Change here: Replace the three-pattern step with a loop of up to 5 to 10 tool calls (search, open file, search again), run by the local 27B model, and keep the passages it reads.
- Small corpus: It is made for big repos and open tasks. | Exact names: Yes when the agent picks good patterns; the present 3-pattern agent already shows the weakness.
- One Mac: A 27B model with a 16,384 token window fills up fast in a loop.
- Build: 8 to 12 | Run cost: 5 to 10 extra LLM calls per story, minutes on a local 27B model.
- Risks: Slow, hard to test, noisy, and the small context window limits it. More distractors from wandering.
- Test with no LLM: Hard: the agent needs an LLM. Test with a hosted model and count answer-key names in the passages it kept.
- Why: Costly and hard to control. The only matched evidence found is against it. Scripted search (method 1) keeps the exact-name benefit with no loop.
  - Evidence (2026): A grep sub-agent design did worse than a vector index for repo question answering and failed silently | 46.2% vs 65.2% correct; 41.8% of failures at hand-off; cost per correct answer more than 2x | SWE-QA, abstract only; models not named. | Deep Agentic Search for Repository-Level Code Question Answering: An Empirical Study | https://arxiv.org/abs/2608.01507

Key claims:
- [high] Semantic search answered 65.2% of repo questions correctly against 46.2% for a grep sub-agent (SWE-QA, abstract read only). This argues against agentic grep as the main method, but it does not say exact-name scripts fail. | 65.2% vs 46.2% | https://arxiv.org/abs/2608.01507
- [medium] Adding semantic search to a grep agent gave a 12.5% average accuracy gain (6.5% to 23.5%), with the biggest retention effect (+2.6%) on repos of 1,000 or more files. Vendor data. Supports using exact search together with meaning search, not either alone. | 12.5% | https://cursor.com/blog/semsearch
- [medium] Whole-function chunks beat fixed chunks in code retrieval, but the gain is small: Recall@5 +1.8 to +4.3 on RepoEval and +0.7 to +1.1 on SWE-bench Lite. Do not expect a large gain from chunk shape alone. | +0.7 to +4.3 points | https://arxiv.org/html/2506.15655v2
- [medium] Static extraction found 95% of the options that 7 Java programs read, more than their docs list. This supports building an option catalogue with a script, at least for names. | 95% | https://2011.icse-conferences.org/content/static-extraction-program-configuration-options.html
- [medium] A code embedding model scores 60.1 NDCG@10 on CoIR against 45.6 for OpenAI Ada-002. It is small (137M) and local, but the test is not about configuration questions. | 60.1 vs 45.6 | https://huggingface.co/nomic-ai/CodeRankEmbed

Notes: I looked for: direct studies of LLM answers about product configuration or security behaviour that use code retrieval (none found); a benchmark of retrieval of default values and option names (none found; SWD-Bench, FreshStack and a documentation hybrid-search paper came up but are about other tasks); evidence that adding neighbour lines to grep hits helps (no source found; only your own observation); a number for removing test files (no source found; only your own 43 of 100); primary papers for the "BM25 beats embeddings on code at scale" claims (only secondary blogs, not used). I read only the abstract of the SWE-QA paper (the PDF text did not load), and the abstract of CORE-Bench (2606.11864), which gives no scores. The Aider docs give no accuracy number; a repo-map paper was not found. The claim that Claude Code dropped vector search came from a secondary source; I did not use it. CodeRAG-Bench result tables could not be read, so I give no number from it. Whether tree-sitter tags queries ship for Ruby, Java, C#, Go and TypeScript was not confirmed. Build-hour and runtime figures are my estimates. All gains here come from other data and models; they show what is likely, not what this tool will gain.

## Topic domain: unused

**Best idea:** unused

Notes: unused

## Topic evaluation: How to measure a search step with few labelled stories and no overfitting (metrics, labels, small-n statistics, held-out check, distractor tests, retrieval-to-answer link)

**Best idea:** Build one no-LLM scoring script first: for each of the 15 stories, count answer-key names (and names with their description sentence) inside a 3,000 and a 6,000 token budget, plus the share of off-key and distractor tokens, and compare variants by paired per-story differences with intervals grouped by product. Fix the variant list before looking at a small lock-box of unused stories, and use per-passage LLM scoring (eRAG style) only on the last two or three variants to confirm that recall becomes better requirements.

### Name-recall at a token budget, with a name-to-sentence check (the main metric) [strong candidate]

- What: For each story, take the answer-key names. Cut the retrieved text to a fixed budget (3,000 and 6,000 tokens, in rank order). Count how many names appear, and how many appear within a window next to the sentence that describes them. Report also the share of tokens from pages the key does not name.
- Change here: No change to the search. Add one script that scores any retrieval variant on the 15 stories. Primary metric: names found at 3k and 6k tokens. Secondary: names with their description sentence, and off-key token share. Same idea as token-level recall and precision.
- Small corpus: Yes. It needs only the answer keys and works on any corpus size. | Exact names: Yes. It counts exact names by string match, so it rewards the finds that matter here. Use case-insensitive match plus a variant list for each name.
- One Mac: Plain Python and a tokenizer. Seconds for 15 stories. No model needed.
- Build: 3 to 5 | Run cost: None for the metric. No LLM calls.
- Risks: The keys were written from the same pages, so the metric is optimistic (as the BM25 simulation already shows). A name can appear in an unrelated sentence, so the description-window check is needed. Do not use it as the only metric: Chroma shows recall can be high while precision is poor.
- Test with no LLM: This is the no-LLM test. Run every variant (query text, BM25, page units, fusion) at 3k and 6k tokens. Compare per story, paired. Also count distractor tokens (pages not in the key, and same-word passages from the wrong component).
- Why: It is the measurement the tool lacks. It uses the keys it already has, runs in seconds, and matches the stated goal (names plus their sentence in 3,000 to 6,000 tokens). Evidence for the exact metric on this data is only likely, not shown.
  - Evidence (2024): Token-level recall, precision and IoU (not document-level hits) are used to compare retrieval set-ups on a budget of fixed chunks; best recall 91.9, but best precision only 8.0 and worst 1.4 (percent) | recall 91.9 +/- 26.5 (LLM chunker); precision 8.0 (best), 1.4 (worst, 800-token chunks with overlap); 472 queries, 5 corpora, 328,208 tokens | Chroma study, text-embedding-3-large, n=5 chunks; questions made by an LLM; compares chunkers, not names | Evaluating Chunking Strategies for Retrieval | https://www.trychroma.com/research/evaluating-chunking
  - Evidence (2025): RAGAS context recall is the share of reference claims supported by the retrieved context; a non-LLM variant counts reference contexts found. The name-recall metric is a string-match form of this and needs no LLM. | formula: supported reference claims / total reference claims; NonLLMContextRecall = relevant contexts retrieved / reference contexts | Official RAGAS documentation (definition only, no benchmark number) | Ragas: Context Recall | https://docs.ragas.io/en/latest/concepts/metrics/available_metrics/context_recall/

### Paired per-story differences with bootstrap/randomization intervals and a power check [strong candidate]

- What: Compare two search variants on the same stories. Compute the score difference per story. Report the mean difference with a paired bootstrap or randomization interval. Do not use Wilcoxon or sign tests when n is 15. Say clearly which differences the sample can detect.
- Change here: Every comparison on the 15 stories reports mean paired difference, 95% interval, and number of stories where the new variant wins or loses. Cluster by product (3 products), because stories from one product are not independent. Fix the list of variants before you look.
- Small corpus: Yes. It is about the number of queries, not the corpus. | Exact names: Not about retrieval itself. It is the way to judge any name-recall difference.
- One Mac: scipy or numpy. Seconds.
- Build: 2 to 3 | Run cost: None.
- Risks: With 15 stories (3 products), only large effects are detectable. Power papers suggest about 50 to 150 topics for small effects, so expect wide intervals. A gain seen on one product only is a weak result. Many variants tried means chance wins; correct for the number of tries.
- Test with no LLM: Pure script on per-story name-recall at 3k and 6k tokens. Add a per-story win/loss/tie count. Add a leave-one-product-out view.
- Why: Cheap and needed. It stops the student from calling noise a gain. The papers show methods, but none shows a 15-query design, so small-n limits are stated by reasoning, not by data.
  - Evidence (2024): Compare per-question differences, not separate means. Paired analysis cuts variance when two systems have correlated item difficulty; clustered standard errors can be about 3 times larger than naive ones when items are grouped | variance cut by about one third at correlation 0.5; clustered SE 1.34 vs naive 0.44 on DROP (ratio about 3.05); rule of thumb about 1,000 items for a 3-point effect at 80% power | Statistical paper on LLM evals, formulas plus examples with real eval data; items are questions, not queries | Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations | https://arxiv.org/html/2411.00640
  - Evidence (2007): t-test, bootstrap and randomization tests mostly agree; Wilcoxon and sign tests detect less and can falsely signal. At 10 to 50 topics the bootstrap gives lower p-values than the others, which raises false-positive risk | agreement falls as topics fall from 50 to 10; bootstrap p-values lower at small n (no single p-value given in the abstract I read) | TREC ad-hoc runs, MAP, systems compared by paired tests; abstracts and summaries only, full texts not opened | A Comparison of Statistical Significance Tests for Information Retrieval Evaluation (2007) and the 2009 follow-up on agreement at varying sample sizes | https://ciir-publications.cs.umass.edu/pub/web/getpdf.php?id=744
  - Evidence (2008): Judging many topics shallowly gives more power than few topics deeply; papers cite about 150 topics to separate TREC systems reliably, vs about 50 in older work | about 150 topics (secondary citations); exact power table not read | TREC-style system comparison, MAP; I found only the abstract page and citing papers | Statistical Power in Retrieval Experimentation | https://people.eng.unimelb.edu.au/ammoffat/abstracts/wmz08cikm.html

### Frozen development/test split with a fixed variant list (anti-overfitting protocol) [candidate]

- What: Split stories before more tuning. Tune only on the dev part. Keep a few stories as a lock-box. Write the final variant list and its metric before you look at the lock-box. Run the lock-box once. Report all variants tried.
- Change here: All 15 keyed stories are already used for tuning, so they are now a dev set. Make the few unused stories into the lock-box and write a short key for them (names only, 20 minutes each) before any run. Prefer a whole unused product if one exists. Count every variant tried.
- Small corpus: Yes. It is process, not model. | Exact names: Not applicable.
- One Mac: Yes. No compute.
- Build: 1 to 2 plus the time to write 3 to 5 new keys | Run cost: None.
- Risks: With 15 dev stories already used, the dev score is inflated and the lock-box is tiny (a few stories). It can confirm a big effect or reveal a collapse, not a small gain. I found no paper that gives a rule for a lock-box this small; this method is standard practice, not a measured result.
- Test with no LLM: Name-recall on the lock-box stories after the key is written. Compare dev gain and lock-box gain: a large drop means overfitting.
- Why: Strong practice but little published evidence for a set this small. The lock-box can only detect large effects or a collapse.
  - Evidence (2008): Adding items one at a time until a result is significant biases both power and significance in favour of a finding | no single number; stated as a bias warning in the abstract | Retrieval experimentation paper, abstract page only | Statistical Power in Retrieval Experimentation | https://people.eng.unimelb.edu.au/ammoffat/abstracts/wmz08cikm.html
  - Evidence (2024): Evals are experiments on a sample of a larger population of questions; the error bar says how a result moves on new questions | no number for lock-box design; the paper gives sampling formulas | Statistical paper on LLM evals | Adding Error Bars to Evals | https://arxiv.org/html/2411.00640

### Distractor stress test (build wrong-component and same-word passages, and test the LLM) [candidate]

- What: Take a good context. Add passages that share words but describe another component (for example an adapter option when the story is about the server). Count how many wrong facts the LLM states. Also count distractor tokens that each search variant retrieves, with no LLM.
- Change here: Make a list per product of known distractor passages (same option name, wrong component). Score each retrieval variant on the number of these in the 3k to 6k budget (no LLM). Then run the LLM on a clean and on a spiked context for a few stories and compare wrong statements.
- Small corpus: Yes. Distractors are common in small doc sets with repeated option names. | Exact names: Yes. It targets passages that share exact names with the wrong component.
- One Mac: Counting needs no model. The spiked LLM test can run on the 27B model through Ollama; a few stories take minutes.
- Build: 4 to 6 | Run cost: None in production. In testing, 2 LLM runs per story.
- Risks: Evidence is from short-answer QA and small old models, so the size of the effect for a 27B model on long requirements is only likely. The prompt writes a note for each passage, which may reduce the harm; this is not measured. A wrong fusion method can add distractors, so always report this count.
- Test with no LLM: For each variant, count distractor tokens and distractor passages in the budget, and the share of tokens from pages the key does not name. A BM25 over exact names may raise the count; this metric shows it.
- Why: Matches the worst measured fault (wrong facts from same-word passages). The no-LLM count is cheap and valuable. The LLM spike test is useful for the thesis but costly to build.
  - Evidence (2024): Passages that look like the answer but do not contain it hurt more than random ones: one distractor cut accuracy, and distractors chosen by a hard retriever hurt most | Llama2-7B: gold only 0.5642; plus 1 distractor 0.4283 (gold near), 0.4586 (far); 18 distractors 0.2348 (far); hard-negative distractors 0.4068 / 0.3815 / 0.3626 for 1, 2, 4 | Natural Questions, 100-word Wikipedia passages, 4-bit 2 to 7B models, short factual answers, not long generation | The Power of Noise: Redefining Retrieval for RAG Systems | https://arxiv.org/html/2401.14887v4
  - Evidence (2024): Models trust false retrieved text even when they know the fact; they rarely detect it | accuracy 77 to 91% with no documents falls to 9 to 17% with counterfactual documents; error detection 1 to 8% | RGB benchmark, ChatGPT and Qwen-7B-Chat, English and Chinese questions | Benchmarking Large Language Models in Retrieval-Augmented Generation | https://arxiv.org/html/2309.01431
  - Evidence (2024): Noise (irrelevant passages) at a lower share costs little; at 80% it costs a lot | ChatGPT EN 96.33 at 0% noise, 94.67 at 20%, 76.00 at 80%; ChatGLM2-6B 91.33 to 57.33 | RGB, short answers, 6 older models of 6B to ChatGPT size | Benchmarking Large Language Models in Retrieval-Augmented Generation | https://arxiv.org/html/2309.01431

### LLM-assisted labelling of passage relevance, checked against a human sample [candidate]

- What: An LLM marks each retrieved passage: does it contain a needed fact, is it a distractor, is it about another component. A human checks a sample. This gives labels beyond the answer-key names, for example 'is this sentence the one that describes the name'.
- Change here: Use a hosted LLM (a different family from the generator) to label the passages in the budget for each story, with the key and the story in the prompt. Check 10 to 15 percent by hand and report agreement. Use the labels only for the secondary metrics, not as the main score.
- Small corpus: Yes. About 15 stories times 8 passages is a small labelling job. | Exact names: Partly. An LLM sees a name in a wrong component only if the prompt asks for it.
- One Mac: Labeller runs as a hosted model in tests. A 27B local model can also do it; speed about minutes per story.
- Build: 4 to 6 | Run cost: None in production (a test tool). About 8 LLM calls per story per variant in testing.
- Risks: Judge leniency, prompt sensitivity, and bias toward LLM-based retrieval (a search that uses an LLM, like the code agent, may be scored too high). Never let the generator family judge its own context.
- Test with no LLM: The label step uses an LLM, but name-recall (method 1) needs none. Check the LLM labels against name-match labels: where both exist, they must agree.
- Why: Useful for secondary labels at low cost. Evidence shows large prompt sensitivity and leniency, so use it only with a human sample check and never as the main score.
  - Evidence (2024): With a tuned prompt an LLM labeller matches human assessors, but the result changes much with the wording | Cohen kappa 0.64 for the best prompt vs TREC gold; range 0.20 to 0.64 over 32 prompts; paraphrases of the best prompt 0.50 to 0.72; crowd workers 0.24 to 0.52; when LLM says relevant it agrees 94%, when it says not relevant 68% | TREC-Robust 2004, 3,000 topic-document pairs, in-house GPT-4 at temperature 0, prompts tuned on gold labels | Large language models can accurately predict searcher preferences | https://arxiv.org/html/2309.10621v3
  - Evidence (2025): LLM judges are more lenient than humans, miss real system differences, and rank LLM-based rankers too high | kappa 0.20 to 0.27 on graded labels (Gemini 1.5), 0.36 to 0.46 binary; with human labels the oracle ranker beats the Gemini ranker (NDCG@10 0.892 vs 0.747), with the LLM judge the order flips (0.864 vs 0.947) | TREC DL 2019 and 2020 (43 and 54 queries), reranking top 100 BM25, Gemini judges; preliminary | Rankers, Judges, and Assistants: Towards Understanding the Interplay of LLMs in Information Retrieval Evaluation | https://arxiv.org/html/2503.19092v2
  - Evidence (2024): Circularity warning: runs that use an LLM as final ranker inflate LLM-judge scores; the authors say only humans give a gold standard. No number read. | no single number read (secondary summary only) | TREC 2024 RAG track discussion; abstract and summaries only | LLM-based relevance assessment still can't replace human relevance assessment | https://arxiv.org/html/2412.17156v2

### Downstream-aware retrieval scoring (eRAG style: judge each passage by what the LLM does with it alone) [candidate]

- What: Instead of asking if a passage is relevant, run the LLM on each passage alone and score the answer against the key. The passage score is its downstream score. Average over the set. Published work shows this matches end-to-end results better than relevance labels.
- Change here: For a few variants, give each retrieved passage alone to the LLM (with the story) and count supported key names or key facts in the output. Use it to check that a recall gain becomes a requirement gain. Use only on a final short list, not for tuning.
- Small corpus: Yes. Cost grows with passages times stories, not corpus size. | Exact names: Indirect. It counts only names the LLM writes, so it checks usefulness, not exact-name recall.
- One Mac: Yes with the local 27B model, but about 8 calls per story per variant at several seconds each; hours for a full matrix.
- Build: 6 to 8 | Run cost: None in production. About 8 extra LLM calls per story per variant in testing.
- Risks: Needs a way to score the LLM output against the key (name match or a judge). Each passage alone lacks the others, so synergy (name in one passage, description in another) is lost. Noisy at 15 stories. Only likely to hold for long generation; it was shown for short answers.
- Test with no LLM: Not possible: it needs generation. Use it as a second step after the no-LLM name-recall metric picks the finalists.
- Why: Best published link between retrieval scores and answers, but shown only for short answers. Too costly for tuning here; keep for 2 or 3 final variants.
  - Evidence (2024): Scoring each passage by the downstream result correlates with end-to-end RAG quality much better than relevance labels | Kendall tau (BM25 retrieval) eRAG 0.529 on NQ, 0.486 TriviaQA, 0.629 HotpotQA, 0.592 FEVER, 0.504 WoW; document-contains-answer 0.361 / 0.313 / 0.396; KILT provenance labels 0.216 / 0.187 / 0.139; Mistral-7B annotation 0.060 / 0.189 / 0.034 (table read from the HTML, abstract says the gain is 0.168 to 0.494) | 5 KILT tasks, T5-small FiD reader with 50 documents, short answers; not long generation, not code | Evaluating Retrieval Quality in Retrieval-Augmented Generation (eRAG) | https://arxiv.org/html/2404.13781v1
  - Evidence (2025): Retrieval relevance (nDCG) has only a small positive link with answer utility, and the link shrinks as more passages are given | Pearson r only in figures, no value in the text; k = 2, 5, 10, 15 passages; DL19 43 queries, DL20 54 queries; Llama-3-8B | TREC DL, MS MARCO passages, BM25 and MonoT5, utility is change in BERTScore F1 over no-retrieval | Is Relevance Propagated from Retriever to Generator in RAG? | https://arxiv.org/html/2502.15025v1

### Context precision / context recall of RAGAS and ARES-style judge with prediction-powered intervals [weak]

- What: RAGAS asks an LLM if each retrieved chunk helps or if reference claims are supported. ARES trains LLM judges and corrects their errors with a small human-labelled set to give confidence intervals. Both are made for large evaluation sets.
- Change here: Not as the main metric. Possible use: RAGAS-style context precision with the story's key as reference, as an extra check next to name-recall. ARES needs hundreds of human labels, which this tool does not have.
- Small corpus: RAGAS yes (no training). ARES no: it needs hundreds of labels and judge training. | Exact names: No. These metrics judge meaning with an LLM and do not count exact names.
- One Mac: RAGAS is a Python package that calls any LLM. ARES needs fine-tuning of a judge model, heavy for a Mac.
- Build: RAGAS 2 to 3; ARES more than 15 | Run cost: One LLM call per chunk and per claim, per story, in testing only.
- Risks: The judge LLM is lenient and prompt-sensitive (see method 5). Scores move with the judge model. ARES intervals are not valid with 15 labels.
- Test with no LLM: Not possible for RAGAS (LLM-based). The non-LLM variants (string match of reference contexts, ID match) are possible and equal method 1.
- Why: Made for large sets and meaning-level judging. For this tool, plain name-recall is cheaper and more exact. ARES needs too many labels. RAGAS precision is only a minor extra.
  - Evidence (2024): ARES gives intervals using a few hundred human labels plus many LLM-judged samples (prediction-powered inference) | 'a few hundred' human annotations; 95% intervals; example 0.606 with interval about [0.547, 0.664] on 4,421 examples; coverage above 95% claimed in a secondary summary, not checked | KILT, SuperGLUE and AIS tasks, trained judges, thousands of questions | ARES: An Automated Evaluation Framework for Retrieval-Augmented Generation Systems | https://arxiv.org/pdf/2311.09476
  - Evidence (2025): RAGAS context precision is rank-sensitive: an irrelevant chunk in first place lowers the score, in second place it does not | no benchmark number; definition only | Official RAGAS documentation | Ragas: Context Precision | https://docs.ragas.io/en/latest/concepts/metrics/context_precision.html

Key claims:
- [high] Retrieval metrics and answer quality are only weakly linked: nDCG vs answer utility showed a small positive correlation that falls as more passages are given (k up to 15, 43 and 54 queries, Llama-3-8B). | small positive r (values only in figures, none read) | https://arxiv.org/html/2502.15025v1
- [high] Scoring each passage by what the LLM does with it tracks end-to-end quality far better than relevance labels (Kendall tau, BM25, T5 FiD reader, short answers). | eRAG 0.529 to 0.629 vs KILT provenance labels 0.019 to 0.216 and answer-containing 0.313 to 0.396 | https://arxiv.org/html/2404.13781v1
- [high] Same-topic distractor passages hurt more than random ones: one distractor lowered accuracy from 0.5642 to 0.4283 (Llama2-7B, Natural Questions); hard-negative distractors gave 0.4068 / 0.3815 / 0.3626 for 1, 2, 4. | 0.5642 to 0.4283 with one distractor | https://arxiv.org/html/2401.14887v4
- [high] LLM relevance labels can match humans only with a tuned prompt, and are fragile: kappa 0.20 to 0.64 over 32 prompts, 0.50 to 0.72 over paraphrases; LLM judges also favour LLM-based rankers (oracle 0.892 vs 0.747 by humans, 0.864 vs 0.947 by Gemini judge). | kappa 0.64 best; 0.20 worst | https://arxiv.org/html/2309.10621v3
- [high] Compare systems by paired per-item differences; group-clustered errors can be about 3 times larger than naive ones; a 3-point effect needs about 1,000 items at 80% power, so 15 stories can only show large effects. | clustered SE 1.34 vs 0.44; n about 969 | https://arxiv.org/html/2411.00640
- [medium] Token-level recall alone hides waste: chunkers with 91 percent recall had precision 1.4 to 8.0 percent. Report recall and precision together at a fixed budget. | recall 91.9, precision 8.0 best / 1.4 worst | https://www.trychroma.com/research/evaluating-chunking

Notes: Looked for: retrieval metrics in RAG, token-budget recall, LLM labelling errors, small-n paired tests, power, distractor tests, retrieval-to-answer link. Not found: any paper on RAG retrieval evaluation with only 15 queries, or a rule for a lock-box of a few stories (the 1,000-item and 150-topic figures show the problem, not a fix). Not found: a study of retrieval gain vs long, product-specific requirement writing; all link studies use short-answer QA with small readers (T5-small, Llama-3-8B, 2 to 7B models), so transfer to a 27B generator is only likely. Not found: tests of keyword stuffing or name-copy attacks on LLM relevance judges. Several sources I read only as abstracts or search summaries (Webber/Moffat/Zobel 2008, Smucker 2007 and 2009, Clarke and Dietz 2024); their numbers are marked as such. Two PDFs (RGB, Thomas) were read through the HTML versions; Tian et al. gives Pearson r only in figures. The eRAG table values were extracted from HTML and should be checked in the PDF before citing. The RAGAS context-entities-recall metric was not on the page I read. The CodeRAG-Bench paper (https://arxiv.org/abs/2406.14497) was seen only through search snippets: it says retrievers struggle with low lexical overlap and that annotated gold documents give an upper bound; no number was read, so it is not used as evidence. Two other points: statistical-power advice from large benchmarks (about 1,000 items) cannot be met here, so state the limit in the thesis and prefer large, paired, per-story-consistent effects; and with 3 products, report each product alone, not only the pooled mean."

## Topic hybrid: Word search (BM25 and sparse) together with dense search: methods, fusion, and identifier tokenization

**Best idea:** Add a BM25 index (bm25s, identifier-aware tokenizer that keeps the whole name and its parts) over the same chunks, query it with the story text, merge with dense scores by one tuned weight, and let the existing cross-encoder rerank the merged 30. This is cheap, needs no new model or LLM call, and attacks the measured fault of missed exact names; test the gain first with the answer-key name count and no LLM.

### BM25 index beside the dense index, with the story text as query [strong candidate]

- What: BM25 scores a passage by how many query words it holds, with rare words counting more. It finds exact names such as option keys. Dense search finds passages with a similar meaning. Run both and merge the lists.
- Change here: Build a BM25 index (bm25s, Python) over the same chunks. Query with story title, sentence and criteria, with no fixed keyword list. Take 30 from BM25 and 30 from dense, merge, then rerank with the cross-encoder as today.
- Small corpus: Yes. BM25 needs no training and works on 45 to 70 files. IDF statistics are noisy on a small corpus, but exact names are rare words, so they still score high. | Exact names: Yes, if the query holds the name. If the story does not hold the name (it says 'session timeout', the key is 'ssoSessionIdleTimeout'), BM25 finds it only by chance.
- One Mac: Yes. bm25s needs only NumPy and SciPy. Index of 1 MB of text builds in under a second (my estimate). No model.
- Build: 3 to 5 with tests | Run cost: No LLM call. Milliseconds for each story.
- Risks: Long story text gives many common words and more weak matches. Same-word distractors (the adapter 'truststore' page) match BM25 just as well, so more distractors can enter the candidate list. The reranker must remove them. No evidence in my sources that fusion lowers distractor rate.
- Test with no LLM: For each of 15 stories, build the passage block with old and new search. Count answer-key names found in the block text (the 87/46/31 count), count tokens, and count the share of text from pages the key does not name. Use leave-one-product-out for weights.
- Why: Cheap, no model, matches the measured fault (missed exact names). Evidence is from other data and one preprint, so the gain here is likely, not shown.
  - Evidence (2025): Hybrid of BM25 and dense beats both alone on a code question task with citations | citation accuracy BM25 74%, dense 78%, hybrid 92% (recall 61, 85, 91) | 180 questions over 30 Python repos (about 29,900 files), BM25 plus BGE-base, weights 0.45/0.55. Single-author preprint, own benchmark | Citation-Grounded Code Comprehension: Preventing LLM Hallucination Through Hybrid Retrieval and Graph-Augmented Context | https://arxiv.org/html/2512.12117v1
  - Evidence (2021): Dense retrievers fail on exact entities; BM25 is a robust zero-shot baseline | no number read (abstract text only: dense retrievers 'drastically underperform sparse methods' on EntityQuestions) | EntityQuestions, simple questions about Wikidata entities, dense retriever vs BM25 | Simple Entity-Centric Questions Challenge Dense Retrievers | https://arxiv.org/abs/2109.08535
  - Evidence (2024): Adding BM25 to embeddings cut retrieval failures | failure rate at top 20: 5.7% (embeddings) to 2.9% (with BM25); 1.9% with a reranker on top | Vendor blog; codebases, fiction, ArXiv, science papers; Gemini embeddings with context-added chunks, Cohere reranker over top 150. Not peer reviewed | Introducing Contextual Retrieval | https://www.anthropic.com/news/contextual-retrieval

### Score fusion with a weighted sum (convex combination), not rank fusion [candidate]

- What: To merge two result lists you can add ranks (RRF: 1/(60+rank)) or add normalised scores with one weight. RRF ignores score size. The weighted sum keeps it and needs one tuned weight.
- Change here: Min-max normalise BM25 and dense scores per query, then score = a*dense + (1-a)*BM25. Tune a on the 15 labelled stories (one number). Keep RRF as a fallback. The cross-encoder then reranks the merged top 30.
- Small corpus: Yes. One parameter, needs only a few labelled queries. SciFact and NFCorpus are small corpora. | Exact names: Indirect: it only merges. The gain comes from the BM25 side.
- One Mac: Yes. Pure arithmetic.
- Build: 1 to 2 on top of method 1 | Run cost: None.
- Risks: The weight is tuned on 15 stories that are already used for tuning: over-fit risk. The gap between RRF and convex (about 0.02 to 0.03 nDCG) is small next to the gain from adding BM25 at all. If a cross-encoder reranks after, the fusion choice matters less (likely, not measured in my sources).
- Test with no LLM: Same name-recall count. Compare RRF k=60, convex with a in {0.3..0.8}, with the cross-encoder on and off. Show the curve, pick a flat region.
- Why: Small but shown gain over RRF on public data. Cheap. Do it as a switch inside method 1, not as a separate project.
  - Evidence (2022 (TOIS 2023)): Convex combination beats RRF on every dataset in the table, and RRF beats the weaker single method on most | nDCG: SciFact RRF 0.730 vs convex 0.753 (BM25 0.698, dense 0.681); NFCorpus 0.312 vs 0.327; FiQA 0.464 vs 0.496; HotpotQA 0.675 vs 0.699 (BM25 0.682, dense 0.520) | BM25 (PISA) and all-MiniLM-L6-v2 on MS MARCO, NQ, Quora and 6 BEIR zero-shot sets; convex alpha tuned with few examples | An Analysis of Fusion Functions for Hybrid Retrieval | https://arxiv.org/html/2210.11934

### Identifier-aware tokenizer for BM25 (split and keep whole) [candidate]

- What: Plain tokenizers treat 'ssoSessionIdleTimeout' or 'KC_HTTP_PORT' as one rare word. Split it on case and _ - . and also keep the whole form. Then both 'session idle' and the exact key match.
- Change here: Custom tokenizer for the BM25 index and the query: lowercase whole token, plus parts split on underscore, hyphen, dot, camelCase and digits. Handle macros in the template product as text. Store the original identifier as one field.
- Small corpus: Yes. | Exact names: Yes. This is the point of the method.
- One Mac: Yes. A few lines of Python.
- Build: 1 to 2 | Run cost: None.
- Risks: No peer-reviewed number for the split-and-keep rule: open-source tool docs only (e.g. ripvec-core, veles-core), no measurement. Splitting creates common parts ('session', 'timeout') that match many pages and can add distractors. The fix is to keep the whole token with a higher weight.
- Test with no LLM: A/B on the name-recall count: tokenizer off, split only, split plus whole. Also list answer-key names that no tokenizer variant finds.
- Why: Fits the fault directly and costs little. The evidence for splitting itself is only tool docs, so test it as an A/B.
  - Evidence (2026): For code retrieval, plain word-level BM25 beat dense and beat BPE tokens, and BPE cost 9x more build time | exact match 0.55 (word) vs 0.50 (BPE) vs 0.39 (E5-large dense) at 4K context; 0.60 / 0.59 / 0.52 at 16K | Long Code Arena code completion, repo-level context. Note: no camelCase splitting was used there, so it does not test splitting | Do Not Treat Code as Natural Language: Implications for Repository-Level Code Generation and Beyond | https://arxiv.org/html/2602.11671v1

### BM25F with fields (title, headings, body) [weak]

- What: BM25F scores one document with several fields. A word in the title counts more than the same word in the body. Weights are set per field.
- Change here: Give each chunk fields: page title, heading path, body. Boost title and heading terms, for example 3x and 2x. Do it by repeating or weighting the terms inside bm25s, or use a library with field support.
- Small corpus: Fields help when headings carry the setting name, which is common in config docs. Not shown. | Exact names: Partly: option names often sit in headings.
- One Mac: Yes.
- Build: 3 to 4 | Run cost: None.
- Risks: Extra weights to tune on 15 stories: over-fit. Boosting headings may pull pages that name a topic but hold no detail, and so add distractors.
- Test with no LLM: Name-recall and wrong-page share with field weights 1/1/1 against 3/2/1. Stop if no gain.
- Why: No number found for it. Try only after methods 1 to 3, and only as a two-weight test.
  - Evidence (2016): No solid measured gain found. The ADCS 2016 paper questions whether title boosting helps at all | no source found with a number | Search result listing only; I did not read a paper with BM25F numbers | Revisiting title field boosting (ADCS 2016) and the BM25F tech reports | https://bevankoopman.github.io/papers/adcs2016-titles.pdf

### Learned sparse retrieval (SPLADE-v3) [weak]

- What: A BERT model turns text into a sparse word-weight list, including related words it adds itself. Search runs like BM25 on these weights. It can match 'login' to 'authentication'.
- Change here: Encode chunks and query with SPLADE-v3, store sparse vectors, add it as a third list in the fusion. Or use it in place of BM25.
- Small corpus: Works on small corpora but its gain over BM25 is semantic matching, which the dense model already gives. | Exact names: Weak. It uses word pieces, so a rare key is split into pieces and may be diluted or dropped. I found no source that tests identifiers.
- One Mac: Yes, BERT-base size, CPU or Apple GPU. 45 to 70 files encode in minutes.
- Build: 5 to 8 | Run cost: One query encoding, below one second.
- Risks: The model is trained on web questions, not code or config keys. It adds expansion words, which can pull distractors. More code than method 1 with no proof of a gain on exact names.
- Test with no LLM: Name-recall: BM25 + dense against BM25 + dense + SPLADE. Needs a local model download.
- Why: Its strength is meaning, which dense search covers. Exact names are the fault. Spend the hours on methods 1 to 3.
  - Evidence (2024): SPLADE-v3 has the best BEIR average among SPLADE models but is not strictly better than BM25 everywhere | BEIR 13-set average nDCG@10 51.7 (SPLADE++ 50.7); significantly better than BM25 on 41 of 44 query sets, worse on 3 (Touche-2020 and two TREC-MQ sets); SciFact 71.0, NFCorpus 35.7 | BEIR and other query sets, trained on MS MARCO, BM25 baseline from the paper's meta-analysis | SPLADE-v3: New baselines for SPLADE | https://arxiv.org/html/2403.06789v1

### BGE-M3 (dense, sparse and multi-vector from one model) [weak]

- What: One embedding model with three outputs: a dense vector, a sparse word-weight list, and per-token vectors. It reads up to 8,192 tokens, so a whole page fits, unlike mpnet with 384.
- Change here: Replace mpnet with BGE-M3 for whole pages or long sections. Use its dense and sparse scores as two lists in the fusion. Keep the cross-encoder.
- Small corpus: Yes, size does not matter for it. | Exact names: The sparse head may help; not shown for identifiers.
- One Mac: Likely. About 570M parameters (from memory, no source read). Open on Hugging Face, usable via sentence-transformers or FlagEmbedding; slower than mpnet on CPU for long pages.
- Build: 4 to 6 | Run cost: Embedding long pages is slow on CPU. Query side is small.
- Risks: Changes the embedding model, which the project locked. The 384-token limit problem can be fixed more cheaply by shorter chunks. No proof here for identifiers.
- Test with no LLM: Name-recall with mpnet chunks against BGE-M3 whole pages, each with and without BM25.
- Why: Interesting for the long-page limit but not tested on this kind of data by me. Revisit only if methods 1 to 3 leave a gap.
  - Evidence (2024): One model supports dense, sparse and multi-vector retrieval, inputs up to 8,192 tokens | 8,192 tokens; no retrieval score read | Paper abstract only (multilingual, cross-lingual, long-document benchmarks). I did not read the tables, and no English technical-docs test | M3-Embedding: Multi-Linguality, Multi-Functionality, Multi-Granularity Text Embeddings | https://arxiv.org/abs/2402.03216

Key claims:
- [medium] Hybrid (BM25 plus dense) beat each alone on code comprehension with exact citations: citation accuracy 92% against 74% BM25 and 78% dense. Single preprint, own benchmark. | 92% vs 74% vs 78% | https://arxiv.org/html/2512.12117v1
- [high] Weighted-sum fusion beats RRF on all 9 datasets tested (for example SciFact 0.753 vs 0.730, FiQA 0.496 vs 0.464), and needs only one tuned weight. | +0.015 to +0.032 nDCG | https://arxiv.org/html/2210.11934
- [high] Dense can lose badly to BM25 on exact-term sets: HotpotQA BM25 0.682 against dense MiniLM 0.520, FEVER 0.689 against 0.558. Fusion recovered it (convex 0.699, 0.744). On FiQA the dense model won (0.467 vs 0.315). So neither alone is safe. | 0.682 vs 0.520 | https://arxiv.org/html/2210.11934
- [medium] BM25 with plain word splitting beat dense E5-large by about 10 points of exact match for contexts over 2,000 tokens in repo code tasks; BPE tokens gave no gain and 9x slower build. | 0.55 vs 0.39 at 4K | https://arxiv.org/html/2602.11671v1
- [medium] Adding BM25 to embeddings cut top-20 retrieval failures from 5.7% to 2.9% (vendor blog, codebases among data). A reranker on top gave 1.9%. | 5.7% to 2.9% to 1.9% | https://www.anthropic.com/news/contextual-retrieval
- [medium] SPLADE-v3 is worse than BM25 on 3 of 44 query sets and has no tested record on identifiers; its gain is semantic, not exact-name. | 41 of 44 better, 3 worse | https://arxiv.org/html/2403.06789v1

Notes: Not found: any benchmark of hybrid search on technical product documentation with exact setting names; any measured gain from BM25F field weights (only tutorials and a 2016 paper that doubts title boosting); any peer-reviewed test of camelCase/snake_case splitting for BM25 (only open-source tool docs; the 2026 paper used word splitting with no camel splitting); any test of SPLADE or BGE-M3 sparse on identifiers. WebFetch could not read the PDF tables of BEIR and EntityQuestions, so I give no BEIR per-dataset BM25 numbers from those; the BEIR abstract says only that BM25 is a robust baseline. The BEIR-style numbers I use come from the fusion paper (small MiniLM dense model, so dense may be stronger with mpnet). No source shows if fusion reduces or increases distractor passages. Same-word distractors will hit BM25 too, so the reranker and the page-level cut matter. Also not covered by me: BM25 over code with neighbour lines in place of the LLM grep (likely useful for exact names in the story, not measured). Other agents may cover whole pages and reranking. All gains here come from other data and models; the name-count test on the 15 stories is the real check."

## Topic models: Stronger local embedding models and rerankers for the search step

**Best idea:** Swap the MiniLM cross-encoder for Qwen3-Reranker (0.6B first, 4B if memory allows), give it 40 to 50 candidates from a BM25 plus Qwen3-Embedding fusion, and cut by reranker score and token budget instead of the 0.4 cosine score. Before building, measure recall at 30 candidates with the answer keys: a reranker only helps if the needed page is already in the candidate list.

### Qwen3-Reranker (0.6B or 4B) in place of MiniLM [strong candidate]

- What: A reranker built on a small Qwen3 LLM. It reads the query and one passage together and gives a yes/no relevance score. You can add a short instruction, for example 'find the passage that names the setting'. It reads up to 32K tokens, so whole pages fit.
- Change here: Replace ms-marco-MiniLM-L-6-v2. Rerank 30 to 50 candidates (whole pages or sections) with an instruction written for security setting questions. Cut by reranker score and a token budget, not by the 0.4 cosine score.
- Small corpus: Yes. A reranker looks at each candidate pair, so corpus size does not matter. It only reorders the 30 to 50 candidates it gets. | Exact names: Partly. A cross-encoder sees the exact tokens of the query and the page, so it can match a name. The 0.6B model is a general LLM, so names are only likely, not shown, to be handled well. No source found for an identifier test.
- One Mac: 0.6B is about 1.2 GB in fp16; 4B about 8 GB in fp16 (my estimate from parameter count), less in Q4 GGUF. Run with sentence-transformers CrossEncoder on CPU or MPS, or with llama-server --reranking --pooling rank (GGUF builds exist; some old conversions give wrong scores). Ollama has no rerank endpoint (no source found). A 27B LLM at 16K context uses most of the memory, so run reranking before generation or use the 0.6B model.
- Build: 3 to 5 | Run cost: No extra LLM calls. 40 candidates x about 1,500 tokens is a few seconds with 0.6B on Apple GPU (estimate, not measured).
- Risks: Gain is capped by the 30 candidates: if the needed page is not in them, a better reranker cannot find it. Long pages cost time. GGUF conversion errors can give flat scores. A stronger reranker can rank a distractor page higher if the instruction is vague.
- Test with no LLM: For each of the 15 stories, rank candidates with the old and new reranker. Count the answer-key names found in the top passages within 3,000 and 6,000 tokens, and the share of tokens from pages the key does not name. Also report recall at 30 (ceiling) to see if reranking is the limit.
- Why: Largest published reranker gain on English retrieval and code at 0.6B size, long input, runs locally. Gain on this corpus is likely, not shown. Check recall at 30 first.
  - Evidence (2025): Qwen3-Reranker-0.6B beats BGE-reranker-v2-m3 on English retrieval and on code retrieval; 4B is higher again | MTEB-R 65.80 (0.6B), 69.76 (4B) vs 57.03 (BGE-v2-m3); MTEB-Code 73.42 and 81.20 vs 41.38 | Authors' runs, rerank top-100 from Qwen3-Embedding-0.6B, nDCG@10. The old ms-marco-MiniLM is not in this table. | Qwen3-Reranker-0.6B model card (Hugging Face) | https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
  - Evidence (2025): Instructions add a small gain; 32K context; works with sentence-transformers CrossEncoder, transformers and vLLM | +1% to +5% with instruction (authors' statement) | Model card text, no own test | Qwen3-Reranker-0.6B model card (Hugging Face) | https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
  - Evidence (2021): The present reranker is an old MS MARCO model | NDCG@10 74.30 on TREC DL19, MRR@10 39.01 on MS MARCO dev, 1800 docs/s on a V100 | In-domain web search data, from its own card. No BEIR or code number on the card. | cross-encoder/ms-marco-MiniLM-L-6-v2 model card | https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2

### Qwen3-Embedding-0.6B (or 4B) in place of all-mpnet-base-v2 [candidate]

- What: A 2025 embedding model built from a Qwen3 LLM. It reads up to 32K tokens, takes a task instruction on the query, and can be run by Ollama. It makes one vector per text, so it finds topics well but exact names less well.
- Change here: Re-embed the docs with Qwen3-Embedding-0.6B. Whole small pages or longer sections can be one chunk, so the 384-piece cut-off goes away. Add an instruction to the query. Take 50 candidates for the reranker.
- Small corpus: Yes. Re-embedding 1 MB of text takes minutes. | Exact names: Weak to medium. Dense vectors blur rare names. No source found for an identifier test of this model.
- One Mac: 0.6B: 639 MB in Ollama, or sentence-transformers on MPS. 4B: 2.5 GB in Ollama. Shares memory with the 27B generator, so unload it first or use the 0.6B model. No source found for an mpnet number on the same table, so the size of the jump over mpnet is unmeasured.
- Build: 2 to 4 | Run cost: One embedding call per story, under a second. One-time re-index.
- Risks: Better embeddings alone may keep the same wrong pages, because the query is the problem (keyword list, no story text). Longer chunks can mix several topics and bring distractors. Do not keep the 0.4 cosine threshold: other models have other score ranges.
- Test with no LLM: Same name-recall and wasted-token script. Test mpnet vs Qwen3-0.6B vs Qwen3-4B at fixed chunking, then with whole pages. Report recall at 30.
- Why: Clear benchmark gain over 2021 models and removes the 384 limit. Reranker is likely the larger gain. Do this together with the reranker and the story-text query.
  - Evidence (2025): On English retrieval, the 0.6B model is far above older 7B and 1.5B embedders; 4B and 8B are higher | MTEB English v2 retrieval: 61.83 (0.6B), 68.46 (4B), 69.44 (8B) vs 53.47 (multilingual-e5-large-instruct), 58.09 (gte-Qwen2-7B) | MTEB English v2, nDCG@10 retrieval tasks, authors' table. all-mpnet-base-v2 is not in the table. | Qwen3 Embedding: Advancing Text Embedding and Reranking Through Foundation Models | https://arxiv.org/html/2506.05176v3
  - Evidence (2025): Size, context and local use | 0.6b = 639 MB, 32K context; 4b = 2.5 GB, 40K context; ollama pull qwen3-embedding | Ollama library page | qwen3-embedding (Ollama library) | https://ollama.com/library/qwen3-embedding
  - Evidence (2021): The old model reads little text and was trained on short pairs | Truncates after 384 word pieces; trained with sequence length 128; about 0.1B parameters | Model card | sentence-transformers/all-mpnet-base-v2 model card | https://huggingface.co/sentence-transformers/all-mpnet-base-v2

### BGE-M3 (dense + sparse + multi-vector in one model) [candidate]

- What: One 0.6B model that gives three scores for each text: one dense vector, word weights like BM25 (sparse), and one vector per token (ColBERT style). It reads 8,192 tokens. You can add the three scores.
- Change here: Index docs once with BGE-M3. At query time, mix dense and sparse scores (the card example uses weights 0.4 dense, 0.2 sparse, 0.4 multi-vector). This gives a word-match signal without a separate BM25 index. Keep a real BM25 as well for comparison.
- Small corpus: Yes. | Exact names: Medium to good through the sparse part, which scores exact tokens. Not shown for identifiers such as dotted setting names. Tokenisation of names like 'spi-truststore-file' into word pieces may weaken the match.
- One Mac: 0.6B, about 2.3 GB in fp32 (card says safetensors F32), fp16 option. FlagEmbedding or sentence-transformers (dense only). Sparse and multi-vector need FlagEmbedding or a custom code. Not in Ollama (no source found for sparse output).
- Build: 5 to 8 | Run cost: One encode call per story, under a second.
- Risks: A plain BM25 over whole pages (already measured at 94 to 99 of 100 names) may match or beat the BGE-M3 sparse part, so the gain over BM25 can be zero. Extra code for sparse storage outside ChromaDB.
- Test with no LLM: Compare four systems on name recall at 3,000 and 6,000 tokens: dense only, BM25 only, BGE-M3 dense+sparse, BM25+dense by rank fusion. Keep the simpler one if the gap is under 2 names of 100.
- Why: Real evidence that the sparse part helps on long text. Plain BM25 gives the same signal more cheaply, so use it as the bar to beat.
  - Evidence (2024): On long documents, the sparse mode beats the dense mode, and the mix beats both | MLDR nDCG@10: dense 52.5, sparse 62.2, multi-vector 57.6, dense+sparse 64.8, all 65.0 | MLDR test set, long documents up to 8,192 tokens, average over languages | M3-Embedding paper (BGE M3) | https://arxiv.org/html/2402.03216
  - Evidence (2024): On short passages the gain from sparse is small | MIRACL nDCG@10: dense 69.2, sparse 53.9, dense+sparse 70.4, all 71.5 | MIRACL dev set, average over languages | M3-Embedding paper (BGE M3) | https://arxiv.org/html/2402.03216

### Long-context rerankers of 2025: jina-reranker-v3 and mxbai-rerank-v2 [candidate]

- What: Rerankers that read many long documents at once (jina v3: up to 64 documents in a 131K window, 0.6B) or one long document each (mxbai v2: 8K tokens, Apache 2.0). They can compare pages with each other and handle whole pages.
- Change here: Alternative to Qwen3-Reranker. Feed 20 to 40 whole pages in one call (jina) or one page per call (mxbai). Pick the top pages until the token budget is full.
- Small corpus: Yes. | Exact names: Not shown. No source found for an identifier test.
- One Mac: jina v3: 0.6B; transformers with trust_remote_code, GGUF and MLX builds linked on the card, no setup steps given. mxbai v2: Apache 2.0, base is a Qwen2.5 size (about 0.5B, my estimate). License of jina v3 is CC BY-NC 4.0: fine for a thesis, but check with the supervisor.
- Build: 4 to 6 | Run cost: No extra LLM calls; one forward pass over many pages, a few seconds.
- Risks: Vendor numbers, no independent test. Non-commercial licence for jina. The listwise form with 40 whole pages is long input on CPU or MPS and may be slow. Numbers for Qwen3-Reranker differ between vendors (65.80 on MTEB-R in Qwen table vs 56.28 on BEIR in jina table): different data, so compare only within one table.
- Test with no LLM: Run Qwen3-Reranker-0.6B, jina v3 and mxbai v2 on the same 40 candidates of each of the 15 stories. Compare name recall in the top 6,000 tokens and wasted-token share. Pick one; do not stack them.
- Why: Strong vendor numbers and long input, but vendor-made and mostly not tested on code or exact names. Use as a second option in the reranker test, not as the plan.
  - Evidence (2025): jina-reranker-v3 beats BGE-v2-m3 and Qwen3-Reranker on English BEIR and on code search | BEIR nDCG@10 61.94 vs 56.51 (BGE-v2-m3) vs 56.28 (Qwen3-Reranker-0.6B); CoIR 70.64 vs 36.28 vs 65.18 | Authors' table, nDCG@10, 0.6B size | jina-reranker-v3 model card (Hugging Face) | https://huggingface.co/jinaai/jina-reranker-v3
  - Evidence (2025): mxbai-rerank-large-v2 is higher than BGE and Cohere on BEIR and faster than a Gemma reranker | BEIR 57.49 (large-v2), 55.57 (base-v2), 55.39 (Cohere rerank-3.5), 53.94 (BGE-v2-m3); latency 0.89 s vs 7.20 s per query for bge-reranker-v2-gemma | Vendor blog, BEIR English nDCG@10; latency on NFCorpus, A100 80GB | mxbai-rerank-v2 blog post (Mixedbread) | https://www.mixedbread.com/blog/mxbai-rerank-v2

### Late-interaction model (answerai-colbert-small-v1, ColBERT style) [weak]

- What: Keeps one small vector for each token and scores a page by matching each query token to its best page token (MaxSim). This lets exact words and names count more than in one-vector search. The 33M model is small.
- Change here: Use as first-stage search or as a cheap reranker over the 30 to 50 candidates, in place of mpnet. Needs a library (RAGatouille, rerankers, or sentence-transformers 6) and a token-vector index outside ChromaDB.
- Small corpus: Yes. A 1 MB corpus gives a small index. | Exact names: Better than dense in theory, because tokens are matched one by one. Not shown for identifiers.
- One Mac: 33M parameters, runs on CPU. Card gives no speed figure. Needs 512-token pieces (doc_maxlen 512 in the card example), so whole pages must be cut.
- Build: 6 to 8 | Run cost: Under 1 s per story (estimate).
- Risks: Extra index and library. 512-token limit brings back chunking. No gain shown over BM25 plus a cross-encoder reranker, which the tool will already have.
- Test with no LLM: Add it as one more first-stage candidate list in the name-recall script; check if it finds needed pages that BM25 and the dense model both miss.
- Why: Small and clever, but needs new index code and a 512-token limit. BM25 plus a cross-encoder gives the same exact-name help with less work.
  - Evidence (2024): A 33M ColBERT model matches or beats a 109M dense model on BEIR | BEIR average nDCG@10: 53.79 (answerai-colbert-small-v1, 33M) vs 53.25 (bge-base-en, 109M) vs 50.02 (ColBERTv2.0) | Authors' table from the model card, BEIR average | answerai-colbert-small-v1 model card (Hugging Face) | https://huggingface.co/answerdotai/answerai-colbert-small-v1
  - Evidence (2021): Re-ranking and late-interaction models gave the best zero-shot average on BEIR; BM25 stayed a strong baseline | No single number in the abstract | BEIR, 18 datasets, 10 methods | BEIR: A Heterogeneous Benchmark for Zero-shot Evaluation of Information Retrieval Models | https://arxiv.org/abs/2104.08663

### Small LLM as listwise reranker (RankZephyr 7B style) or the main 27B LLM as reranker [weak]

- What: An LLM reads 20 passages in one prompt and writes them in order of fit. It can follow a long instruction, but it is slow and can drop or repeat ids.
- Change here: After the cross-encoder, give 20 passages in a window to a 7B LLM (or the 27B) and keep the top ones. Adds a full LLM call before generation.
- Small corpus: Yes, but not needed at this size. | Exact names: Not shown. No source found.
- One Mac: A 7B model needs about 5 GB in Q4 (estimate) and is slow; it would compete with the 27B generator for memory. No source found for local speed.
- Build: 6 to 10 | Run cost: One extra LLM call per story, tens of seconds on Mac, with 20 passages in the window.
- Risks: Slow, output format errors, long passages fill the 16K window. No source found that shows it beats Qwen3-Reranker-4B on code or documentation. Adds LLM noise to a test that needs to be repeatable.
- Test with no LLM: Cannot test without an LLM; it needs one call per story. Test only after the cross-encoder swap, on the 15 stories.
- Why: Costs an extra LLM call and memory, with no evidence of beating a 0.6B to 4B cross-encoder here. The 0.6B listwise jina model covers the same idea.
  - Evidence (2023): A 7B open listwise reranker equals GPT-4 as reranker on BEIR (8 datasets) | BEIR avg nDCG@10: RankZephyr 0.6781, RankGPT-4 0.6770, BM25 first stage 0.4950 | BM25 top-100, window 20; subset of BEIR datasets; no cross-encoder baseline in this table | RankZephyr: Effective and Robust Zero-Shot Listwise Reranking is a Breeze! | https://arxiv.org/html/2312.02724v1

Key claims:
- [high] Qwen3-Reranker-0.6B scores 65.80 on MTEB-R and 73.42 on MTEB-Code (4B: 69.76 and 81.20). BGE-reranker-v2-m3 scores 57.03 and 41.38. Same candidates (top-100 from Qwen3-Embedding-0.6B), authors' runs. This is the clearest published gain from a reranker swap, especially for code. | 65.80 vs 57.03 (MTEB-R); 73.42 vs 41.38 (MTEB-Code) | https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- [high] Qwen3-Embedding-0.6B reaches 61.83 on MTEB English v2 retrieval, above gte-Qwen2-7B-instruct (58.09) and multilingual-e5-large-instruct (53.47). It reads 32K tokens; all-mpnet-base-v2 reads 384. No mpnet number is in the same table. | 61.83 vs 58.09 and 53.47 | https://arxiv.org/html/2506.05176v3
- [high] BGE-M3 on long documents (MLDR): sparse mode 62.2 beats dense mode 52.5; dense+sparse reaches 64.8. Word-level matching matters on long text. On short passages (MIRACL) the gain is 69.2 to 70.4. | MLDR 52.5 (dense) vs 62.2 (sparse) vs 64.8 (dense+sparse) | https://arxiv.org/html/2402.03216
- [medium] jina-reranker-v3 (0.6B, up to 64 docs in 131K window) scores BEIR 61.94 vs 56.51 for BGE-v2-m3 and 56.28 for Qwen3-Reranker-0.6B; CoIR 70.64 vs 65.18 for Qwen3-0.6B. Vendor numbers; CC BY-NC 4.0. | BEIR 61.94; CoIR 70.64 | https://huggingface.co/jinaai/jina-reranker-v3
- [medium] The BEIR paper finds that re-ranking and late-interaction models have the best zero-shot average, and that BM25 is a robust baseline. This supports a reranker over a new embedder, and BM25 beside dense search. | no single number in the abstract | https://arxiv.org/abs/2104.08663
- [medium] The present embedder cuts input after 384 word pieces and was trained with length 128. The present reranker was benchmarked on MS MARCO web data only (TREC DL19 NDCG@10 74.30). | 384 pieces; 74.30 | https://huggingface.co/sentence-transformers/all-mpnet-base-v2

Notes: Answer to the main questions. Stronger reranker or embedder? Published evidence says the reranker gain is larger for the cost, and BEIR says reranking beats single-vector search. But for this tool the first fault is wrong candidates and a keyword-list query, so check recall at 30 first; if it is low, fix the query and add BM25 before anything else. Small LLM as listwise reranker: weak here (extra LLM call, memory, no evidence over a 0.6B to 4B cross-encoder). Not found or not verified. (1) A number for all-mpnet-base-v2 or ms-marco-MiniLM on the same table as the new models: no source found. I did not use the 43.81 MTEB figure from memory. The only same-table figures I read are bge-base-en-v1.5 53.25 and gte-modernbert-base 55.33 on MTEB retrieval (gte-modernbert card), so a gain over mpnet is likely, not shown. (2) Any test of these models on exact identifiers such as setting names or on documentation with macros: no source found. Hybrid claims from blogs were unsourced and I did not use their numbers. (3) Ollama serving a reranker: no source found; Ollama serves embeddings only, rerankers need llama.cpp (GGUF, --reranking) or sentence-transformers. (4) Speed on Apple GPU: no measured source; times above are estimates. (5) Not read in full: Snowflake arctic-embed 2.0 numbers (card and abstract gave none), EmbeddingGemma 300M (MTEB English v2 69.67, MTEB Code 68.76, 2,048 tokens, Sentence Transformers; no retrieval subscore and no Ollama source; a possible cheap option), gte-modernbert-base (149M, 8,192 tokens, MTEB retrieval 55.33, CoIR 79.31; a good small embedder option), CodeRankEmbed (137M, 8,192 tokens, MIT, CoIR 60.1; for code chunks, but grep on exact names plus neighbour lines is probably better and cheaper than embedding 100,000 files). Rank1 and other reasoning rerankers: no source found. All benchmark rows are authors' own or vendor runs on other data; the 15 labelled stories are already used for tuning, so decide models by a fixed script and a fixed choice rule, not by many tries. Model-card BEIR numbers for the same model differ between vendors (Qwen3-Reranker-0.6B: 65.80 on MTEB-R in the Qwen table, 56.28 on BEIR in the jina table), so compare only inside one table.

## Topic query: Better queries and multi-step search (rewriting, multi-query fusion, decomposition, HyDE, iterative loops, LLM relevance grading) for a small-corpus doc and code search that feeds a 27B local LLM

**Best idea:** Build the query from the story with a script (exact identifiers go to a word search and grep with neighbour lines, text goes to dense search), then widen the candidate set a little and let one listwise LLM call keep only passages that fit the story, always keeping the top few by rank. Do not use LLM query rewriting or HyDE, because the LLM does not know the product's names and tends to invent them.

### Listwise LLM relevance grading with keep-top-k (distractor filter) [strong candidate]

- What: After search, one LLM call reads the story and ALL candidate passages together. It grades each passage on a scale (essential to unrelated). The tool drops low grades but always keeps the top few by rank. Listwise grading sees passages that only help together.
- Change here: Retrieve a wider set (for example 15 to 20 passages from doc plus code). Make one grading call with the story and numbered passages. Keep grades at or above a cut, plus the top 3 by cross-encoder rank. Send the kept passages to the fixed generation prompt.
- Small corpus: Yes. It works on whatever candidates come back. It cannot add a name that search missed, so it only fixes the 'wrong sections' fault if recall of the wider set is high. | Exact names: Neutral. The grader can see exact names in the text and the story, so it can keep a passage that holds a story name. It does not find names.
- One Mac: Uses the same 27B model through Ollama. Prompt about 20 passages, so use 200-token previews or the first lines to stay inside 16,384 tokens. A separate smaller model (7B to 14B) is also possible. About 10 to 40 s on a Mac.
- Build: 4 to 6 | Run cost: 1 extra LLM call per story (long prompt, short output). Plus 0 for the rest.
- Risks: The grader can drop the one passage that holds a needed name (kapa lost about 4 percent). A 27B model can favour passages that share words with the story, which keeps distractors with the same words (the truststore case). Keep-top-k guards against total loss. Output must be parsed with care.
- Test with no LLM: Not fully testable with no LLM. Use a recorded grader output: for each of the 15 stories, measure needed names kept versus passages kept, and distractor count (pages not in the answer key). A cheap proxy is a cross-encoder cut on the same candidate set.
- Why: It targets the measured distractor fault directly, costs one call, and the evidence (noise harms accuracy, listwise grading prunes safely) is close to this setting. It does not fix low recall.
  - Evidence (2026): A small LLM listwise grader dropped about 68 percent of retrieved chunks and kept about 96 percent of recall (about 1 in 25 questions lost a needed chunk). Simple top-N cut gave only 7 percent compression at 98 percent recall. Pointwise reranker scores with a fixed cutoff failed. | 68 percent dropped, 96 percent recall kept, +0.7 s per query | Vendor production RAG for technical docs Q and A, small cheap hosted model, own query set; not peer reviewed | How we taught a small LLM to throw away 68% of our RAG context | https://kapa.ai/blog/how-we-prune-rag-context
  - Evidence (2024): Distracting passages (same topic, no answer) hurt LLM accuracy a lot. One distractor cut accuracy by 19 to 24 percent for Llama2; 18 distractors cut it by up to 67 percent. | 0.5642 to 0.4283 (1 near distractor); to 0.1795 (18 distractors, mid position) | Natural Questions, gold passage plus distractors, Llama2, Falcon, Phi-2, MPT; oracle setup | The Power of Noise: Redefining Retrieval for RAG Systems | https://arxiv.org/html/2401.14887v4
  - Evidence (2025): A chunk filter on top of one-shot retrieval raised answer score from 87.5 to 91.0 on average, and from 83.5 to 89.0 on the hardest level. | 87.5 to 91.0 (avg), 83.5 to 89.0 (L4) | 1,000 questions on 40,000+ government documents, Qwen3-32B, LLM judge score 0 to 100 | Fishing for Answers: One-shot vs. Iterative Retrieval Strategies for RAG | https://arxiv.org/html/2509.04820v1

### Deterministic identifier extraction and routing (no LLM query expansion) [strong candidate]

- What: A script pulls exact tokens from the story (quoted names, CamelCase, snake_case, kebab-case, dotted keys, ALL_CAPS options, paths) and sends them to a word search or grep. Other text goes to the normal dense search. No LLM writes the query.
- Change here: Replace the LLM-written grep patterns with patterns from story tokens, plus a word search over docs for the same tokens. Show neighbour lines for each hit and skip test files. Keep the dense query for the free text.
- Small corpus: Yes. Needs no training and no index growth. | Exact names: Yes. This is its purpose. It only helps if the story already contains the names; names that only appear in the docs need another path.
- One Mac: Pure Python and grep or rank_bm25. No GPU, under 1 s.
- Build: 3 to 5 | Run cost: 0 LLM calls (removes the code-agent call). Under 1 s.
- Risks: Common words in snake_case (like 'user_id') match many files and add noise. Needs a stop list and a cap per pattern. Hits in test files stay noise unless filtered. Evidence is from a vendor blog on code search, not the same task.
- Test with no LLM: Yes. For each story, extract tokens, run grep or BM25, and count how many answer-key names appear in the hits and how many hits are in test files. Compare with the stored LLM-grep hits.
- Why: Cheap, no LLM, and it matches the measured finding that exact-name hits with neighbour lines help. LLM expansion is shown to hurt on identifier queries. Evidence is indirect, so the no-LLM test must confirm.
  - Evidence (2026): A regex router that sends symbol-name queries to BM25 only raised MRR@10 from 0.430 to 0.524. All LLM query expanders and LLM rerankers made it worse (0.29 to 0.32). | +21.8 percent MRR@10 (router); minus 26 to minus 32 percent (LLM expanders) | 860 queries over 12 open-source repos, hybrid vector plus BM25 baseline; LLM tests on 2 repos only; vendor write-up, not peer reviewed | LLM Query Expansion Made Our Code Search Worse. Here's What Didn't | https://madappgang.com/blog/llm-query-expansion-made-our-code-search-worse.-he/
  - Evidence (2025): LLM query expansion for BM25 gave only small gains on NQ and TriviaQA, and hurt Contriever on MS MARCO and BioASQ (down 7 to 14 nDCG points) with Llama3-8B. | Contriever MS MARCO: -8.63 (keywords), -14.10 (pseudo-answer) | NQ, TriviaQA, MS MARCO, BioASQ; Llama-3-8B and GPT-3.5 expanders | LLM-based Query Expansion Fails for Unfamiliar and Ambiguous Queries | https://arxiv.org/html/2505.12694v1

### Per-criterion queries with rank fusion (kept short, plus the full story query) [candidate]

- What: Run one search for the whole story and one for each acceptance criterion. Merge the ranked lists with Reciprocal Rank Fusion (score 1/(rank+k)). Pages that match several criteria rise.
- Change here: Build 1 + 4 to 6 queries from the story text (title, sentence, each criterion), no keyword block. Run dense and word search for each. Fuse with RRF, then rerank the union with the cross-encoder against the full story. Take top pages.
- Small corpus: Partly. Small corpus means the first query already finds most pages, so the gain is small. Criteria are separate facets here, which fits better than the paper settings. | Exact names: Only if one leg is a word search. Fusion itself adds no name matching.
- One Mac: Yes. Cross-encoder MiniLM on CPU. Without an LLM rewrite there is no extra model.
- Build: 3 to 4 | Run cost: 0 LLM calls if criteria are used as they are. About 6 extra embeddings and rerank pairs per story (seconds).
- Risks: More candidates can mean more distractors (shown in the enterprise study). Criteria hold generic security words, which pull generic pages. A single 'top 5' cut after fusion may still pick the wrong pages. Gains were not significant in the one study that used a reranker.
- Test with no LLM: Yes. For 15 stories compute needed names in the top 6,000 tokens for: full query only, criteria only, RRF fusion. Also count tokens from pages not in the key.
- Why: Free and easy, and criteria are real facets. But the best evidence says fusion gains vanish after reranking, and decomposition can lower first-stage recall. Test it before keeping it.
  - Evidence (2026): Two-query RAG-Fusion raised raw recall but not final results: Hit@10 fell from 51.3 to 47.8 percent and no Top-3 gain was significant after correction. Fusion also added near-duplicate and conflicting candidates. | Hit@10 51.30 to 47.83; Top-3 gains +0.87 to +4.35 points, p_adj 0.125 to 1.0 | 115 synthetic support queries, enterprise KB, hybrid BM25 plus dense, 512-token chunks, cross-encoder rerank, K=10 | Scaling RAG with RAG Fusion: Lessons from an Industry Deployment | https://arxiv.org/html/2603.02153v1
  - Evidence (2026): Decomposing a multi-condition query at first-stage retrieval lowered NDCG@10 (68.2 to 63.9 for BGE) and Recall@50 (99.5 to 96.5). Using sub-queries only at reranking raised NDCG@10 by 5.9 to 7.6 points over plain reranking. | NDCG@10 -4.3 (retrieval); +5.9 to +7.6 (rerank stage) | MultiConIR (books, movies, people, medical, legal), BGE and Qwen3 embedders, Qwen3 rerankers; different task: all conditions must hold in one document | When Should Queries Be Decomposed? A Stage-Aware Study of Query Decomposition for Multi-Condition Retrieval | https://arxiv.org/html/2606.08577v1

### Sentence-level context pruning of retrieved pages (Provence) [candidate]

- What: A small DeBERTa model reads the story and one passage and marks which sentences to keep. Low-value sentences are cut. It runs in the same pass as reranking.
- Change here: After retrieval of whole pages, run the pruner on each page for the story. Keep the marked sentences plus headings, so each name stays with its describing sentence. This helps fit more pages into 3,000 to 6,000 tokens.
- Small corpus: Yes (it works per passage). No evidence on technical docs or Markdown with config tables. | Exact names: No. It may drop a sentence with a rare option name if the story does not look like it. Names are not its signal.
- One Mac: Yes. Model naver/provence-reranker-debertav3-v1 on Hugging Face, DeBERTa-large size, runs on CPU or Apple GPU. Needs a licence check (the model card, not read here).
- Build: 5 to 8 | Run cost: 0 LLM calls. A few seconds on CPU per story.
- Risks: Training data is Wikipedia QA, so config tables and code blocks may be cut badly. It can remove the sentence that carries the default value. It frees tokens but adds no new facts.
- Test with no LLM: Yes. Run it on the top pages for 15 stories. Count needed names still present after pruning and tokens saved. Reject if names kept fall.
- Why: No LLM cost and it matches 'name with its sentence in a small budget'. Evidence is from Wikipedia QA only. Try it after recall is fixed, not before.
  - Evidence (2025): Pruned 62 to 82 percent of the context with small QA change: NQ 71.8 full to 72.6 at 76 percent pruned; HotpotQA 57.0 to 56.0 at 82 percent; TyDi 73.9 to 70.5 at 63 percent. | NQ +0.8, HotpotQA -1.0, TyDi -3.4 to -0.3 | LLaMA-2-7B-chat generator, Wikipedia QA sets, SPLADE-v3 retriever with DeBERTa reranker; English only; trained on MS MARCO and NQ | Provence: efficient and robust context pruning for retrieval-augmented generation | https://arxiv.org/html/2501.16214v1

### HyDE, query2doc and LLM query expansion [weak]

- What: An LLM writes a made-up answer or extra keywords for the story. The tool searches with that text, so the query looks more like a document.
- Change here: A 27B call per story writes a hypothetical requirement text. Its text is added to the query for dense or word search.
- Small corpus: Weak. Made for zero-shot search over big, mixed corpora where the query and document styles differ. | Exact names: No. The LLM does not know product-specific names, so it invents plausible names. These match distractors.
- One Mac: Yes, one more 27B call (10 to 30 s).
- Build: 2 to 3 | Run cost: 1 LLM call per story, more if several samples are averaged.
- Risks: Invented names and generic security text raise generic and distractor pages. The code-search blog saw expansion lower MRR by 26 to 32 percent. Not shown to help on a product the model has not seen.
- Test with no LLM: Needs a recorded LLM output, but one run per story is enough: compare needed names in top 6,000 tokens with and without the made-up text.
- Why: Made for big corpora and unseen styles. Here the problem is product names the LLM cannot know. Evidence shows harm on unfamiliar topics. Test only after cheaper steps.
  - Evidence (2022): HyDE beat the Contriever baseline on all listed sets, for example ArguAna 37.9 to 46.6 and DBPedia 29.2 to 36.8 nDCG@10. A fine-tuned retriever still won on FiQA (32.9 vs 27.3). The authors state that the made-up text can contain false details and that small LLMs give smaller gains. | ArguAna 37.9 to 46.6; SciFact 64.9 to 69.1; FiQA 24.5 to 27.3 | BEIR sets, unsupervised Contriever, InstructGPT as writer | Precise Zero-Shot Dense Retrieval without Relevance Labels (HyDE) | https://arxiv.org/html/2212.10496v1
  - Evidence (2025): Expansion with an 8B LLM can hurt: it lowered Contriever nDCG@10 by 8.6 to 14.1 on MS MARCO and 5.7 to 10.0 on BioASQ, and gains shrink when the LLM lacks knowledge of the topic. | -14.10 (Q2D, Contriever, MS MARCO) | Llama-3-8B and GPT-3.5 expanders; BM25, Contriever, E5; NQ, TriviaQA, MS MARCO, BioASQ | LLM-based Query Expansion Fails for Unfamiliar and Ambiguous Queries | https://arxiv.org/html/2505.12694v1

### Iterative or agentic retrieval (IRCoT, IterKey, CRAG, tool loops) [weak]

- What: The LLM searches, reads, then writes a new query or asks for more, for a few rounds. CRAG adds a grader that decides to keep, drop or search again.
- Change here: Allow at most one extra round: after the first generation notes or the grader, the LLM names missing topics or names and the tool runs one more word search or grep with neighbour lines. Merge and cap the budget.
- Small corpus: Weak to partial. The multi-hop need is small here: stories are one topic. Big budget (16k) is limited. | Exact names: Only if the loop ends in word search or grep with the names it found in round 1 (names learned from page text, then searched in code).
- One Mac: Yes but slow: each round is a 27B call; 16k context limits how much one round can read.
- Build: 10 to 16 | Run cost: 2 to 5 extra LLM calls per story (about 1 to 3 minutes).
- Risks: Model-dependent quality (Gemma-2 fell). The fixed generation prompt is a one-pass design, so the loop must live in the search step. Each round can add distractors. No test found for a local 27B model.
- Test with no LLM: Partly. Simulate the second round with names taken from the first-round pages (script, no LLM): do needed names in code rise? Real gain needs LLM runs.
- Why: Build cost is high and evidence is from multi-hop QA or other models. A one-shot wide search with a filter did as well. Keep only the cheap name-chasing second round, if tests show a gain.
  - Evidence (2023): IRCoT raised retrieval recall by 11 to 21 points over one-step search on multi-hop questions. Gains need strong models; a 3B model with IRCoT beat a 58x larger model with one-step search. | +11 to +21 recall points | HotpotQA, 2WikiMultihopQA, MuSiQue, IIRC; Flan-T5 and GPT3; multi-hop questions (not this task) | Interleaving Retrieval with Chain-of-Thought Reasoning for Knowledge-Intensive Multi-Step Questions (IRCoT) | https://arxiv.org/pdf/2212.10509.pdf
  - Evidence (2025): With one big token budget, one-shot retrieval plus a chunk filter (91.0) matched a full iterative loop (90.0) and used fewer rounds (1 vs 1.59 retrievals). Combining both did worse than iterative alone. | 91.0 one-shot+filter vs 90.0 iterative; 1.00 vs 1.59 retrievals | 1,000 questions, 40,000+ gov documents, Qwen3-32B | Fishing for Answers: One-shot vs. Iterative Retrieval Strategies for RAG | https://arxiv.org/html/2509.04820v1
  - Evidence (2025): Iterative keyword search (IterKey) over BM25 helped Llama-3.1 but hurt Gemma-2 9B (down 5.5 to 13.5 points on three of four sets). Gains depend on the model. | Gemma-2 9B HotpotQA 39.6 to 26.1; Llama-3.1 70B NQ 43.4 to 53.8 | 500 questions per set, Wikipedia, BM25 base, Llama-3.1 8B/70B, Gemma-2 9B, Phi-3.5-mini | IterKey: Iterative Keyword Generation with LLMs for Enhanced Retrieval Augmented Generation | https://arxiv.org/html/2505.08450v2

Key claims:
- [high] A listwise LLM grader pruned about 68 percent of chunks while keeping about 96 percent of recall (pointwise scores with a fixed cutoff failed). | 68 percent pruned, 96 percent recall, +0.7 s | https://kapa.ai/blog/how-we-prune-rag-context
- [high] Distractor passages cut LLM accuracy by 19 to 24 percent with one distractor and up to 67 percent with 18. So fewer same-topic passages matters more than more passages. | 0.5642 to 0.4283 (one near distractor) | https://arxiv.org/html/2401.14887v4
- [high] Multi-query fusion with rerank gave no gain in Hit@10 (51.3 to 47.8 percent) and Top-3 gains were not significant. Extra candidates were near-duplicates or conflicting. | Hit@10 51.30 to 47.83; p_adj 0.125 to 1.0 | https://arxiv.org/html/2603.02153v1
- [high] On code search, a regex router to BM25 for name queries gave +21.8 percent MRR@10; every LLM query expander or reranker lowered it by 26 to 41 percent (vendor test, 860 queries, 12 repos). | MRR@10 0.430 to 0.524; expanders 0.29 to 0.32 | https://madappgang.com/blog/llm-query-expansion-made-our-code-search-worse.-he/
- [medium] LLM query expansion with an 8B model lowered Contriever nDCG@10 by up to 14.1 points on MS MARCO, and gains shrink when the LLM lacks knowledge of the topic. | -14.10 (Q2D, MS MARCO); -10.02 (BioASQ) | https://arxiv.org/html/2505.12694v1
- [medium] One-shot retrieval with a token budget and a chunk filter (91.0) matched iterative agentic retrieval (90.0) with fewer retrievals; nearly half of wrong answers came from missed gold chunks. | 91.0 vs 90.0; 1.00 vs 1.59 retrievals | https://arxiv.org/html/2509.04820v1

Notes: I did not find any measurement of a local 27B model on query rewriting, grading or loops for product docs plus code. Almost all numbers come from Wikipedia QA, enterprise support KBs, or hosted models, so they show direction only. Two of the sources (kapa.ai, madappgang) are vendor blog posts, not peer reviewed; I labelled them so. I did not fetch or find usable numbers for Self-RAG, FLARE, step-back prompting, RAG-Fusion's original paper (it has no recall metric, only manual answer ratings), or ChunkRAG (only a third-party summary; no number is used). I did not read the Provence licence. I did not find a paper that measures how many distractors each method adds, except indirect signs: the fusion study reports near-duplicate and conflicting candidates, and the noise study shows distractors hurt. The 2026 decomposition study is about multi-condition queries, not acceptance criteria, so it is only a warning. Everything about these methods raising recall of needed names on this tool is likely, not shown; the no-LLM tests in each method are the way to check. Method order reflects fit: first filter and name routing, then fusion, pruning, then the weak ones.

## Topic structure: Reasoning over document structure, listwise LLM reranking, long context and graph retrieval for a small technical corpus (45 to 70 files) under a 16,384 token window

**Best idea:** Get recall first with a word search (BM25) over whole small pages plus the dense search, then let one LLM call on a short list of 40 to 60 candidates (title, heading path, first sentence) choose or rank what goes into the 3,000 to 6,000 token budget. This uses the LLM only where it is strong (judge fit to the story, drop the same-word distractor) and not for finding names, which the no-LLM simulation shows BM25 already does.

### Two-step outline selection (candidates first, then LLM picks sections) [candidate]

- What: Step 1: the LLM reads a compact outline of the documentation (page title, heading path, first sentence of each section) and the story, then names the sections to open. Step 2: the tool inserts those sections, or the whole small pages, into the prompt. It is a small, local version of table-of-contents navigation, as in PageIndex.
- Change here: Build the outline once per product from the Markdown headings. Before the generation call, add one LLM call that sees the outline (about 5,000 to 8,000 tokens, or only 40 to 60 candidates from BM25 plus dense search) and returns 6 to 10 section ids. Replace the top-5 cosine cut with that choice.
- Small corpus: Yes. Navigation is made for small, well-structured sets. 45 to 70 files means roughly 500 to 900 sections, so an outline fits in a window. This is the setting where the method can work. Not shown on technical docs with product-specific names. | Exact names: Partly. The LLM can see a heading such as a setting name, but names that live only inside a section body are invisible in the outline. Pair it with BM25 so exact names enter the candidate list.
- One Mac: Yes. A 27B model through Ollama reads about 6,000 tokens of outline at roughly 10 to 30 s on Apple GPU. No extra model. Use candidates (40 to 60 entries, about 2,500 tokens) to stay safe inside 16,384 tokens with the story and room for the answer.
- Build: 6 to 10 | Run cost: 1 extra LLM call per story, about 3,000 to 7,000 input tokens, short output; 15 to 40 s locally.
- Risks: The ToC step is a known weak point (68% loss above). The LLM may pick by title only, so it can pick a distractor page with the same words (truststore of an adapter). It may over-select. Outline quality for macro-based templates is poor. Gain over BM25 alone is not shown.
- Test with no LLM: Hard to test with no LLM. Use a cheap proxy: score the outline selector with a hosted model on the 15 answer keys and count needed names inside the chosen sections within 3,000 to 6,000 tokens. Compare with BM25 over whole pages (94 to 99 of 100 upper limit) using the same token budget.
- Why: Plausible on a small, well-structured set. Direct tests on technical docs do not exist, and the closest test lost to hybrid vector search. Use it only after a lexical candidate step.
  - Evidence (2025): A tree/table-of-contents LLM navigator lost to a vector agentic system; the authors name the ToC selection step as the bottleneck and suggest embeddings to narrow candidates before LLM traversal | vector agentic system won 68% of pairwise LLM-judge comparisons (latency 5.2 s vs 5.98 s) | 1,200 SEC filings (about 73k tokens each), 75-question subset of 150 questions, hybrid vector search with ada-002 vs PageIndex-style tree traversal | Rethinking Retrieval: From Traditional RAG to Agentic and Non-Vector Reasoning Systems in the Financial Domain | https://arxiv.org/html/2511.18177v1
  - Evidence (2026): LLM navigation of a compiled hierarchy beat dense retrieval and an agentic BM25/dense/hybrid agent on support articles | Token F1 0.460 vs 0.363 (dense) vs 0.388 (agentic); context recall 0.652 vs 0.450 vs 0.481; cost 53,487 input tokens per query vs 656 for dense | WixQA, 6,221 articles, 200 questions, Claude Sonnet 4.6 as the agent, no vector index | Don't Retrieve, Navigate: Distilling Enterprise Knowledge into Navigable Agent Skills for QA and RAG (Corpus2Skill) | https://arxiv.org/html/2604.14572v1
  - Evidence (2025): PageIndex vendor reports 98.7% on FinanceBench; self-reported, grader and retrieval details not given, evaluation limited to mostly single-document questions | 98.7% (Mafin 2.5) vs 38.0% for Mafin 1 | FinanceBench public set, vendor repo, no independent check | Mafin2.5-FinanceBench (Vectify) | https://github.com/VectifyAI/Mafin2.5-FinanceBench

### Listwise LLM reranking of a long candidate list (RankGPT, RankZephyr, successors) [candidate]

- What: Give the LLM the story and 20 numbered passages (title plus first lines). It returns the passages in order of use. A sliding window moves over a longer list, so 50 to 100 candidates fit in several calls. It reads passages together, so it can drop a distractor about another component.
- Change here: Keep BM25 plus dense as the first stage, but take 50 to 60 candidates (sections or small pages). Replace or follow the MiniLM cross-encoder with a window rerank (20 per window, stride 10) by a local LLM. Keep the top 6 to 8 inside the token budget.
- Small corpus: Yes. It works on any candidate list, so size does not matter. It needs a good first stage, which BM25 plus dense gives. | Exact names: Not by itself. It can only rank what the first stage returns. Exact names come from the BM25 stage. The LLM can use a name in the story as a cue.
- One Mac: Yes. rank_llm (castorini) has RankZephyr 7B (about 8 to 15 GB at 4 bit). The 27B generator model can also rank by prompt. A 20-passage window of first 150 tokens each is about 3,500 tokens, so it fits 16,384. Speed: about 3 windows per story, 10 to 30 s each locally.
- Build: 6 to 10 (use rank_llm or a short own prompt) | Run cost: 3 to 5 extra LLM calls per story, about 3,500 tokens each; 1 to 3 minutes locally.
- Risks: Only web-search data shown, not technical docs with product names. A passage written from a similar component can still rank high. Truncated passages hide the one sentence that matters. Variable gain over a cross-encoder is not shown here. It does not add recall, so it cannot fix the 31 of 100 case if the section is not in the 50 candidates.
- Test with no LLM: Run it with a hosted model once to save rankings, then score offline: for each of the 15 stories compute the needed names found in the top-k tokens, and the share of tokens from pages the key does not name. Compare with the cross-encoder and BM25 on the same candidates.
- Why: Best-documented method of this topic and it fits the window. Gain is shown on web search only. Value here is removing distractors, not finding new names.
  - Evidence (2023): A 7B open listwise reranker greatly improves a BM25 list and beats RankVicuna and RankGPT-3.5 reranking | nDCG@10 DL19: BM25 0.5058, RankGPT-3.5 0.6855, RankVicuna 0.6682, RankZephyr 0.7420; DL20: 0.4796, 0.6202, 0.6549, 0.7086 | TREC Deep Learning 2019 and 2020 (web passages), BM25 top 100, window 20, stride 10 | RankZephyr: Effective and Robust Zero-Shot Listwise Reranking is a Breeze! | https://arxiv.org/html/2312.02724
  - Evidence (2023): The model stays robust to input order and candidate count, and beats GPT-4 on a set made after its training date; on weak first stages (BM25) it beats its GPT-4 teacher | no single number read; see abstract | TREC DL, BEIR NEWS and COVID, NovelEval | RankZephyr abstract | https://arxiv.org/abs/2312.02724
  - Evidence (2025): Reasoning-style open rerankers at 7B scale exist; ReasonRank listwise 7B is reported at 35.74 nDCG@10 on BRIGHT (secondary source, not checked in the paper) | 35.74 (7B), 38.03 (32B) | BRIGHT reasoning-intensive retrieval, top 100 from ReasonIR; numbers from a search summary | ReasonRank: Empowering Passage Ranking with Strong Reasoning Ability | https://arxiv.org/pdf/2508.07050

### Agentic lexical navigation over the docs (grep or BM25 tool with open-page action) [weak]

- What: The LLM gets tools: search the docs by words, list the headings of a page, open a section or page. It loops a few times, then passes the facts it opened. It is the same idea as the code agent, applied to the documentation, with exact-name search.
- Change here: Replace the fixed query with a small agent loop of 3 to 5 steps: BM25 search, read hit headings, open sections, stop. The result is the passage set. Grep with 3 lines of context also upgrades the code agent.
- Small corpus: Yes. Small corpus means cheap tool calls and short result lists. | Exact names: Yes if the tool is lexical. Exact names are its strength.
- One Mac: Yes, but each step re-reads the history. A 27B model with 16k context is tight over 5 steps. Local tool-call reliability of 27B models is a risk.
- Build: 10 to 15 | Run cost: 3 to 6 LLM calls per story; 1 to 4 minutes locally.
- Risks: Slow and hard to test. Local models loop or stop early. The history can fill 16k tokens. It can open distractor pages. Gain over plain BM25 plus one rerank is not shown.
- Test with no LLM: Not possible without an LLM. Use a hosted model to run it once on the 15 stories, then score names found and wrong-page share. Compare with BM25 top-k at equal tokens.
- Why: No evidence on documentation. The agent costs many calls and the plain BM25 simulation already reaches 94 to 99 of 100. Keep it to the code agent, with context lines.
  - Evidence (2026): In agent harnesses, grep generally gave higher accuracy than vector retrieval; results depend a lot on the harness and tool call style | no exact numbers on the abstract page; full numbers not read | 116-question sample of LongMemEval (chat history, not documents), Chronos harness plus Claude Code, Codex, Gemini CLI | Is Grep All You Need? How Agent Harnesses Reshape Agentic Search | https://arxiv.org/abs/2605.15184
  - Evidence (2026): Agentic search with several tools and rounds cost about 25,807 input tokens per query vs 656 for dense, and recall was below that of the navigation method | context recall 0.481 (agentic BM25/dense/hybrid) vs 0.450 (dense); 10 rounds max | WixQA, 6,221 support articles, 200 questions, Claude Sonnet 4.6 | Don't Retrieve, Navigate (Corpus2Skill) | https://arxiv.org/html/2604.14572v1

### Whole documents in a long context window (no search) [not for this tool]

- What: Put all or most of the documentation into the prompt and let the LLM find the facts. No retrieval step. Self-Route is a middle way: try retrieval first, and fall back to the long context if the model says it cannot answer.
- Change here: Not possible here as stated. 0.5 to 1 MB of text is about 120k to 250k tokens; the window is 16,384 and local models slow down a lot above 30k. Only a small selected page set (3,000 to 6,000 tokens) is realistic.
- Small corpus: The corpus is small by retrieval standards but far too large for 16k tokens. | Exact names: A long context can see exact names, but only if the model attends to them. Not reliable at this size on a local model.
- One Mac: No at the needed length: 120k+ tokens of prompt on a 27B model is slow and memory heavy, and the limit is 16,384.
- Build: 1 to 2 for a Self-Route style fallback; not useful here | Run cost: Minutes per story at 100k+ tokens locally.
- Risks: Lost in the middle, context rot, and distractor pages inside the same prompt. The fixed prompt writes a note for every passage, so a huge prompt breaks its design.
- Test with no LLM: Not applicable. Count tokens of the corpus per product to confirm it does not fit.
- Why: Corpus is 8 to 15 times the window. Evidence shows long context helps only when it fits, and distractors hurt. Use short, focused passage sets.
  - Evidence (2024): Long context beat plain RAG on average when the model can read the whole text; Self-Route keeps close to that at lower cost | Average score LC / RAG / Self-Route: Gemini-1.5-Pro 49.70 / 37.33 / 46.41; GPT-4O 48.67 / 32.60 / 48.89; GPT-3.5-Turbo 32.07 / 30.33 / 35.32; Self-Route used 38% to 61% of LC tokens | LongBench and Infinity-Bench QA tasks, Contriever retriever, top-5 chunks style RAG | Retrieval Augmented Generation or Long-Context LLMs? A Comprehensive Study and Hybrid Approach | https://arxiv.org/html/2407.16833v2
  - Evidence (2023): Accuracy falls when the gold document is in the middle; with GPT-3.5-Turbo it fell below the no-document baseline | 75.8% (first position) vs 53.8% (position 10 of 20) vs 63.2% (last); closed-book 56.1% | Multi-document QA with 20 documents, GPT-3.5-Turbo | Lost in the Middle: How Language Models Use Long Contexts | https://arxiv.org/html/2307.03172
  - Evidence (2025): Performance falls as input grows even on simple tasks; one distractor already lowers it; some models hallucinate from distractors | focused prompt about 300 tokens beat full prompt about 113k tokens on LongMemEval; effect of 4 distractors worse than 1 (no exact percentages given) | 18 LLMs incl. Qwen3-32B and Qwen3-8B, needle-in-haystack variants, 25 to 10,000 words | Context Rot: How Increasing Input Tokens Impacts LLM Performance (Chroma) | https://www.trychroma.com/research/context-rot

### Graph-based retrieval (GraphRAG, LightRAG, HippoRAG) [not for this tool]

- What: An LLM reads the text and builds a graph of entities and relations. Search walks the graph (or summaries of graph communities) to collect passages. It is made for questions that join facts from many documents.
- Change here: Build an entity graph per product from the docs and add graph hits to the candidate list. The prompt would receive entity-linked passages.
- Small corpus: Graph building works on small sets, but gains show only for multi-hop questions. This tool needs lookup of named settings. | Exact names: No. Entity extraction by an LLM can merge or miss option names. Config keys are not natural entities.
- One Mac: Index build needs thousands of LLM calls per product with a 27B model: many hours. Query cost is high for LightRAG and GraphRAG.
- Build: 15 to 30 | Run cost: Small for HippoRAG (about 7k tokens), very large for LightRAG and GraphRAG.
- Risks: Brings in neighbour entities: more distractors (same words, other component). Entity merging errors. Big build cost. Local models give weak extraction.
- Test with no LLM: Not possible; graph build needs an LLM. A cheap proxy: a co-occurrence graph of identifiers, but this is a different method.
- Why: Evidence shows no gain on fact lookup, large token cost, and more noise risk. This task is lookup of exact names, not multi-hop reasoning.
  - Evidence (2026): On simple fact retrieval, reranked vanilla RAG was best or tied; graph methods only led on complex reasoning | Novel fact retrieval ACC: RAG+rerank 60.92, LightRAG 58.62, HippoRAG 52.93, MS-GraphRAG 49.29; complex reasoning: MS-GraphRAG 50.93, LightRAG 49.07, RAG+rerank 42.93 | GraphRAG-Bench, novel corpus from Gutenberg, GPT-4o-mini | When to use Graphs in RAG: A Comprehensive Analysis for Graph Retrieval-Augmented Generation | https://arxiv.org/html/2506.05690v3
  - Evidence (2026): Large prompt cost for graph methods | Tokens per query: vanilla RAG 879, HippoRAG 7,208, LightRAG 100,832, MS-GraphRAG local 38,707, global 331,375 | same benchmark, novel dataset | When to use Graphs in RAG (GraphRAG-Bench) | https://arxiv.org/html/2506.05690v3

Key claims:
- [high] A PageIndex-style tree navigator lost to hybrid vector search; the table-of-contents selection step was the stated bottleneck | vector agentic system won 68% of pairwise comparisons on 1,200 SEC filings (75 questions) | https://arxiv.org/html/2511.18177v1
- [high] The 98.7% PageIndex figure is self-reported by the vendor, with no judge details and no independent check | 98.7% on FinanceBench (Mafin 2.5) | https://github.com/VectifyAI/Mafin2.5-FinanceBench
- [high] A 7B open listwise reranker lifts BM25 top-100 strongly, but only web-search data is shown | nDCG@10 DL19 0.5058 (BM25) to 0.7420 (RankZephyr) | https://arxiv.org/html/2312.02724
- [medium] Navigating a compiled hierarchy beat dense and agentic retrieval on support articles, at 53k tokens per query vs 656 for dense | Token F1 0.460 vs 0.363 (dense); context recall 0.652 vs 0.450 | https://arxiv.org/html/2604.14572v1
- [high] Graph methods do not beat reranked vector search on fact lookup and cost far more tokens | Fact retrieval 60.92 (RAG+rerank) vs 49.29 to 58.62 (graph); LightRAG 100,832 tokens per query vs 879 | https://arxiv.org/html/2506.05690v3
- [medium] Long context needs distractor control: the position of the key passage changes accuracy by 22 points, and focused short prompts beat long ones | 75.8% vs 53.8% (first vs middle of 20 docs, GPT-3.5-Turbo) | https://arxiv.org/html/2307.03172

Notes: Looked for: a direct test of table-of-contents navigation, listwise reranking or graph retrieval on a small set of technical product documentation with exact setting names. Not found. All evidence comes from finance filings, support articles, web search, novels and chat history, so any gain here is likely but not shown. I could not read the full text of the 'Is Grep All You Need' paper (no numbers), the RankGPT paper, or the ReasonRank paper (its BRIGHT numbers come from a search summary only, so treat them as unverified). RankGPT-4 BM25 numbers were not found in my reads. Context-rot numbers are qualitative on the page I read. Self-Route and Lost in the Middle used much larger or older models than a 27B local model, so only the direction transfers. Worth testing next, outside my topic: adding neighbour lines to code hits and small-to-big expansion (the finance paper reports a 65% win rate for adding neighbour chunks), plus cross-encoder reranking effects (MRR@5 0.160 to 0.750 in that paper, a single odd setting). The 16,384 window sets the hard limit: any LLM selection step must see candidates, not the whole corpus, or a heading outline of about 6,000 tokens at most.

## Check: critic

```json
{
 "missing_methods": [
  {
   "name": "Fix the embedder and chunker size mismatch: set max_seq_length on purpose and embed windows of about 300 word pieces, then return the parent section (max over windows)",
   "why_it_matters_here": "13 to 23 percent of sections are over 1,500 characters. The embedder silently drops the tail, so a name late in a section is invisible to dense search. The chunker counts cl100k tokens, the embedder counts word pieces. No survey names this. It is cheaper than a new embedding model.",
   "source_url": "none (plain engineering step; no source read in this pass)"
  },
  {
   "name": "Apply the 0.4 threshold after fusion or rerank, or only to dense-only hits",
   "why_it_matters_here": "The code applies the cosine cut before the reranker (retriever.py:188). Any BM25-only hit has a low cosine and would be dropped. Without this change, a BM25 arm is partly cancelled. Also the cross-encoder could save chunks that dense score misses.",
   "source_url": "none"
  },
  {
   "name": "Page-level aggregation then section pick: score pages by max or sum of chunk scores (BM25 and dense), keep the top 2 or 3 pages, then take sections from those pages only",
   "why_it_matters_here": "A third to a half of retrieved text comes from pages the key does not name. A score-based page prior fixes this with no LLM call. The surveys only name an LLM outline step, and May idea 20 lost with that. Fits the 'choose pages, then sections' idea.",
   "source_url": "none"
  },
  {
   "name": "Docs-side definition index built by script: pull backtick names, table rows, definition lists and key: value lines with their sentence and default, index each as a short passage",
   "why_it_matters_here": "Goal is each name together with its describing sentence. A regex pass over 45 to 70 Markdown files costs about 3 hours and no LLM. The surveys name this only for code (option catalogue) or with an LLM (propositions).",
   "source_url": "none"
  },
  {
   "name": "Docs-to-code name bridge: grep the code only for exact names found in the retrieved docs or in the story, with -w, no test folders, and 10 lines of context",
   "why_it_matters_here": "Uses the finding that an exact-name hit with neighbour lines is useful. It replaces the LLM-written patterns with a deterministic step and can confirm defaults. It is cheaper than the option catalogue.",
   "source_url": "none"
  },
  {
   "name": "Component tag from path and title (server, adapter, admin console, client) shown in the passage header and used as a soft filter",
   "why_it_matters_here": "Distractors came from a different component with the same words (truststore). A path rule costs about 1 hour and does not need a model to judge. An LLM grader may fall for the same distractor.",
   "source_url": "none"
  },
  {
   "name": "Token-budget packing with coverage: pick passages greedily by new story or key terms per token, drop near-duplicates (MMR style)",
   "why_it_matters_here": "The goal is names inside 3,000 to 6,000 tokens. Top-5 by score ignores size and overlap. Greedy packing is cheap and measurable with the answer keys.",
   "source_url": "none"
  },
  {
   "name": "Pseudo-relevance feedback without an LLM: after round one, add rare identifiers from the top 2 pages to the BM25 query (RM3 style)",
   "why_it_matters_here": "A cheap name-chasing second round. It finds names that sit on the right page but not in the story. Test it only after plain BM25.",
   "source_url": "none (RM3 is old; no source read in this pass)"
  },
  {
   "name": "Corpus hygiene: keep front-matter title and description, skip headings inside code fences, expand or strip Keycloak template macros, drop near-duplicate sections",
   "why_it_matters_here": "Front matter is dropped now (title lost). 27 false headings in gitlab, 13 in keycloak. The macros hide command names. All are one-time fixes before any other test.",
   "source_url": "none"
  },
  {
   "name": "MaxP for the cross-encoder: score windows of a long section and take the max, and use a short query (title plus criterion) in place of the long keyword query",
   "why_it_matters_here": "MiniLM has a limit near 512 tokens in total. A long query leaves little room for the chunk. This is a free change and may explain part of the rerank noise.",
   "source_url": "none"
  }
 ],
 "verdicts_to_doubt": [
  {
   "method": "Listwise LLM relevance grading (distractor filter)",
   "doubt": "Marked strong. The same kind of 27B model made the wrong statements from the truststore distractor, so it may fail to filter it. The fixed prompt already asks for a fit note per passage. The grader also uses the 16K window. Doubt that it beats a path-based component tag."
  },
  {
   "method": "Structure-aligned chunks with heading-path header",
   "doubt": "Marked strong. The chunker already puts 'Section: A > B > C' in the embedded text. The remaining gain is only file title and front matter. This step is mostly done."
  },
  {
   "method": "Qwen3-Reranker 4B in place of MiniLM",
   "doubt": "Marked strong. A 4B reranker beside a 27B LLM with 16K context may not fit in memory on one Mac, and CPU speed for 30 long candidates is untested. Only the 0.6B is realistic. A reranker cannot fix recall at 30, so check recall first."
  },
  {
   "method": "Qwen3-Embedding (or any new embedder)",
   "doubt": "Cosine scores change, so the locked 0.4 threshold has no meaning. It needs re-ingest and a new threshold. Fixing the 384 truncation by windows gives much of the gain for less."
  },
  {
   "method": "Score fusion with a weighted sum",
   "doubt": "Weight tuning on 15 stories that were already used for tuning is overfitting. RRF has no weight. Keep it only as a fixed, pre-declared setting."
  },
  {
   "method": "BM25 as strong candidate",
   "doubt": "The 94 to 99 of 100 result is an upper limit because stories came from the same pages. May idea 5 is also confounded with the no-map query. Real gain may be small, mostly on Mastodon and Bitwarden."
  },
  {
   "method": "Contextual retrieval (LLM line per chunk)",
   "doubt": "Rated candidate. A local 27B model on 1,000 or more chunks per product costs hours of run time, and heading paths give most of the context already. The cost is more than the stated build hours."
  },
  {
   "method": "Name-recall metric as main metric",
   "doubt": "Strong, but the name lists were written from the same pages and used for tuning. Substring matching favours large passages unless the token budget is fixed. It does not show that the LLM writes better requirements (a prompt change did not move that)."
  },
  {
   "method": "Whole documents in long context: not for this tool",
   "doubt": "Too hard. Study 2 arm D won on the smallest corpus (Bitwarden, 22 to 28K tokens). A page-level fallback for tiny corpora is fair when 3,000 to 6,000 tokens is the goal."
  },
  {
   "method": "Option catalogue and tree-sitter index (10 to 16 hours)",
   "doubt": "They exceed the 10 hour rule, and five languages multiply the work. The cheap docs-side definition index and a name-driven grep give most of the value."
  },
  {
   "method": "Per-criterion queries with fusion",
   "doubt": "Verdict is fair, but with 4 to 6 criteria and a reranker it adds noise. May idea 16 (multi-query) showed this."
  }
 ],
 "conflicts_with_may_or_code": [
  "BM25 with RRF: May idea 5 already ran (15 top-1 of 40) but it is confounded with the no-map query and had no reranker. Rerun as a clean arm, not as new work.",
  "Story text as query without the keyword map: May idea 10 (14 vs 7 top-1). Only the keyword order bug (list(set)) is new.",
  "HyDE, query2doc, LLM expansion, multi-query: May ideas 11, 12 and 16 gave no gain over plain story text.",
  "Iterative or agentic retrieval: May idea 17 (ReAct) gave no gain.",
  "Two-step outline selection by an LLM: May idea 20 lost to baseline (5 vs 7 top-1).",
  "Agentic grep: May idea 18/19 already is a 3-pattern grep agent. The silent failures (case, per-file limit, test files, \\d in POSIX ERE) are known.",
  "Heading-path header: already in the chunker prefix and already embedded.",
  "Cross-encoder rerank over 30 candidates: already used. Only the model swap is new.",
  "Whole documents: Study 2 arm D already tested it; better only on the smallest corpus.",
  "Code makes hard: the threshold is applied before the reranker, so BM25-only hits are lost unless the code is changed.",
  "Code makes hard: each study script has its own copy of ingestion, so a change must be copied into the near-copy scripts. The shared vectordb is cleared at ingest, so no parallel runs.",
  "Code makes hard: locked values (0.4, embedder, reranker, 30 candidates, top_k 5) need a lab-notebook note to change.",
  "Chroma has where_document, but the store does not expose it. BM25 needs its own index over the same chunk list.",
  "Keyword order is random per process (list(set)), so any A/B must fix the seed or remove the map first."
 ],
 "ranking": [
  {
   "rank": 1,
   "method": "No-model harness: name-recall per token budget, recall at 30 and at 5, bootstrap on paired stories",
   "reason": "Everything else depends on it. A script can measure all later steps in seconds with the answer keys, before any generation run. Report per product, not pooled."
  },
  {
   "rank": 2,
   "method": "Query fix: story text plus title plus criteria, no Bitwarden keyword map, deterministic",
   "reason": "One hour. May idea 10 supports it. It also removes run-to-run noise."
  },
  {
   "rank": 3,
   "method": "Hygiene and size fix: front-matter title kept, no fake headings in code fences, Keycloak macros, windows under the embedder limit, threshold after fusion or rerank",
   "reason": "Cheap and removes silent faults. It must come before BM25 so the BM25 arm is not cancelled by the threshold."
  },
  {
   "rank": 4,
   "method": "BM25 with identifier-aware tokens plus dense, RRF, then cross-encoder, over the same chunks",
   "reason": "Matches the main fault (missed exact names). A clean arm that May never ran. Fixed RRF, no weight tuning."
  },
  {
   "rank": 5,
   "method": "Page-level aggregation, component tag, then sections from the top 2 or 3 pages",
   "reason": "Targets the off-page share and the distractor fault with no LLM. Test only after rank 4 shows recall."
  },
  {
   "rank": 6,
   "method": "Token-budget packing with coverage and small-page fill (whole page when under about 1,500 tokens)",
   "reason": "Gives name with sentence inside 3,000 to 6,000 tokens. Pure script, measurable on the keys."
  },
  {
   "rank": 7,
   "method": "Docs-side definition index (name, sentence, default) plus name-driven grep with context, no tests",
   "reason": "Gives the name-to-sentence link and replaces noisy one-line code hits. About 3 to 6 hours. Do it after ranks 1 to 6 leave a gap."
  },
  {
   "rank": 8,
   "method": "Qwen3-Reranker-0.6B in place of MiniLM",
   "reason": "Costly step that comes last. Run it only if recall at 30 is good and the cross-encoder is the limit. Skip 4B on a Mac that also runs the 27B LLM."
  }
 ],
 "biggest_risk": "The author tunes on 15 stories whose keys came from the same pages. Name-recall rises, but the LLM still writes the same count of supported specific requirements. The gain is an artefact, and new distractors raise wrong facts.",
 "notes": "I did not use the web in this pass. No URL was read, so every source field says none. I know public work such as contextual retrieval, RM3, MaxP and BM25 hybrid fusion, but I give no number for them. Check these before the thesis cites them. Three rules for the plan. First, do the cheap script tests with the answer keys before any generation run. Second, change one thing per arm and fix the keyword order first. Third, reserve the unused stories as a final test, and write 3 to 5 new keys for them."
}
```

## Check: verify_claims

```json
{
 "checks": [
  {
   "n": 1,
   "result": "partly",
   "what_the_source_says": "Table shows convex (alpha 0.8) above RRF on 4 datasets: SciFact 0.753 vs 0.730, FiQA 0.496 vs 0.464, HotpotQA 0.699 vs 0.675, FEVER 0.744 vs 0.721. nDCG@1000 (SciFact @100). Out-of-domain, MiniLM dense.",
   "caveat": "Only 4 datasets read, 9 and the +0.015 low end not checked. Gains are small. Tuned weight needs a labeled set, which you have only in small size."
  },
  {
   "n": 2,
   "result": "confirmed",
   "what_the_source_says": "HotpotQA BM25 0.682, dense MiniLM 0.520; FEVER 0.689 vs 0.558; FiQA dense 0.467 vs BM25 0.315. Convex 0.699 (HotpotQA), 0.744 (FEVER). nDCG@1000, zero-shot.",
   "caveat": "MiniLM is a small model and the sets are Wikipedia and finance, not product docs. Direction is useful, size is not."
  },
  {
   "n": 3,
   "result": "confirmed",
   "what_the_source_says": "Model card: Qwen3-Reranker-0.6B MTEB-R 65.80, MTEB-Code 73.42; 4B 69.76 and 81.20; BGE-reranker-v2-m3 57.03 and 41.38. Top-100 from Qwen3-Embedding-0.6B, authors' own runs.",
   "caveat": "Vendor numbers, not independent. Code score is for code retrieval tasks, not docs. Test on your own data and check local runtime support."
  },
  {
   "n": 4,
   "result": "confirmed",
   "what_the_source_says": "Table 7, MTEB English v2 retrieval: Qwen3-Embedding-0.6B 61.83, gte-Qwen2-7B-instruct 58.09, multilingual-e5-large-instruct 53.47. Table 1 lists 32K length. all-mpnet-base-v2 is not in the paper.",
   "caveat": "Authors' own benchmark. No mpnet comparison, so the gain over your current model is unknown. 384-token limit for mpnet is from model docs, not this paper."
  },
  {
   "n": 5,
   "result": "confirmed",
   "what_the_source_says": "MLDR nDCG@10 averages: dense 52.5, sparse 62.2, multi-vector 57.6, dense+sparse 64.8. MIRACL dev: dense 69.2, dense+sparse 70.4. The paper calls the model M3-Embedding.",
   "caveat": "MLDR is long documents in many languages. Gain on short product-doc sections is likely nearer the small MIRACL gain."
  },
  {
   "n": 6,
   "result": "confirmed",
   "what_the_source_says": "bge-large, no reranker, cov-nDCG@10: structure cut +0.041 (Wiki), +0.019 (QASPER); heading path vs placebo +0.0099 and +0.0161; LLM context vs placebo -0.012 and +0.005; routing -0.0326 and -0.0147.",
   "caveat": "Structure-cut and LLM-context figures are derived from Table 2, not pre-registered tests. Wikipedia and QASPER are not product docs. The LLM-context sign flips."
  },
  {
   "n": 7,
   "result": "confirmed",
   "what_the_source_says": "Top-20 failure rate 5.7%: contextual embeddings 3.7% (35% fewer); plus contextual BM25 2.9% (49% fewer); plus Cohere rerank of top 150, 1.9% (67% fewer). Gemini embeddings. Under 200,000 tokens fits in prompt.",
   "caveat": "Vendor test on its own data. The 49% case has no reranker, as claimed. The 16,384 context limit is the student's own fact."
  },
  {
   "n": 8,
   "result": "confirmed",
   "what_the_source_says": "Listwise LLM grader pruned about 68% of chunks, kept about 96% recall, added about 0.7 s. Pointwise fixed cutoff fails (scores not calibrated), but no figures given. Naive top-N: 7% pruned at 98% recall.",
   "caveat": "Vendor blog, label-set size not stated. Pointwise failure is argued in words, not measured with numbers."
  },
  {
   "n": 9,
   "result": "partly",
   "what_the_source_says": "Llama2-7B, Natural Questions: gold only 0.5642, one near distractor 0.4283. Paper says up to -0.38 (-67%) in some cases, and one distractor peaks at -25%. No '19 to 24 percent' line found.",
   "caveat": "The 0.4283 drop is about 24% relative, so the figure is derived. The 18-distractor count is unchecked. Small 7B model, short passages."
  },
  {
   "n": 10,
   "result": "confirmed",
   "what_the_source_says": "115 synthetic support queries, BM25+dense hybrid, K=10, 512-token chunks. Hit@10 baseline 51.30 to 47.83 with fusion and rerank. Top-3 gains not significant after correction (adj p 0.125 to 1.0). Near-duplicates blamed.",
   "caveat": "Small set of 115 synthetic queries, one KB. Closest to product docs of all claims, but weak power."
  },
  {
   "n": 11,
   "result": "partly",
   "what_the_source_says": "Hybrid baseline MRR@10 0.430; regex router to BM25-only 0.524 (+21.8%). Expanders and reranker alone 0.292 to 0.316 (-26% to -32%); full pipeline -40.6%, router plus expander -41.3%.",
   "caveat": "Vendor blog. LLM conditions ran on only 2 of 12 repos, so directional. Python code queries, not docs."
  },
  {
   "n": 12,
   "result": "confirmed",
   "what_the_source_says": "Vector-based agentic RAG won 68% of pairwise comparisons over the hierarchical node system. 1,200 SEC filings, 75 questions. Bottleneck named: retrieval at the table-of-contents level.",
   "caveat": "Financial filings, large corpus, 75 questions. Small structured docs may behave differently. Does not test PageIndex itself exactly."
  },
  {
   "n": 13,
   "result": "confirmed",
   "what_the_source_says": "Repo reports 98.7% on FinanceBench for Mafin 2.5, self-reported by VectifyAI. No judge model named; human annotations for ambiguous items; no independent check. Competitor results listed as not public.",
   "caveat": "Treat as marketing. The page itself says the benchmark has ground-truth errors and mostly single-document tests."
  },
  {
   "n": 14,
   "result": "partly",
   "what_the_source_says": "RankZephyr 7B reranking BM25 top-100: DL19 nDCG@10 0.5058 to 0.7420. Also tested DL20 to DL22, BEIR NEWS and COVID, and NovelEval.",
   "caveat": "Number is right, but 'only web-search data' is too strong: BEIR sets are included. Still no product-doc test. A 7B listwise model is slow on local hardware."
  },
  {
   "n": 15,
   "result": "partly",
   "what_the_source_says": "GraphRAG-Bench Novel set, fact retrieval accuracy, GPT-4o-mini: RAG+rerank 60.92, MS-GraphRAG 49.29, LightRAG 58.62, but HippoRAG2 60.14. LightRAG 100,832 tokens per query vs 879 for vanilla RAG.",
   "caveat": "Graph methods are close or slightly below, not clearly worse. HippoRAG2 is omitted from the range. Token baseline is vanilla RAG, not reranked. Fiction novels."
  },
  {
   "n": 16,
   "result": "confirmed",
   "what_the_source_says": "Abstract of arXiv 2608.01507 (2 Aug 2026), SWE-QA: semantic search 65.2% correct, grep subagent (deep agentic search) 46.2%. Semantic search cost under half per correct answer. Preprint, not peer-reviewed.",
   "caveat": "Only the abstract was read. Questions are about whole repos; your exact-name lookups may differ. Not peer-reviewed."
  },
  {
   "n": 17,
   "result": "confirmed",
   "what_the_source_says": "Pearson r between nDCG@k and utility (BERTScore change vs no context) is 'small but positive' and falls as k rises. TREC DL19/DL20, 43 and 54 queries, Llama-3-8B 8-bit. Values only in figures.",
   "caveat": "Very few queries and web-search data. Text shows '4343 and 5454', a typo for 43 and 54. No numbers to quote."
  },
  {
   "n": 18,
   "result": "partly",
   "what_the_source_says": "Table 1, BM25, Kendall tau: eRAG 0.301 to 0.629 over five sets (0.426 to 0.629 on NQ, TriviaQA, HotpotQA). KILT provenance 0.007 to 0.216. Answer-containing 0.232 to 0.398. Direction holds.",
   "caveat": "Quoted ranges are wrong, so do not copy them. The conclusion that eRAG beats the label metrics holds. Short-answer tasks, T5 FiD reader; long requirements may differ."
  },
  {
   "n": 19,
   "result": "confirmed",
   "what_the_source_says": "Llama2-7B, Natural Questions: gold only 0.5642; one near distractor 0.4283; ADORE hard negatives 0.4068, 0.3815, 0.3626 for 1, 2, 4 distractors.",
   "caveat": "Short passages and one small model. The hard-negative setting is a different prompt layout from the near-distractor setting."
  },
  {
   "n": 20,
   "result": "partly",
   "what_the_source_says": "Kappa over 32 prompts 0.20 to 0.64 (text also says 0.62 once). Paraphrases of best prompt: mean kappa 0.50 to 0.72. The oracle scores 0.892, 0.747, 0.864, 0.947 were not found on this page.",
   "caveat": "Kappa part holds. The oracle and Gemini numbers need another source (maybe a different paper). Do not cite them from this one."
  },
  {
   "n": 21,
   "result": "confirmed",
   "what_the_source_says": "Table 4, DROP: clustered SE 1.34 vs naive 0.44 (ratio about 3). Equation 9: delta 0.03, 80% power, alpha 0.05, paired, no clustering gives about 969 items. Recommends paired differences.",
   "caveat": "969 uses fictional but reasonable inputs and no clusters. It is a rough guide. With 15 stories only large effects can show."
  }
 ],
 "notes": "The weakest claims are 18 and 20: the quoted ranges in 18 are wrong, and the oracle numbers in 20 are not in the cited paper. Claim 1 says 9 datasets but only 4 were read, and claim 15 leaves out HippoRAG2, which scores close to reranked RAG. Claims 11, 13 and 7 are vendor tests, so treat them as hints, not proof."
}
```

