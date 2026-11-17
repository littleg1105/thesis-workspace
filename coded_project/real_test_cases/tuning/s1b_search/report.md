# Lab run s1b_search

State: complete. Generated: 2026-11-16T18:52:14Z.

- models: qwen3.8:27b, gemma4:26b
- stories: BW-S2-001, BW-S2-002, BW-S2-003, BW-S2-004, BW-S2-005, KC-S2-001, KC-S2-002, KC-S2-003, KC-S2-004, KC-S2-005, MT-ADV-001, MT-ADV-002, MT-ADV-003, MT-ADV-004, MT-ADV-005
- repeats: 3
- qwen3.8:27b: providers seen ['DeepInfra']
- gemma4:26b: providers seen ['Parasail']
- HOLD-OUT STORIES USED: BW-S2-003, BW-S2-004, KC-S2-004, MT-ADV-001, MT-ADV-005

## Versions

| version | parent | description | passage changes |
|---|---|---|---|
| v3_pn_render_fact_hits | v2_passage_notes | v3_pn_render with both changes: the sentence about the documented fact in the rationale, and the code-search hits for a name of the user story with their neighbour lines. | story_name_hits, render_markup |
| s1_word_3000 | v3_pn_render_fact_hits | The best prompt with a new search: word search only, no reranker, page fill to 3,000 tokens. | search_word_3000, story_name_hits, render_markup, drop_empty |
| s1_both_3000 | v3_pn_render_fact_hits | The best prompt with a new search: search by meaning and word search merged, reranker, page fill to 3,000 tokens. | search_both_3000, story_name_hits, render_markup, drop_empty |
| s1_both_4500 | v3_pn_render_fact_hits | The best prompt with a new search: search by meaning and word search merged, reranker, page fill to 4,500 tokens. | search_both_4500, story_name_hits, render_markup, drop_empty |

## Cells

| version | model | good of planned | failed attempt lines | failed share % | requirements per answer | name use % | outside share % | outside in v0_old code hits % | outside in no given text % | all-inside share % | cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|
| v3_pn_render_fact_hits | qwen3.8:27b | 45 of 45 | 0 (final failed: 0) | 0.00 | 4.84 | 40.37 | 26.28 | 4.44 | 21.84 | 45.78 | 0.1587 |
| v3_pn_render_fact_hits | gemma4:26b | 45 of 45 | 0 (final failed: 0) | 0.00 | 3.31 | 35.52 | 11.11 | 5.56 | 5.56 | 57.48 | 0.0355 |
| s1_word_3000 | qwen3.8:27b | 45 of 45 | 0 (final failed: 0) | 0.00 | 5.22 | 56.42 | 54.53 | 3.59 | 50.94 | 30.70 | 0.2126 |
| s1_word_3000 | gemma4:26b | 45 of 45 | 0 (final failed: 0) | 0.00 | 3.64 | 52.44 | 41.04 | 4.44 | 36.59 | 41.59 | 0.0580 |
| s1_both_3000 | qwen3.8:27b | 45 of 45 | 0 (final failed: 0) | 0.00 | 5.60 | 59.51 | 57.29 | 3.52 | 53.77 | 27.13 | 0.2223 |
| s1_both_3000 | gemma4:26b | 45 of 45 | 0 (final failed: 0) | 0.00 | 3.73 | 49.56 | 38.78 | 8.52 | 30.26 | 38.67 | 0.0586 |
| s1_both_4500 | qwen3.8:27b | 45 of 45 | 0 (final failed: 0) | 0.00 | 5.58 | 59.67 | 58.40 | 4.67 | 53.73 | 26.97 | 0.2528 |
| s1_both_4500 | gemma4:26b | 45 of 45 | 0 (final failed: 0) | 0.00 | 3.87 | 53.81 | 32.26 | 2.59 | 29.67 | 41.37 | 0.0760 |

## Requirements with an attributable name, for each story

