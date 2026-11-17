REPORT: what May tested about the search step
Sources: NB = coded_project/secreqgen/docs/RAG_ABLATION_LAB_NOTEBOOK.md. AUD = RAG_RETRIEVAL_AUDIT_2026-05-19.md. HO = HANDOFF.md (top section, "CURRENT STATE 2026-05-25"). RES = docs/RAG_IMPROVEMENT_RESEARCH_2026-05-24.md. 16NOV = final_week/tool_improvement_research_2026-11-16.md section 2. I did not open the closed folders. No file changed. No model called. No tool call was refused.

Two facts to keep in mind for all rows. (a) The May retrieval ideas 1 to 20 were measured with a P@k judge (llama3:8b, temperature 0) on 8 stories for each of 5 projects (40 stories), one run for each cell, no repeat (NB section 4, section 6 Phase A to C). (b) Judge labels: relevant, partial, irrelevant. Strict P@k counts relevant only. Lenient counts partial as half. Top-1 counts stories whose first passage is "relevant". nDCG@5 was added on 20 May (NB section 8).

1. TABLE OF IDEAS

Phase A. Retrieval only (NB section 3 and section 6 Phase A). Metric: top-1 relevant out of 40 stories / P@k strict / P@k lenient. 5 projects, 8 stories each, 1 run.
- Idea 1 baseline_threshold_fix_only. Threshold 0.4, old chunker, keyword-expanded query. Result: 7 / 0.150 / 0.294. Verdict: reference point.
- Idea 2 frontmatter_strip. Strips YAML front matter before chunking. Result: 7 / 0.159 / 0.298. Verdict: "barely moves the needle"; hygiene only.
- Idea 3 h3cap_plus_hierarchy_fix. Chunks at heading level 3 at most, fixes a sibling bug. Result: 8 / 0.180 / 0.326. Verdict: the sweet spot for chunk size.
- Idea 4 ce_rerank_phase4. Adds cross-encoder rerank (ms-marco-MiniLM-L-6-v2) over 30 candidates. Result: 13 / 0.260 / 0.367. Verdict: strong (best strict P@k).
- Idea 5 bm25_hybrid_rrf. Adds BM25 (rank_bm25, over chunk text) and dense, merged by reciprocal rank fusion (k=60). No reranker. Result: 15 / 0.258 / 0.398. Verdict: "strongest single retrieval idea". Per project, mastodon 1 to 5 and bitwarden 3 to 5.
- Idea 6 chunking_level_2. Coarser chunks. Result: 7 / 0.158 / 0.328. Verdict: no help.
- Idea 7 chunking_level_4. Finer chunks. Result: 7 / 0.159 / 0.298. Verdict: no help.
- Idea 8 threshold_0_3. Result: 8 / 0.160 / 0.348. Verdict: small, no gain over 0.4.
- Idea 9 top_k_10. Result: 8 / 0.163 / 0.310. Verdict: no gain.
- Idea 10 no_keyword_expansion. Query is "Feature: title + story + acceptance criteria", with no keyword map. Result: 14 / 0.218 / 0.376. Verdict: the keyword map "was hurting"; top-1 doubled from 7 to 14.

Phase B. LLM query rewrite (mistral-small3.2:24b, on top of idea 4), 15 cells (NB section 6 Phase B):
- Idea 11 hyde_query. LLM writes a fake answer, which is embedded. Result: 13 / 0.182 / 0.336. Verdict: not better than raw story text (idea 10).
- Idea 12 llm_query_rewrite. LLM rewrites the story as a security query. Result: 12 / 0.198 / 0.331. Verdict: a wash. Best on bitwarden only (6 of 8 top-1).
- Idea 16 multi_query_decompose. 3 to 5 sub-queries, merged. Result: 10 / 0.236 / 0.386. Verdict: weaker on top-1; extra sub-queries add noise.

Phase C. Agents (mistral-small3.2:24b as agent), 20 cells (NB section 6 Phase C):
- Idea 17 react_iterative_retrieval. Up to 3 rounds of observe and re-query. Result: 12 / 0.215 / 0.363. Verdict: no gain.
- Idea 18 code_search_agent. The agent writes 3 grep patterns; grep -rEnI over repos/<project>; 3 hits for each pattern are kept. Result: 12 / 0.228 / 0.403. Gitlab 3 of 8 and mattermost 3 of 8, bitwarden 0 of 8 (repo not cloned). Verdict: later reframed (see below).
- Idea 19 hybrid_doc_code_agent. Idea 4 doc retrieval plus idea 18 code hits, interleaved. Result: 18 / 0.335 / 0.578. Verdict: winner. Became the "winning config".
- Idea 20 section_nav_agent. The LLM reads the table of contents and picks sections. Result: 5 / 0.140 / 0.304. Verdict: worse than baseline; the model picked intro sections; the TOC was up to 1000 items.

