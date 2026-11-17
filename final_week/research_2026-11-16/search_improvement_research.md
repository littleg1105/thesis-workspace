# Research on the search step: result

Date: 16 November 2026, 19:48. Status: research only. No part of the tool was changed.

## 1. The answer in short

The present search finds the right sections, but it gives only 5 of them (about 1,500 tokens) to the model. That is the main fault. A stronger embedding model or an AI model inside the search does not repair it.

I measured this with no AI text model, on the 15 stories that have an answer key. The count is: how many of the 167 needed names (configuration names of the answer key, for example `proxy-headers`) stand in the documentation text that the search selects.

- Present tool: 77 of 167.
- With three changes (a budget of 3,000 tokens in place of 5 sections, the other sections of the same page, and a word search next to the search by meaning): 142 of 167.
- The whole documentation folder holds 162 of 167. So 142 is near the upper limit.

This count shows what the model can see. It does not show that the requirements become better. One test with generation must show that, before the new search replaces the old one.

## 2. What was done

1. 30 Sonnet agents worked in three groups. Most of them read the published work on search methods (surveys, deep checks of six methods, checks of the claims). One of them, "the scout", measured our own data.
2. One Opus agent judged all of it and wrote a program of work.
3. I (the main session) checked the main claim of the judge with a measurement of 54 search variants. The script uses the embedder and the reranker of the tool and a word search. It calls no text model.

The measurement gives the same numbers as two earlier, independent counts: the present tool has 26, 29 and 22 names (Mastodon, Keycloak, Bitwarden), as the scout found. The word search with 5 sections has 38 and 45 names (Keycloak, Bitwarden), as a count of this morning found.

## 3. Words used on this page

- **Page:** one documentation file. **Section:** the part of a page below one heading.
- **Token:** a piece of a word. 1,000 tokens are about 750 English words.
- **Search by meaning (dense search):** an embedding model changes the story and each section into numbers and compares them.
- **Word search (BM25):** it compares the exact words. Rare words count more.
- **Reranker:** a second small model. It reads the story together with one section and gives a score.
- **Page fill:** when the search selects a section, it also adds the other sections of the same page, until a limit.
- **Text from other files:** the share of the selected text that comes from files that the answer key does not name. Less is better.

## 4. The measurement

Each row adds one change to the row before it. Mastodon has 26 of 30 names in each row (the other 4 names stand in no documentation file), so only Keycloak and Bitwarden can show a gain.

| Step | Search method | Names found (of 167) | Of 100 | Keycloak (of 66) | Bitwarden (of 71) | Length of the text | Text from other files |
|---|---|---|---|---|---|---|---|
| 0 | Present tool (stored passages) | 77 | 46 | 29 | 22 | 1,500 tokens | 47 of 100 |
| 1 | Clean query, no cut, 5 sections | 87 | 52 | 25 | 36 | 1,500 tokens | 27 of 100 |
| 2 | Step 1, with a budget of 3,000 tokens | 119 | 71 | 43 | 50 | 3,000 tokens | 43 of 100 |
| 3 | Step 2, with page fill | 133 | 80 | 52 | 55 | 3,000 tokens | 38 of 100 |
| 4 | Step 3, with word search merged in | 142 | 85 | 52 | 64 | 3,000 tokens | 35 of 100 |
|   | Step 4 with 4,500 tokens | 146 | 87 | 56 | 64 | 4,500 tokens | 52 of 100 |
|   | Word search only, no reranker, page fill, 3,000 tokens | 147 | 88 | 58 | 63 | 3,000 tokens | 29 of 100 |
|   | Upper limit: the whole folder | 162 | 97 | 65 | 71 | 21,000 to 124,000 tokens | |

What the rows show:

- **The budget is the largest step** (87 to 119). The 30 candidates of the present search by meaning already hold 128 names. After the cut and the selection of 5 sections, 77 to 85 names are left.
- **Page fill is the second step** (119 to 133). The scout found the cause: of the 90 names that the present tool misses, 56 stand on a page that the search already used, in another section. Page fill also uses fewer pages (2.5 against 4.7), so less text comes from other files.
- **Word search is the third step** (133 to 142). The gain is in Bitwarden (55 to 64).
- **3,000 tokens are sufficient.** 4,500 tokens add 4 names, and the text from other files grows from about 1,050 to about 2,350 tokens.
- **The clean query alone gives no gain in total** (85 to 87 when the present method is made again with a fixed word order). Bitwarden gains 12 names and Keycloak loses 10. It stays in the plan for another reason: the old query adds words for a password manager to each product, and the order of these words changes from run to run.

