# Lab run r4_screen

State: complete. Generated: 2026-11-16T15:48:07Z.

- models: qwen3.8:27b, gemma4:26b
- stories: BW-S2-001, BW-S2-002, BW-S2-005, KC-S2-001, KC-S2-002, KC-S2-003, KC-S2-005, MT-ADV-002, MT-ADV-003, MT-ADV-004
- repeats: 3
- qwen3.8:27b: providers seen ['DeepInfra']
- gemma4:26b: providers seen ['Parasail']

## Versions

| version | parent | description | passage changes |
|---|---|---|---|
| v2_passage_notes | v0_old | The short frame plus the design 'passage notes first': one note for each passage (what it is about; fits the story yes, partly or no); requirements use only passages that fit. | drop_code_hits |
| v3_pn_render | v2_passage_notes | The version v2_passage_notes with one change of the passage block: template markup of the documentation is written as the plain text of the published page. | drop_code_hits, render_markup |
| v3_pn_render_fact | v2_passage_notes | v3_pn_render plus one sentence in the task: when a requirement uses a passage that fits, its rationale states what the passage says, as a fact, with the passage number. | drop_code_hits, render_markup |
| v3_pn_render_hits | v2_passage_notes | v3_pn_render, but a code-search hit stays when its search name is a literal name of the user story and its file is not a test file; it is shown with three lines before and after. One rule about source code in the system prompt. | story_name_hits, render_markup |
| v3_pn_render_fact_hits | v2_passage_notes | v3_pn_render with both changes: the sentence about the documented fact in the rationale, and the code-search hits for a name of the user story with their neighbour lines. | story_name_hits, render_markup |

## Cells

| version | model | good of planned | failed attempt lines | failed share % | requirements per answer | name use % | outside share % | outside in v0_old code hits % | outside in no given text % | all-inside share % | cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|
| v2_passage_notes | qwen3.8:27b | 30 of 30 | 0 (final failed: 0) | 0.00 | 4.50 | 46.50 | 11.11 | 0.00 | 11.11 | 62.11 | 0.0967 |
| v2_passage_notes | gemma4:26b | 30 of 30 | 0 (final failed: 0) | 0.00 | 3.07 | 36.06 | 0.00 | 0.00 | 0.00 | 60.89 | 0.0207 |
| v3_pn_render | qwen3.8:27b | 30 of 30 | 0 (final failed: 0) | 0.00 | 4.77 | 46.00 | 15.09 | 0.00 | 15.09 | 57.34 | 0.0979 |
| v3_pn_render | gemma4:26b | 30 of 30 | 0 (final failed: 0) | 0.00 | 3.03 | 37.06 | 6.67 | 0.00 | 6.67 | 61.00 | 0.0202 |
| v3_pn_render_fact | qwen3.8:27b | 30 of 30 | 0 (final failed: 0) | 0.00 | 4.77 | 45.08 | 24.98 | 0.00 | 24.98 | 55.15 | 0.1064 |
| v3_pn_render_fact | gemma4:26b | 30 of 30 | 0 (final failed: 0) | 0.00 | 3.53 | 37.72 | 4.00 | 0.00 | 4.00 | 65.94 | 0.0236 |
| v3_pn_render_hits | qwen3.8:27b | 30 of 30 | 0 (final failed: 0) | 0.00 | 4.70 | 49.11 | 21.33 | 4.00 | 17.33 | 48.94 | 0.0983 |
| v3_pn_render_hits | gemma4:26b | 30 of 30 | 0 (final failed: 0) | 0.00 | 3.17 | 31.78 | 14.83 | 6.67 | 8.17 | 52.67 | 0.0229 |
| v3_pn_render_fact_hits | qwen3.8:27b | 30 of 30 | 0 (final failed: 0) | 0.00 | 4.73 | 46.44 | 37.67 | 4.72 | 32.94 | 43.08 | 0.1054 |
| v3_pn_render_fact_hits | gemma4:26b | 30 of 30 | 0 (final failed: 0) | 0.00 | 3.33 | 37.61 | 12.89 | 6.67 | 6.22 | 54.39 | 0.0241 |

## Requirements with an attributable name, for each story

