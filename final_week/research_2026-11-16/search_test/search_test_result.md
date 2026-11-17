# Search test of 16 November 2026: result

*Written at 23:01 on 16 November 2026 (it replaces the version of 21:55). All numbers come from the files in section 9. The rules for each run were written into `thesis/analysis_lock.md` and committed before that run started.*

## 1. Answer in short

- On 38 stories that the search work did not use, the new search moves about 10 of 100 requirements from "general advice" to "correct and uses real facts of the product".
- The gain is modest: about 8 points of the score, with a noise of about 5 points.
- The gain shows on the older stories of Keycloak, Bitwarden and Mastodon. It does not show on Mattermost and GitLab, the two products that the search work never touched.
- The new search also writes a few more wrong requirements: 3 to 4 of 100 against 2.
- The word search and the search with embeddings + words give the same result. The word search is simpler: it needs no embedding model and no reranker.
- The large gain on the 15 stories that the search was built with (about 75 to 93 of 100) is not the size of the effect. The thesis must use the numbers of section 4.

## 2. What was compared

The prompt is the same in each case (`v3_pn_render_fact_hits`). Only the documentation passages in the prompt change.

| Name in this page | What the tool gives to the AI model | Name in the lab |
|---|---|---|
| Old search | The 5 best small sections, found by meaning (embeddings). For the checks of section 4: the passages that the May runs stored. | `v3_pn_render_fact_hits` |
| Word search | About 3,000 tokens of whole pages, found by the words of the story (BM25) | `s1_word_3000` |
| Embeddings + words | About 3,000 tokens of whole pages, found by meaning and by words, then sorted by the reranker | `s1_both_3000` |

Each requirement gets one label: **S** (it uses a real fact of the product, and the documentation confirms it), **G** (general advice), **U** (it says something about the product that is wrong or not confirmed). The score of a story is the S share minus the U share.

## 3. Run 1: the 15 stories that the search was built with (Keycloak, Bitwarden, Mastodon)

Run `s1b_search`: 360 answers, 0 failed, 1.07 dollars.

| Search | Sonnet agents, sample of 714 from all 15 stories: S, G, U of 100 | Main session, all 965 requirements of 8 stories: S, G, U of 100 |
|---|---|---|
| Old search | 77, 16, 7 | 71, 24, 5 |
| Word search | 93, 3, 3 | 93, 2, 5 |
| Embeddings + words | 88, 5, 7 | 86, 6, 8 |

This run shows that the design works on the stories that it was made with. It does not show the size of the gain on other stories.

## 4. The checks on 38 stories that the search work did not use

Five runs, 684 answers, 0 failed, 1.74 dollars. For each run: two Sonnet judges for each sampled requirement (6 for each story, search and AI model; 1,368 in total), one Opus judge where the two did not agree, and the main session read those cases and each U label with the search hidden.

| Group | Stories | Old search: S, G, U of 100 | Word search | Embeddings + words | Word search minus old (points) | Embeddings + words minus old |
|---|---|---|---|---|---|---|
| Mattermost | 8 | 73, 22, 5 | 81, 16, 3 | 79, 18, 3 | +10.4 (noise 9.8) | +8.3 (8.9) |
| GitLab | 7 | 77, 21, 1 | 80, 17, 4 | 75, 19, 6 | 0.0 (12.9) | -7.1 (12.1) |
| **Both products that the search work never used** | **15** | **75, 22, 3** | **81, 16, 3** | **77, 18, 4** | **+5.6 (7.8)** | **+1.1 (7.4)** |
| Keycloak, older stories | 8 | 54, 45, 1 | 72, 22, 6 | 75, 23, 2 | +12.5 (9.3) | +19.8 (9.8) |
| Bitwarden, older stories | 8 | 56, 43, 1 | 65, 31, 4 | 57, 43, 0 | +5.2 (7.0) | +2.1 (4.4) |
| Mastodon, older stories | 7 | 73, 27, 0 | 85, 15, 0 | 89, 7, 4 | +11.9 (15.2) | +13.1 (13.8) |
| **Older stories of the three products** | **23** | **61, 39, 1** | **73, 23, 4** | **73, 25, 2** | **+9.8 (5.9)** | **+11.6 (5.6)** |
| **All** | **38** | **66, 32, 2** | **76, 20, 4** | **75, 22, 3** | **+8.1 (4.7)** | **+7.5 (4.5)** |

"Noise" is the standard error of the mean story difference. Two stories were left out because the old search gave them no documentation at all in May (GL-US-007 and MT-US-004). That works in favour of the old search.

For each answer, all 38 stories:

| Search | Requirements | Of these S | G | U | Real product names (script count, no judge) | Prompt tokens |
|---|---|---|---|---|---|---|
| Old search | 4.1 | 2.7 | 1.3 | 0.08 | 1.1 | 2,850 |
| Word search | 4.5 | 3.4 | 0.9 | 0.19 | 2.6 | 5,290 |
| Embeddings + words | 4.5 | 3.4 | 0.95 | 0.16 | 2.0 | 5,260 |

## 5. What the numbers mean