The story that failed in the hold-out check (KC-S2-004, the truststore story) shows why the reranker needs a test:

- Present tool: 3 of its 16 names. 87 of 100 tokens come from other files (for example pages about the SAML adapter).
- Step 4 (with the reranker): 11 of 16 names. 64 of 100 tokens come from other files, because the reranker puts two adapter pages first.
- The same merged list with no reranker: 16 of 16 names. Word search only, with no reranker: 16 of 16 names, and 12 of 100 tokens come from other files.

Full table (54 variants, each story): [arms_no_model.md](search_research/arms_no_model.md).

## 5. The faults of the present search, with numbers

1. **It gives only 5 sections to the model.** See the table.
2. **It does not use the page.** 56 of the 90 missed names are on a page that the search already used. 29 are on a page that it did not use. 5 are in no file.
3. **The query.** The story sentence is not in it. A fixed word list made for Bitwarden is added to each product. The order of these words is random, so the same story can get different passages in two runs. The stored run has 77 names. The same method, made again with a fixed word order, has 85. A second cause of this difference is the merge with the code hits, which drops the fifth documentation passage in some stories.
4. **The cut at 0.4 runs before the reranker.** In 5 of the 15 stories it removed 11 to 28 of the 30 candidates before the reranker saw them. With the clean query it removes still more (13 to 26 of 30 in 7 stories), so it must go together with the query change.
5. **The reranker gives no clear gain.** With 5 sections, the merged list holds 104 names without the reranker and 91 with it. With 3,000 tokens and page fill, it is 135 without and 142 with. In the truststore story the reranker puts the adapter pages first.
6. **Small faults.** The number "Relevance" in the prompt is not the score of the reranker. Code hits show a fixed 0.55. The embedder reads only the first 384 word pieces of a section, but this hides only 2 of 162 names.

## 6. Proposed order of work

One thing at a time. Each step has a test before the next step starts.

**Step 1. Build the new search as one new retriever (about half a day, with its tests).**
Clean query (title, story sentence, criteria). No cut before the reranker. Search by meaning (30 candidates) and word search (30 candidates), merged by rank position. Page fill to 3,000 tokens, at most 2,000 tokens for each page. Each section stays one numbered passage. No "Relevance" number. Each part has a switch, so that each part can be measured alone.
It goes into `scripts/tuning_lib/`. Nothing in `src/` changes. It keeps the embeddings in memory, so it does not touch the vector store.
Test: the count of this page becomes a fixed test with no AI model. It must give the numbers of section 4 again.

**Step 2. Reranker test, with no generation (2 to 3 hours).**
Compare on the same candidates: no reranker, the present reranker (MiniLM), and one or two newer rerankers (bge-reranker-v2-m3, Qwen3-Reranker-0.6B). Count the names and the text from other files. Keep a reranker only if it gives the same names with less text from other files. This is the one place where a stronger model can help.

**Step 3. One test with generation on the 15 stories (hosted models).**
Old passages against new passages, with the same prompt (the best version of today) and the same two models. Sonnet judges give the labels (specific and supported, generic, wrong), and Opus decides the disputed ones. The rule for "better" is written in the analysis lock before the run. The code hits stay as they are, so that only one thing changes.

**Step 4. One check on the unused products (Mattermost and GitLab, 8 stories each).**
The same comparison, one time, with the configuration frozen before the run. This number is the one that the thesis can use. The old-search side for Mattermost exists already (the test of today).

Later, and only if step 3 shows a gap: repair of the code search, clean-up of the Keycloak templates, records for the Keycloak options.

## 7. Stronger methods that the research examined