| story | v2_passage_notes qwen3.8:27b | v2_passage_notes gemma4:26b | v3_pn_render qwen3.8:27b | v3_pn_render gemma4:26b | v3_pn_render_fact qwen3.8:27b | v3_pn_render_fact gemma4:26b | v3_pn_render_hits qwen3.8:27b | v3_pn_render_hits gemma4:26b | v3_pn_render_fact_hits qwen3.8:27b | v3_pn_render_fact_hits gemma4:26b |
|---|---|---|---|---|---|---|---|---|---|---|
| BW-S2-001 | 1.33 | 1.00 | 2.00 | 1.00 | 2.67 | 1.00 | 1.67 | 1.00 | 2.33 | 1.00 |
| BW-S2-002 | 3.00 | 1.00 | 3.67 | 1.00 | 4.33 | 1.00 | 3.33 | 0.67 | 3.67 | 1.00 |
| BW-S2-005 | 1.33 | 1.00 | 1.00 | 1.00 | 2.33 | 1.00 | 2.33 | 1.00 | 2.33 | 1.00 |
| KC-S2-001 | 2.33 | 2.00 | 2.67 | 2.00 | 3.00 | 2.33 | 2.67 | 0.67 | 3.00 | 2.00 |
| KC-S2-002 | 3.33 | 1.00 | 4.33 | 2.00 | 3.00 | 2.00 | 3.67 | 1.00 | 4.00 | 2.67 |
| KC-S2-003 | 3.33 | 2.33 | 3.67 | 1.00 | 3.00 | 2.67 | 3.33 | 1.67 | 2.00 | 1.33 |
| KC-S2-005 | 5.00 | 2.67 | 5.00 | 2.67 | 3.33 | 2.67 | 4.67 | 3.00 | 4.33 | 2.33 |
| MT-ADV-002 | 1.00 | 0.00 | 0.33 | 0.00 | 0.00 | 0.00 | 0.67 | 0.00 | 0.00 | 0.00 |
| MT-ADV-003 | 1.33 | 1.00 | 1.67 | 1.00 | 1.00 | 1.00 | 1.33 | 1.00 | 1.00 | 1.67 |
| MT-ADV-004 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

## Identifiers that the prompt of a version gives differently from v0_old

| version | story | model | identifier | direction |
|---|---|---|---|---|
| v2_passage_notes | KC-S2-005 | gemma4:26b | strict | v0_old gives it, this version does not |
| v2_passage_notes | KC-S2-005 | qwen3.8:27b | strict | v0_old gives it, this version does not |
| v3_pn_render | KC-S2-005 | gemma4:26b | strict | v0_old gives it, this version does not |
| v3_pn_render | KC-S2-005 | qwen3.8:27b | strict | v0_old gives it, this version does not |
| v3_pn_render_fact | KC-S2-005 | gemma4:26b | strict | v0_old gives it, this version does not |
| v3_pn_render_fact | KC-S2-005 | qwen3.8:27b | strict | v0_old gives it, this version does not |
| v3_pn_render_fact_hits | KC-S2-005 | gemma4:26b | strict | v0_old gives it, this version does not |
| v3_pn_render_fact_hits | KC-S2-005 | qwen3.8:27b | strict | v0_old gives it, this version does not |
| v3_pn_render_hits | KC-S2-005 | gemma4:26b | strict | v0_old gives it, this version does not |
| v3_pn_render_hits | KC-S2-005 | qwen3.8:27b | strict | v0_old gives it, this version does not |

The name measure uses the given set of v0_old for every version, so an identifier that v0_old gives in its examples is never counted as name use.

## Counts

| item | value |
|---|---|
| records (attempt lines) | 300 |
| failed attempt lines | 0 |
| parse retries | 0 |
| transport failed lines | 0 |
| transport retries made by the client | 0 |
| prompt tokens | 958353 |
| completion tokens | 385485 |
| cost (USD) | 0.6161292849999999 |

## Notes

- Script measures only. They show where names come from. They do not show whether a requirement is right. The judges do that.
- One fixed reference for every version: the documentation passages of the v0_old block, the story and the system text.
- Names from the code-search hits of the v0_old block count as outside. A version that drops or changes the hits changes the outside share by construction. So outside_share is split: outside_code_share (all outside names are in the v0_old code hits) and outside_none_share (an outside name is in no given text). Both texts are the same for every version.
- failed_share is the share of final failed generations (all attempts used) for each story and model. A failed generation has no requirement, so every other measure leaves it out. Read failed_share beside them.
- The standard error is over stories, not over requirements.
- No sentence in this file says that a version is better.
- The name measure uses the given set of v0_old for every version, so an identifier that v0_old gives in its examples is never counted as name use.
- No baseline in this run: there is no comparison.