Phase D. Generation (not retrieval), qwen3:30b, 3 stories for each of 5 projects, 15 cells for each idea (NB section 6 Phase D):
- Idea 13 self_critique_refine (llama3 critic). 15 of 15 ran, 5.3 requirements for each story. It changed the output schema, so it breaks the F1 pipeline. Verdict: viable only with schema work.
- Idea 14 chain_of_thought. 10 of 15 ran. All 3 mattermost stories gave reasoning and no requirements. Verdict: not recommended.
- Idea 15 few_shot_exemplars. 15 of 15 ran, 7.3 s for each story. Judged by manual read, no metric. Verdict: winner. It is in the winning config.

Later work on the search (NB):
- Phase E, corpus enrichment plus idea 19 re-run (NB section 8). Gitlab 1 to 47 files, mattermost 2 to 45 files. Top-1 gitlab 2 to 3 of 8; mattermost 3 to 0 of 8. nDCG@5 0.897 and 0.864. Verdict: top-1 strict is brittle; nDCG@5 should lead. The "code search rescues sparse corpora" finding was reframed as an effect of near-empty doc corpora.
- Phase F, cross-family run (NB section 9). Idea 19 plus idea 15, 4 models, 5 projects, N=10, 8 stories each. This tests the whole pipeline with F1, not a search idea. 8 of 20 cells significant per run, 1 of 20 per story. Verdict: "project and model conditional".
- Bitwarden code-path fix (NB section 10). The driver looked for repos/bitwarden but the folder was repos/bitwarden-server, so code search had returned nothing. After the fix, 3 of 4 bitwarden cells are still "STRONG -". Verdict: F1 precision-penalty artefact (see part 2).
- Phase H, adversarial probe (NB section 11). 5 hand-written Mastodon stories, qwen3 and qwen3.6, N=5. Docs-only Mastodon terms cited: baseline 0 and 0; RAG 5 and 7. Retrieval put 24 CAS variables in context; the model cited 8 (33%). Verdict: clean RAG-wins demonstration. NB section 13 says it is unaffected by the leakage defects.
- Idea 21 extract-then-cite (NB section 12). A second LLM lists tokens from the passages; the generator must cite them. Citation density qwen3 60 to 76%, mistral 52 to 70%. Verdict then: approved. Verdict now (NB section 13): confounded, not citable.
- Study 2 (NB section 14 and 15). Arms A (no docs), B (frozen idea-19 passages), C (B plus extract-then-cite), D (whole corpus). 15 stories (3 projects x 5), 2 models, N=3. The outcome is a fact-sheet identifier count. B minus A is +0.30 to +0.61 (15 of 15 stories positive, pooled p <= 0.0006). C minus B is +0.06 to +0.16, not significant. D minus B: better only on the smallest corpus (bitwarden, about 22 to 28K tokens). It is a test of docs on or off, not of search variants.
- Study 2b (NB section 16). 330 generations; documents switched on and off separately from the "use and cite" instructions. It ran and finished on 16 Nov. The result is not read (the analysis file is not in the notebook). It does not test search variants.

2. WAS THE MEASUREMENT SOUND?