| Method | Verdict | Reason from our data |
|---|---|---|
| Newer embedding model (Qwen3-Embedding, EmbeddingGemma, bge-m3) | Not now | The candidate list (search by meaning 30 + word search 30) already holds 154 of the 162 names. The embedder is not the limit. |
| Newer reranker | Test in step 2 | The present reranker gives no clear gain. The published numbers come only from the makers of the models. |
| AI model inside the search (invented answer as query, rewritten query, many queries, agent loops, model selects pages) | No | Tested here in May (ideas 11, 12, 16, 17, 20): no gain. The candidates are already found. Each adds AI calls and run-to-run change. |
| AI-written context line for each section | No | 900 or more model calls for the index, and a risk of invented text in it. An independent study (2026) found equal answer quality with a plain heading path, which the tool already adds. |
| Knowledge graph, tree of summaries (GraphRAG, RAPTOR) | No | Made for questions that join many documents. Our fault is the size of the selection. |
| Search for exact names from the story | No | Only 7 of the 167 needed names stand in the story text, all of them in Mastodon. |
| Compression of the passages by a model | No | It can remove the sentence that holds a default value. |
| Keycloak option records, template clean-up | Later | 65 of the 66 Keycloak names are already in the documentation. |
| Repair of the code search | Later, your decision | Code hits bring back 1 to 2 of the 90 missed names. 43 of 100 code lines come from test files. |

## 8. Where my final call differs from the Opus judge

The Opus judge and I agree on the main point (budget and page fill first) and on the list of methods that are not to be built. I differ in four places, each because of the measurement:

1. **Budget.** Opus proposed 4,500 tokens. The count shows 3,000 tokens hold almost the same names (142 against 146), with less than half of the text from other files.
2. **Word search.** Opus put it after page fill, as a separate later step. Both help, on different products, and both belong to the same retriever. I put them in one build, each with a switch.
3. **Reranker.** Opus kept the present reranker and allowed a test of a newer one only behind a condition. The count shows that the present reranker is not clearly useful, so "no reranker" must be one arm of the test.
4. **Check on unused stories.** Opus asked for new name keys for the GitLab stories. The May answer keys of GitLab and Mattermost hold too few names for a count (1 to 5 code-like words for each story). A comparison with generation and judges needs no new keys, and it measures what the thesis claims.

## 9. Limits of this result

- The 15 stories were used many times. Their answer keys were written from the same pages, and the stories were written from the documentation. So the word search looks better here than it will with stories from a product owner. For that reason I do not propose "word search only", although it has the highest count.
- I looked at 54 variants. A difference of fewer than about 5 names between two good variants has no meaning.
- More names in the text do not prove better requirements. In the prompt work, the best prompt removed wrong requirements but did not add supported ones.
- More text can bring more wrong statements. The prompt was tuned with 5 documentation passages. The new search gives about 15 shorter ones.
- Two stories stay weak: BW-S2-004 (5 of 10 names in each variant) and KC-S2-005 (page fill finds 14 of 19, plain sections 17).
- The code search was not part of this measurement.

## 10. Protection against a result that is too good

- The choice of the configuration follows fixed rules (library defaults, no weight tuned on the stories), not the highest count.
- The configuration is frozen with a dated line in the analysis lock before step 3 and before step 4.
- The thesis uses the number of step 4 (unused products), not the number of the 15 stories. Both are reported side by side.
- Each variant that was tried is reported, also the ones that failed.

## 11. Locked values that change

Each change needs an entry in the lab notebook and a line in the analysis lock.

| Value | Now | Proposed |
|---|---|---|
| Cut at similarity 0.4 | Before the reranker | Removed. The warning for an empty result stays. |
| Size of the selection | 5 sections | 3,000 tokens, filled page by page |
| Candidates | 30 from search by meaning | 30 from search by meaning and 30 from word search, merged |
| Reranker | MiniLM | Open until step 2 |
| Embedding model | all-mpnet-base-v2 | No change |
| Thresholds of the F1 match | 0.85 and 0.70 | No change |

## 12. Your decisions

1. **Do I build step 1?** Yes: I build the retriever with its switches and the fixed test, and I report before step 2. No: tell me what you want changed first.
2. **Do I commit the research files?** They are in `final_week/research_2026-11-16/` and are not committed.

Two questions can wait until step 3 gives numbers: what to do with the code hits, and if the new search becomes a new study next to Study 2 or replaces its search.

## 13. Files

All below `final_week/research_2026-11-16/search_research/`:

- `arms_no_model.md`, `arms_no_model.json`: the measurement of section 4. Script: `search_arms.py`.
- `judge_opus.json`: the program of the Opus judge.
- `scout_local_facts.md`: the counts of the scout (where the names are, why they were missed). Script: `scout_measure_search.py`.
- `ground_present_search.md`: the present search, read from the code.
- `ground_may_experiments.md`: what May already tested.
- `digest_a.md`, `digest_b.md`, `digest_c.md`: the surveys and deep checks of the Sonnet agents, with their sources.