| story | v3_pn_render_fact_hits qwen3.8:27b | v3_pn_render_fact_hits gemma4:26b | s1_word_3000 qwen3.8:27b | s1_word_3000 gemma4:26b | s1_both_3000 qwen3.8:27b | s1_both_3000 gemma4:26b | s1_both_4500 qwen3.8:27b | s1_both_4500 gemma4:26b |
|---|---|---|---|---|---|---|---|---|
| BW-S2-001 | 2.00 | 1.00 | 5.33 | 4.67 | 5.33 | 4.00 | 5.67 | 4.00 |
| BW-S2-002 | 4.00 | 1.00 | 4.33 | 2.00 | 6.67 | 1.33 | 5.67 | 2.00 |
| BW-S2-003 | 3.33 | 2.00 | 4.33 | 2.33 | 4.00 | 2.00 | 4.00 | 2.33 |
| BW-S2-004 | 0.00 | 1.00 | 1.00 | 0.00 | 1.33 | 0.33 | 1.67 | 0.33 |
| BW-S2-005 | 1.33 | 1.00 | 3.67 | 2.00 | 4.33 | 3.00 | 4.00 | 2.67 |
| KC-S2-001 | 2.33 | 2.00 | 3.33 | 3.00 | 4.00 | 3.00 | 4.67 | 3.67 |
| KC-S2-002 | 3.33 | 2.33 | 4.33 | 3.00 | 5.00 | 3.00 | 5.67 | 3.00 |
| KC-S2-003 | 4.67 | 2.00 | 4.00 | 3.00 | 5.33 | 3.67 | 5.00 | 4.00 |
| KC-S2-004 | 1.00 | 1.00 | 6.33 | 4.00 | 5.67 | 2.00 | 6.00 | 4.00 |
| KC-S2-005 | 3.67 | 2.33 | 4.33 | 3.00 | 4.67 | 3.00 | 4.00 | 3.00 |
| MT-ADV-001 | 3.00 | 1.00 | 3.33 | 1.33 | 3.33 | 1.00 | 3.67 | 1.33 |
| MT-ADV-002 | 0.00 | 0.00 | 0.33 | 0.00 | 0.67 | 0.00 | 0.33 | 0.00 |
| MT-ADV-003 | 1.00 | 1.00 | 2.00 | 1.33 | 1.33 | 1.67 | 1.67 | 2.00 |
| MT-ADV-004 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| MT-ADV-005 | 1.00 | 0.00 | 0.00 | 0.00 | 0.67 | 0.33 | 1.00 | 0.33 |

## Identifiers that the prompt of a version gives differently from v0_old

| version | story | model | identifier | direction |
|---|---|---|---|---|
| s1_both_3000 | KC-S2-005 | gemma4:26b | strict | v0_old gives it, this version does not |
| s1_both_3000 | KC-S2-005 | qwen3.8:27b | strict | v0_old gives it, this version does not |
| s1_both_4500 | KC-S2-005 | gemma4:26b | strict | v0_old gives it, this version does not |
| s1_both_4500 | KC-S2-005 | qwen3.8:27b | strict | v0_old gives it, this version does not |
| s1_word_3000 | KC-S2-005 | gemma4:26b | strict | v0_old gives it, this version does not |
| s1_word_3000 | KC-S2-005 | qwen3.8:27b | strict | v0_old gives it, this version does not |
| v3_pn_render_fact_hits | KC-S2-005 | gemma4:26b | strict | v0_old gives it, this version does not |
| v3_pn_render_fact_hits | KC-S2-005 | qwen3.8:27b | strict | v0_old gives it, this version does not |

The name measure uses the given set of v0_old for every version, so an identifier that v0_old gives in its examples is never counted as name use.

## Counts

| item | value |
|---|---|
| records (attempt lines) | 360 |
| failed attempt lines | 0 |
| parse retries | 0 |
| transport failed lines | 0 |
| transport retries made by the client | 0 |
| prompt tokens | 1953108 |
| completion tokens | 675603 |
| cost (USD) | 1.0745516599999998 |

## Notes

- Script measures only. They show where names come from. They do not show whether a requirement is right. The judges do that.
- One fixed reference for every version: the documentation passages of the v0_old block, the story and the system text.
- Names from the code-search hits of the v0_old block count as outside. A version that drops or changes the hits changes the outside share by construction. So outside_share is split: outside_code_share (all outside names are in the v0_old code hits) and outside_none_share (an outside name is in no given text). Both texts are the same for every version.
- failed_share is the share of final failed generations (all attempts used) for each story and model. A failed generation has no requirement, so every other measure leaves it out. Read failed_share beside them.
- The standard error is over stories, not over requirements.
- No sentence in this file says that a version is better.
- The name measure uses the given set of v0_old for every version, so an identifier that v0_old gives in its examples is never counted as name use.
- No baseline in this run: there is no comparison.