Known faults that apply to all ideas 1 to 20:
- Fault A. Judge. llama3:8b (an 8B model) labelled passage relevance with no human calibration. The 30-pair kappa worksheet was never hand-labelled and covers only the retrieval judge (NB section 10 and section 13). The judge was strict: on mattermost, 49 of 53 passages were partial or relevant, yet top-1 strict was 0 of 8 (NB section 8). So top-1 strict depends on the judge threshold.
- Fault B. Relevance is about the story topic, not about the names the answer needs. The 16NOV analysis shows what matters is needed product names in the passages (87, 46 and 31 of 100 for Mastodon, Keycloak, Bitwarden). The May judge never measured this.
- Fault C. Size. 8 stories for each project, 1 run, no CI and no test between ideas. Differences of 1 to 3 top-1 hits out of 40 (ideas 1, 2, 3, 6, 7, 8, 9) are noise. Phase A lists top-1 of 7 to 8 for those.
- Fault D. Story set. Stories and answer keys were written by an AI from the same docs (16NOV 5.6), so the doc-aligned search is favoured.
- Fault E. Idea 5 and idea 10 are confounded. Idea 5 used the raw story text as its query, not the keyword-expanded query (rag_ablation_study.py lines 285 to 291). Idea 10 also removed the map. So part of idea 5's gain is the "no map" effect. The two were never run together (NB section 6 "Open questions"). Idea 5 had no reranker; idea 4 had no BM25. The "BM25 beats CE" comparison mixes two query changes.
- Fault F. Pre-audit results. Anything before 19 May measured the fallback string, not retrieval (AUD; 1,278 of 1,278 queries). Phase A to D ran after the fix, so they are valid as retrieval measures.
- Fault G. F1 metric (match 0.85, partial 0.70) against a key of 3 to 4 requirements. Close paraphrases (similarity 0.806) count as zero (AUD evidence 2). More retrieved content can mathematically lower F1 (NB section 10, bitwarden/gemma4). The NB itself says F1 measures phrasing. It affects Phase F and the bitwarden re-run. It does not affect the P@k tables of ideas 1 to 20.
- Fault H. Contamination. The base models already know these public docs. Keycloak null, "headroom is zero" (NB section 10). Zero-shot is not "no project knowledge".
- Fault I. Template differences between arms. May's pre-audit arms differed in prompt text (AUD). In section 12 the baseline arm had lost the idea-15 exemplars and the prompts leaked probe identifiers (NB section 13). Study 2 arms B, C, D also got "cite" instructions that arm A did not (NB section 14 addendum, section 16).
- Fault J. Phase D had 3 stories for each project and no metric, only a manual read by Claude (NB "Manual qualitative read"). Weak evidence.
- Fault K. Idea 19's win partly comes from interleaving code lines. 16NOV 2.2 says one-line code hits (46 of 100 passage places, 43 of 100 from test files) are a probable source of wrong statements (11 of 14 reviewed requirements with such a name got U; p = 0.075, not significant). The P@k judge rated them well; the 16 Nov view doubts they help the final text.

Trust, at least in direction:
- Idea 4 (CE rerank): direction likely true. 13 vs 7 top-1 and strict P@k 0.260 vs 0.150; it is also best on bitwarden (3 to 6). Gain is large relative to noise, and rerank is a standard method.
- Idea 5 (BM25 hybrid): direction likely true, size unknown. Fault E. Support from 16NOV 2.1: a word search finds 62 of 90 missed names, and the no-model simulation gives 94 to 99 of 100 names with BM25 plus whole small pages.
- Idea 10 (no keyword map): direction partly true. 14 vs 7. 16NOV 2.1 says the effect is mixed (better for bitwarden without the map, worse for keycloak). Trust "the map is not clearly good". Do not trust "it doubled".
- Idea 20: direction trusted (worst). 5 vs 7 for 40 stories is small but fits the reason given (long TOC, model picks intro sections).
- Ideas 11, 12, 16, 17 (LLM query tricks): trusted as "no clear gain over idea 10". All sit at 10 to 13 top-1 against 14 for plain text. Differences between them are noise.
- Ideas 2, 3, 6, 7, 8, 9: not trustable as ranking. Trust only "no big effect".
- Idea 18/19: trust "code lines help P@k as the judge sees it". Do not trust "code lines help the requirements" (Fault K). Phase E showed idea 18's rescue story was an artefact of near-empty doc corpora.
- Idea 13/14/15: weak. Idea 15's exemplars are in every later arm and the 16NOV view says the examples invent facts and are copied in 15 of 100 requirements (16NOV 2.5). Treat idea 15's "winner" as unproven.
- Idea 21: not citable (NB section 13).
- Phase H: clean. Study 2 B minus A: trustable in direction (15 of 15 stories) but confounded with the "cite" instructions (Study 2b exists to separate them; its result is not in the notebook).

