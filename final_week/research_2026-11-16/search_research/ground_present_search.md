Paths: S = /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/secreqgen/src/secreqgen ; SC = /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/secreqgen/scripts. Read only. No model call, no experiment script run. No tool call was refused. My corpus script is at /private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/corpus.py (it only reads; code is also summarised in section 4).

1 INGESTION

Loader (S/ingestion/loader.py)
- MarkdownLoader.load reads the whole file as UTF-8 text (lines 64-82). It keeps filename and size_bytes only.
- The study script loads only files that match docs_dir.glob("**/*.md"), sorted (SC/run_cross_family_winning_config.py:312). A file that fails to load or chunk is skipped with a bare "except: pass" (lines 316-317).

Chunker (S/ingestion/chunker.py), ArchitectureAwareChunker
- Defaults: max_chunk_tokens=512, overlap_tokens=50, tiktoken cl100k_base, max_chunking_level=3 (lines 72-99). The study uses max_chunking_level=3 (script line 309).
- Front matter: FRONT_MATTER_PATTERN (line 67) matches "---...---" only at the start of the file. _strip_front_matter (372-395) drops it. Its fields (title, description) are not kept.
- Headings: HEADER_PATTERN = ^(#{1,6})\s+(.+)$ (line 56). _parse_markdown_structure (397-485) keeps only headings of level 3 or less as section borders (lines 428-433). Heading levels 4 to 6 stay inside the body of the parent section (this is the "folding"). The heading line itself is cut out of the body and goes into the hierarchy.
- Text before the first heading becomes a section of level 0 with no hierarchy (440-450). A file with no heading of level 3 or less becomes one section (175-183).
- A heading with an empty body makes no section (line 475). A parent heading that has only child headings makes no chunk of its own.
- Hierarchy: kept as a level-to-title map (420-465). Siblings do not become ancestors of each other.
- Chunk text = "Section: A > B > C\n\n" + body (_format_hierarchy_prefix 712-727; used at 504-505). So the prefix is embedded and also shown to the LLM.
- Size limit: if prefix + body is 512 cl100k tokens or less, it is one chunk (510-522). Otherwise _split_large_section (531-631) cuts at blank lines. Paragraphs that are too big are cut by sentence (659) or by 256-word blocks (666-671). Overlap is the last 50 tokens of the old chunk (675-710). The prefix is repeated in every part.
- Chunk metadata: chunk_id (sha256 of "path:index", 12 hex, lines 729-742), source_document (the absolute path), section_hierarchy, chunk_index (it restarts at 0 in each file), token_count, section_title, section_level, and for split parts is_split and split_part.
- The vector store adds document_type to the metadata (vectorstore.py:189-195). Chroma keeps only str, int, float, bool. Lists are joined by commas (199-204).
- Other formats: YAML is one chunk (142-153). PDF is cut by page markers (200-343). Study 2 does not use them.

Embedder (S/ingestion/embedder.py)
- Model all-mpnet-base-v2, device "cpu", batch 32 (lines 46-48; same defaults in S/config.py:15-17).
- Vectors are normalised (lines 92-97 and 122-127), 768 dimensions. An empty text gives a zero vector (89-90).
- Truncation: the code never sets max_seq_length (grep found none in src or scripts). So the library default of the model applies. The task says it is 384 word pieces. I did not verify this value in the model files. Everything after that point in a chunk is not seen by the embedder. No error and no log.
- Counting mismatch: the chunker counts cl100k tokens with a limit of 512 (chunker.py:74-76, 510). The embedder cuts at 384 word pieces of a different tokenizer. So a chunk that is "small enough" for the chunker can still be cut by the embedder.

Vector store (S/retrieval/vectorstore.py)
- ChromaDB persistent client. Four collections, named prefix_suffix: policies, architecture, standards, system_context (lines 77-84, 116-131). Prefix "secreqgen" (config.py:26). Directory data/vectordb (config.py:25).
- Distance: hnsw:space = "l2" (line 146). Chroma returns squared L2. For unit vectors, cosine = 1 - d/2. QueryResult.similarity does this and clamps to [0,1] (lines 41-60).
- add_chunks uses upsert (line 208).
- query (217-300): it asks each collection for min(n_results, count). Then it sorts all by distance and cuts to n_results. It has an optional "where" filter (222, 262). No script uses it.
- The study script puts ALL docs into the ARCHITECTURE collection (script line 321). The retriever searches POLICY, ARCHITECTURE and STANDARD by default (retriever.py:166-171). So the other two are empty and skipped (vectorstore.py:251-252).

2 RETRIEVAL

Values (S/config.py): top_k=5 (line 85), similarity_threshold=0.4 (line 101). The class default in SimpleRetriever.__init__ is 0.4 too (retriever.py:111). rerank_candidates=30 (line 113). The study script passes cfg.retrieval.top_k, cfg.retrieval.similarity_threshold and rerank_candidates=30 (script lines 397-402), with CrossEncoderReranker().

Query text (retriever.py:238-268). Exact order:
1. "Security requirements: " + the keywords joined by spaces. Only if any keyword was found.
2. "Feature: " + title.
3. "Requirements: " + acceptance criteria joined by "; ". Only if there are any.
Parts are joined by one space. The story sentence ("As a ... I want ...") is NOT in the query. It is read only to find keywords (lines 284-288).

Keyword list (lines 18-66, function 270-301)
- SECURITY_KEYWORD_MAP has 29 concepts such as registration, login, password, 2fa, vault, file, upload, share, access, api, token, rate, memory, security.
- Match: whole-word regex on lower-cased title + story + acceptance criteria (line 297). "passwords" does not match "password".
- For each matched concept only the first 3 terms are taken (line 299). They go in a set, then list(set) (line 301). So the keyword order is not fixed.
- Many terms are Bitwarden terms (PBKDF2, vault, master password, DPAPI, E2EE). They are added for every project.

Search (retrieve, 139-216)
- embed_text(query). Dense stage asks for 30 candidates (when a reranker is set) or top_k.
- Threshold filter on cosine (line 188). It is applied BEFORE rerank.
- Reranker (S/retrieval/reranker.py): model cross-encoder/ms-marco-MiniLM-L-6-v2 (line 34). It scores (query, chunk.content) pairs (114-115). It sorts by that score and keeps top_k (120-123). The score goes in metadata["rerank_score"], the dense rank in metadata["dense_rank"]. There is no cut-off on the rerank score. The query is passed unchanged, with the keyword list first.
- If nothing passes: a logger.warning with the best score is written (192-201). The result has 0 chunks. format_context then returns "No relevant security documentation found." (retriever.py:342-343; also prompts.py:361-362).

Format (retriever.py:328-353, prompts.py:344-378)
- Each passage: "### [i] <file name> > <section hierarchy joined with ' > '> (Relevance: 0.xx)" then the chunk text. The default section is "General". Passages are joined by "\n\n---\n\n".
- Relevance = the DENSE cosine (line 352), never the rerank score. So the order shown (by rerank) and the numbers shown (by cosine) can disagree.
- The chunk text starts again with "Section: ..." so the hierarchy appears twice.
- The generator calls retrieve_for_user_story and format_result_for_prompt (S/generation/generator.py:151-153).

3 CODE SEARCH (SC/run_cross_family_winning_config.py)

- Idea19Retriever (232-300) wraps SimpleRetriever. Docs: doc_retriever.retrieve_for_user_story(user_story, top_k=self.top_k) (257). Code: _code_search (159-229).
- Prompt (113-131). System: "emit exactly 3 grep patterns", "regex compatible with ripgrep (or POSIX grep -E)", one pattern per concern, match function names, class names or keywords, "Do not match documentation prose". Output {"patterns": [...]}. User: story id, title, story text, acceptance criteria. The call uses format="json". The agent here sees the full story text. The doc query does not.
- Patterns: at most 3 (line 194). Parse: _parse_agent_json removes fences and takes the first "{" to the last "}" (146-156). On any error it returns 0 code chunks (178-180).
- Command (196-199): grep -rEnI --max-count=3 --include "*.ext" ... PATTERN REPO_DIR. Case-sensitive (no -i). Timeout 20 s per pattern.
- File types (187-191): .py .rb .go .ts .tsx .js .jsx .java .rs .cs .php .scala .kt .swift .cpp .c .h .hpp. No --exclude-dir.
- Folder: REPOS/<project> (REAL_TEST_CASES/repos). bitwarden maps to bitwarden-server (104-106). If the folder is missing it returns [] with no message (164-165).
- Hits: --max-count=3 is a limit PER FILE, not in total. Then only the first 3 output lines of each pattern are kept (201). Then chunks[:5] (229). So at most 5 hits. A hit is ONE line: path, line number, the line cut to 600 characters, in a code fence (214-218). There are no context lines.
- Relevance of a hit: fixed 0.55 (score=0.55 at line 221; distance = 2*(1-score), line 141). The prompt shows "Relevance: 0.55". The source is "code:<path>:<line>", the hierarchy is the file name.
- Merge (268-276): interleave doc1, code1, doc2, code2... Then the tail of the longer list. Then cut to max_chunks=8 (default, line 241). With 5 doc and 5 code hits, doc5 and code5 are dropped. If there are no code hits, you get the 5 docs.
- RetrievalResult.query_text is only the title (line 280).
- Ingestion in this script: vectorstore.clear() then re-ingest into the shared data/vectordb (308, 321).

4 CORPUS NUMBERS (read only; same rules as the chunker: front matter removed, headings of level 3 or less, empty-body sections dropped, size = characters of "Section: ..." prefix + body, BEFORE any split)

Docs folders under /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/. All five exist. Study 2 docs_dir values: mastodon/docs, extracted_docs_md/keycloak, bitwarden-test-data.

| corpus | md files | MB | h1 | h2 | h3 | h4+ | sections | median | p90 | max | >1500 chars |
| mastodon/docs | 20 | 0.20 | 6 | 72 | 147 | 287 | 218 | 646 | 2030 | 8858 | 30 (14%) |
| extracted_docs_md/keycloak | 70 | 0.53 | 235 | 185 | 43 | 4 | 489 | 855 | 2229 | 5631 | 109 (22%) |
| bitwarden-test-data | 17 | 0.09 | 17 | 45 | 51 | 18 | 102 | 616 | 1823 | 5274 | 18 (18%) |
| mattermost/docs | 45 | 0.94 | 51 | 215 | 694 | 179 | 946 | 803 | 1705 | 20518 | 127 (13%) |
| gitlab/docs | 47 | 0.53 | 21 | 216 | 156 | 43 | 417 | 672 | 2898 | 15653 | 94 (23%) |

Notes:
- Characters are not tokens. About 1,500 characters is near 384 word pieces. A section above about 2,000 characters is also split by the chunker (512 cl100k tokens), so the real chunk count is a little higher than "sections".
- Headings that sit inside code fences, but still count as headings for the chunker: mastodon 4, keycloak 13, gitlab 27, bitwarden 0, mattermost 0. They are included in the h1..h4+ columns.
- Files with front matter (removed): mastodon 18 of 20, bitwarden 11 of 17, gitlab 46 of 47, keycloak 0, mattermost 0.
- 0 empty files. Mastodon has a lot of h4 or deeper (287), so many sections hold folded sub-headings.
- Between 13% and 23% of sections are above 1,500 characters. So between a seventh and a fifth of all sections are cut by the embedder, or split.

5 WHERE TO PLUG IN CHANGES

Easy:
- Query text: only _build_query_from_story (retriever.py:238-268) and _extract_security_keywords. A subclass or a patch is enough. All study scripts call the doc side through retrieve_for_user_story, so one edit reaches all of them.
- Second search (word search, BM25): inside SimpleRetriever.retrieve (retriever.py:176-206), between the dense stage and the rerank. The reranker already takes any list of QueryResult, so a merged list (for example reciprocal rank fusion) of dense and word hits can go straight in. A word index needs the same chunk list that _ingest_project builds (script 311-321). Chroma can also do a word filter with where_document, but the store does not expose it.
- Chunking: swap the chunker class in _ingest_project (script line 309). The chunker has max_chunk_tokens, overlap_tokens and max_chunking_level as arguments, so size and level change without code. The embedder length can be set with model.max_seq_length (not touched now).
- Whole small pages: pass different chunks to add_chunks, or fetch the whole file from source_document (it is an absolute path in the metadata) after the search.
- Format: format_retrieved_context (prompts.py:344-378) is the one place for the passage header and the relevance value.

Hard or fixed by the study:
- Each study script has its own copy of the ingestion and the retriever setup (the task names run_cross_family_winning_config.py as the template; run_adversarial_probe.py and run_idea21_grounded_citation.py are near-copies, per the project notes; I did not open them). A change in src/ reaches them only if they call the changed method. A change in _ingest_project must be copied in each script.
- Idea19Retriever merge, the 8 chunk limit and the 0.55 score are in the script, not in src/.
- The vector store is shared and cleared at every ingest, so two runs at once break each other.
- Locked values: threshold 0.4, embedder, reranker, 30 candidates, top_k 5. A change here must be justified in the lab notebook.
- All docs go into one collection (ARCHITECTURE), so document types give no filter now.

6 SURPRISES (possible faults of the search)

1. The story sentence is not in the query (retriever.py:254-268). The query starts with a keyword list. This is what the task already said. The code agent, in contrast, sees the full story (script 126-131).
2. Keyword order is random: list(set) at retriever.py:301. Python string hashes change per process, so the same story can give a different query text and a different result in another run. This adds noise to repeated runs.
3. The keyword map is made for Bitwarden (retriever.py:20-66: PBKDF2, vault, master password, DPAPI). It is applied to every project. Short words such as "file", "access", "rate", "device" and "security" can trigger it and add off-topic terms. Only 3 terms per concept are used (line 299).
4. Relevance shown to the LLM is the dense cosine, not the rerank score (retriever.py:352 and reranker.py:101). Order and number can disagree. Code hits always show 0.55, which looks like a real score (script 141, 221).
5. The threshold (0.4) is applied before the rerank (retriever.py:188 and 205). A chunk that the cross-encoder would rank high is lost if its dense cosine is below 0.4. When all pass the filter, the dense stage is not the limit; the 30 candidates are.
6. Silent cut by the embedder: no max_seq_length is set, and 13% to 23% of sections are above about 1,500 characters (section 4). The rest of such a chunk does not count in the dense score. The cross-encoder also has its own limit (the model is built for 512 tokens; the query is long, which leaves less room for the chunk). Not measured here.
7. Headings inside code fences are read as section borders (chunker.py:56, 428-433; no fence check). Found in gitlab (27), keycloak (13), mastodon (4). A "# comment" line in a shell or YAML block starts a false section and puts the comment text in the hierarchy.
8. A section with an empty body is dropped (chunker.py:475). A heading that only has children has no chunk of its own. Its title survives only in the "Section:" prefix of the children.
9. The heading line is removed from the body and sits only in the prefix. The prefix is embedded and shown to the LLM, and then shown again as the passage header (prompts.py:375). It uses prompt space twice.
10. The merge drops the 5th doc and the 5th code hit when both lists are full (script 268-276 with max_chunks=8). Docs keep their rank order only for the first four.
11. Code search quality (script 187-229):
   - --max-count=3 is per file, then the first 3 lines of the whole output are kept. grep walks files in directory order, so one early file (a test, a spec or a vendor folder) can fill all 3 slots of a pattern.
   - There is no --exclude-dir, so test and vendor code is searched.
   - Search is case-sensitive.
   - A hit is one line without context.
   - The prompt says "ripgrep or POSIX grep -E", but the tool is plain grep -E. Patterns such as \d are not valid POSIX ERE and may match nothing or fail. A pattern error gives an empty stdout, and the code does not look at stderr or the return code (lines 196-201), so it counts as "no hit" with no message.
   - If the code folder is missing, the result is silently empty (164-165).
12. _ingest_project hides all errors (script 316-317). A file that cannot be read gives no message, only fewer chunks.
13. Chunk size units differ: chunker 512 cl100k tokens, embedder 384 word pieces (see section 1). The chunker's 50-token overlap and 512 limit are not tuned to the model that embeds.
14. The only log of an empty result is logger.warning (retriever.py:192-201). The Idea19Retriever reports above_threshold=len(chunks) and query_text=title (script 279-283), so these two fields do not describe the doc search. A run that gets no doc hits but 5 code hits looks fine in the result file.
15. Chroma is told "l2" (line 146) and the code converts to cosine (line 60) with a clamp at 0. This is correct only because vectors are normalised. A zero vector (empty text, embedder.py:89-90) gives distance 1.0 to a unit vector, so cosine 0.5, which would pass the 0.4 threshold. This is only a risk for an empty query or an empty chunk. Chunks with empty text are not made now.