- **The rule fixed before the runs** (gain above zero by more than 1.0 standard error, no more than 3 points more U, no more failed answers), on the 15 stories of the two products that the search work never used: the gain is **not shown** (+5.6 with noise 7.8, and +1.1 with noise 7.4). This is the main reading that was written down before the GitLab run.
- **On the 23 older stories** of Keycloak, Bitwarden and Mastodon the gain is shown (+9.8 and +11.6, noise about 5.8). The lab never used these stories, but the search was designed with the documentation of these three products. So this group is a weaker check.
- **All 38 stories together:** about +8 points with a noise of about 4.6. In words: the new search is better in 18 to 21 stories, equal in 4 to 6, and worse in 13 to 14.
- **Where the gain comes from:** less general advice (32 to about 21 of 100). The old search often gave pages that did not fit the story, and then the AI model wrote general requirements.
- **The price:** a few more wrong requirements (2 against 3 to 4 of 100). With more product text in the prompt, the AI model names more product parts, and some of the names or details are wrong.
- **Word search against embeddings + words:** no difference (+0.7, noise 3.7). The word search puts more real product names into the answers (2.6 against 2.0 for each answer).
- **The labels of the main session change little.** With the labels of the judges only, the differences for the 38 stories are +8.3 and +5.9.

## 6. The size of the passage text

The author asked if the prompt is needlessly large. The check is in `record/size_check/size_check_result.md`: the AI models mark about half of the 3,000 tokens as "does not fit the story" and do not use that half; 4,500 tokens add nothing; a limit below 3,000 was never tested with the AI models. The author's decision at about 22:15: "3000 is fine".

## 7. Limits

- The checks have no answer key. A judge checks each statement by a search in the documentation and the code of the product.
- The old search of the checks is the stored result of May (one run for each model family). The new search ran now, on the same documentation folders.
- 6 requirements for each story, search and model were judged, not each requirement.
- GitLab documentation holds layout markers (`{{< details >}}`) that the lab does not clean. They are in the new passages and not in the old ones.
- The search was not changed after any of these runs, and it must not be tuned on these 38 stories. A weak point that the runs show (a story says "OIDC", the page says "OpenID Connect") is a point for later work on new stories.

## 8. The decision on the search, and the test of four models (added at 23:44)

**Decision of the author (about 23:05):** the word search goes into the tool. Reason: the same result as embeddings + words, and simpler.

**The model test.** The same 38 stories, the word search, 3 answers for each story and model. Qwen and Gemma: the answers of the checks of section 4. Two more models of the same size class ran on OpenRouter: Mistral Small 3.2 (24B) and NVIDIA Nemotron 3 Nano (30B); 228 answers, 0 failed, 0.13 dollars. Meta Muse Glimmer (30B) could not run: its provider cannot switch reasoning off.

| For each answer | Qwen 3.8 (27B) | Gemma 4 (26B) | Mistral Small 3.2 (24B) | Nemotron 3 Nano (30B) |
|---|---|---|---|---|
| Requirements | 5.5 | 3.5 | 5.0 | 3.9 |
| Correct and specific (S) | 4.2 | 2.7 | 2.8 | 2.5 |
| General advice (G) | 0.9 | 0.8 | 1.9 | 0.5 |
| Wrong (U) | 0.36 | 0.02 | 0.31 | 0.93 |
| S, G, U of 100 requirements | 76, 17, 7 | 76, 24, 0.4 | 57, 37, 6 | 63, 13, 24 |
| Seconds for one answer (hosted) | 56 | 11 | 21 | 12 |

- Gemma has the fewest wrong requirements (1 of 228). Qwen has the most correct requirements for each answer.
- Mistral Small writes much general advice. Nemotron writes many wrong requirements (24 of 100).
- Each new model is lower than Qwen and Gemma on the score (S share minus U share) by 19 to 36 points, with a noise of 5 to 9 points.
- About half of the wrong requirements of the two new models are invented citations: the requirement says "the documentation states ..." and the documentation does not state it.
- A product name does not make a requirement correct: of 191 judged requirements that hold a real product name, 15 are wrong (8 of 100).
- Limits: the prompt was tuned with Qwen and Gemma only; each new model ran on one hosted provider with 8-bit weights; no local run.

## 9. Files

- Rules and results, each committed: `thesis/analysis_lock.md`, section 12 (commits `e21ccb2` to `b20199f`).
- Run folders: `coded_project/real_test_cases/tuning/` with `s1b_search`, `x2_mattermost_search`, `x3_gitlab_search`, `x4_keycloak_older`, `x5_bitwarden_older`, `x6_mastodon_older` (answers, manifest, `judging/j1/scores.md`).
- Stored passages of the new search: `coded_project/real_test_cases/tuning/_search/`. Stored passages of the old search for the checks: `tuning/_xproject/`.
- Code: `coded_project/secreqgen/scripts/tuning_lib/search.py`, `scripts/search_freeze.py`, `scripts/xproject_search_freeze.py`, `scripts/xproject_run.py`.
- Reading of the main session for run 1: `final_week/research_2026-11-16/search_test/manual_read/`.
- Scripts, judge labels, journals, logs, and the reviews of the open cases: `final_week/research_2026-11-16/search_test/record/`.
- The research before the test: `final_week/research_2026-11-16/search_improvement_research.md`.