3. LISTED BUT NOT TESTED, OR STOPPED EARLY
- BM25 plus no keyword expansion together: open question in NB section 6, never run. BM25 plus CE rerank together: same, never run. Reason: Phase B to D went on to LLM ideas. Later it was frozen (see next).
- BM25/RRF and the no-map query were never put into the frozen idea-19 retriever. The story narrative is not embedded; only title, criteria and keywords are (NB section 13, "Also recorded"). Reason: "retrieval stays frozen for Study 2". A test pins the old query shape.
- Why idea 10 beat idea 1: keyword dilution or query length? Open (NB section 6). Not run.
- Query keywords from the map are used in the final run: Study 2b notes the keyword order is random between Python starts (16NOV section 6).
- Idea 14 CoT: a fix (cap reasoning, two-step prompt) was named, not tested. Idea 13: schema stability work not done.
- RES levers: Lever 4 (self-critique citation check, Self-RAG/CRAG style) skipped on cost; Lever 5 (drop passages with no project-specific token) skipped as "low impact". Levers 1 to 3 became idea 21.
- Idea 20 fix ("a more constrained TOC") named, not run.
- Bitwarden enrichment ("optional", 17 docs) not done (NB section 8).
- Phase H follow-ups: gemma4 and mistral on the probe; N=10; stories by an independent engineer. Not done; Study 2 later replaced them.
- Judge kappa calibration: never labelled; no human check of retrieval labels.
- Per-project tuning (best idea differs by project, NB section 7): never tested as a real config.
- A reranker other than ms-marco-MiniLM, other embedding models (only all-mpnet-base-v2 ever used), other chunk overlaps, a larger CE candidate pool, different RRF k: never varied. Only one embedding model and one reranker were ever tried; 16NOV advises against a new embedding model.
- Keycloak template cleaning, passage marking and whole-small-page context: not tested in May. 16NOV lists them as new steps.

4. WHAT MAY LEARNED THAT A NEW PLAN SHOULD KEEP
- Threshold: cosine for all-mpnet-base-v2 on sentence-to-paragraph queries tops out at about 0.55 to 0.60. 0.7 gave the fallback string in 100% of queries (AUD "Root cause"). Keep 0.4 (HO "Configuration locks"). 0.3 gave no gain (idea 8). A failed retrieval returns the 41-character fallback string silently; always check for it (CLAUDE.md, AUD). The retriever class default may still be 0.7 per the Nov audit memory; check.
- Reranker: the cross-encoder gave the largest single clean dense-side gain (7 to 13 top-1). It runs over 30 candidates. Keep it; any BM25 test should include it in the same arm.
- Chunker: h3 cap plus front-matter strip is best among levels 2, 3 and 4. Changes are small.
- Query: the keyword map is not clearly good (idea 10). The story sentence is missing from the idea-19 query (NB section 13).
- Word search: BM25 helps because user stories hold exact tokens (OAuth, PKCE, env-var names), which dense models blur (NB section 6 finding 1; supported by 16NOV 2.1).
- LLM query rewriting (HyDE, rewrite, multi-query): no reliable gain, extra cost, noise from sub-queries. Rewrite helped only on bitwarden.
- LLM agents that navigate or iterate (ReAct, TOC nav): no gain or worse. A grep agent only helps when the docs are thin or the answer lives in code.
- Code agent: the repo folder name must match (bitwarden to bitwarden-server), or it fails silently. grep, not rg (rg is a shell function). Code hits are mostly test-file lines (16NOV 2.2). Retrieval of code adds names only 2 or 3 times in total.
- Corpus coverage bounds what search can do. Sparse docs make top-1 meaningless (Phase E). Check corpus size before judging.
- Top-1 strict is brittle; lead with nDCG@5 or, better, "needed names in passages" (16NOV).
- F1 against a 3 to 4 item key rewards phrasing and penalises extra requirements; do not use it to judge search.
- Model-role hygiene: agent, generator and judge from different families; do not run two scripts at once (each wipes data/vectordb).
- Generator behaviour: the base model already covers generic topics; retrieval matters for project-specific names (Phase H: 0 vs 5 to 7 docs-only terms; Study 2 B minus A).
- Utilisation gap: models cited about 33% of the project tokens in context (RES). Study 2 later found extract-then-cite adds little (+0.06 to +0.16, not significant).
- Whole corpus: better than retrieval only when it is small (bitwarden at 22 to 28K tokens); prompt cost 4 to 10x.

5. FIVE LINES
1. Do not re-run these: chunk level 2 or 4, threshold 0.3, top-k 10, front-matter strip, HyDE, LLM rewrite, multi-query, ReAct, TOC navigation. May saw no clear gain, and the differences are noise at 40 stories.
2. Do not use F1, top-1 strict or the llama3:8b relevance label as the main search metric. Use needed names found in passages for each 1,000 tokens, plus a log of scores.
3. Do not treat idea 19's code lines or idea 21 as proven; they are the doubtful part (Fault K, NB section 13).
4. May left open: BM25 plus plain story text plus CE rerank as one arm; the "no map" effect on its own; whole small pages; Keycloak templates; passage marking; per-project settings; a second embedding model or reranker; kappa calibration of any judge.
5. Any new test should use the same fixed reference (old passages, docs folder, repo) and a no-model search test first (16NOV section 5.3 and step 3), since May had 1 run, 8 stories and no test per cell.