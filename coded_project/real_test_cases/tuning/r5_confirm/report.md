# Lab run r5_confirm

State: complete. Generated: 2026-11-16T16:08:19Z.

- models: qwen3.8:27b, gemma4:26b
- stories: BW-S2-001, BW-S2-002, BW-S2-005, KC-S2-001, KC-S2-002, KC-S2-003, KC-S2-005, MT-ADV-002, MT-ADV-003, MT-ADV-004
- repeats: 5
- qwen3.8:27b: providers seen ['DeepInfra']
- gemma4:26b: providers seen ['Parasail']

## Versions

| version | parent | description | passage changes |
|---|---|---|---|
| v2_passage_notes | v0_old | The short frame plus the design 'passage notes first': one note for each passage (what it is about; fits the story yes, partly or no); requirements use only passages that fit. | drop_code_hits |
| v3_pn_render_fact | v2_passage_notes | v3_pn_render plus one sentence in the task: when a requirement uses a passage that fits, its rationale states what the passage says, as a fact, with the passage number. | drop_code_hits, render_markup |
| v3_pn_render_fact_hits | v2_passage_notes | v3_pn_render with both changes: the sentence about the documented fact in the rationale, and the code-search hits for a name of the user story with their neighbour lines. | story_name_hits, render_markup |

## Cells

| version | model | good of planned | failed attempt lines | failed share % | requirements per answer | name use % | outside share % | outside in v0_old code hits % | outside in no given text % | all-inside share % | cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|
| v2_passage_notes | qwen3.8:27b | 50 of 50 | 0 (final failed: 0) | 0.00 | 4.68 | 49.51 | 20.60 | 0.00 | 20.60 | 59.91 | 0.1633 |
| v2_passage_notes | gemma4:26b | 50 of 50 | 0 (final failed: 0) | 0.00 | 3.00 | 36.33 | 2.00 | 0.00 | 2.00 | 61.67 | 0.0360 |
| v3_pn_render_fact | qwen3.8:27b | 50 of 50 | 0 (final failed: 0) | 0.00 | 4.80 | 42.26 | 27.49 | 0.00 | 27.49 | 55.06 | 0.1733 |
| v3_pn_render_fact | gemma4:26b | 50 of 50 | 0 (final failed: 0) | 0.00 | 3.40 | 37.07 | 4.83 | 0.00 | 4.83 | 62.23 | 0.0390 |
| v3_pn_render_fact_hits | qwen3.8:27b | 50 of 50 | 0 (final failed: 0) | 0.00 | 4.86 | 43.79 | 36.94 | 3.00 | 33.94 | 42.78 | 0.1751 |
| v3_pn_render_fact_hits | gemma4:26b | 50 of 50 | 0 (final failed: 0) | 0.00 | 3.38 | 35.80 | 11.97 | 6.00 | 5.97 | 54.73 | 0.0412 |

## Requirements with an attributable name, for each story

| story | v2_passage_notes qwen3.8:27b | v2_passage_notes gemma4:26b | v3_pn_render_fact qwen3.8:27b | v3_pn_render_fact gemma4:26b | v3_pn_render_fact_hits qwen3.8:27b | v3_pn_render_fact_hits gemma4:26b |
|---|---|---|---|---|---|---|
| BW-S2-001 | 2.00 | 1.00 | 2.40 | 1.00 | 1.60 | 1.00 |
| BW-S2-002 | 3.20 | 1.20 | 4.20 | 0.80 | 5.00 | 1.00 |
| BW-S2-005 | 2.40 | 1.00 | 2.00 | 1.00 | 2.00 | 1.00 |
| KC-S2-001 | 2.80 | 1.60 | 3.00 | 2.00 | 2.80 | 1.60 |
| KC-S2-002 | 3.40 | 1.00 | 3.00 | 2.00 | 3.40 | 2.40 |
| KC-S2-003 | 3.60 | 2.00 | 3.40 | 2.40 | 2.80 | 2.00 |
| KC-S2-005 | 5.00 | 2.60 | 2.60 | 2.80 | 3.60 | 2.00 |
| MT-ADV-002 | 0.40 | 0.20 | 0.00 | 0.00 | 0.00 | 0.00 |
| MT-ADV-003 | 2.00 | 1.00 | 1.20 | 1.00 | 1.40 | 1.20 |
| MT-ADV-004 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

## Identifiers that the prompt of a version gives differently from v0_old

| version | story | model | identifier | direction |
|---|---|---|---|---|
| v2_passage_notes | KC-S2-005 | gemma4:26b | strict | v0_old gives it, this version does not |
| v2_passage_notes | KC-S2-005 | qwen3.8:27b | strict | v0_old gives it, this version does not |
| v3_pn_render_fact | KC-S2-005 | gemma4:26b | strict | v0_old gives it, this version does not |
| v3_pn_render_fact | KC-S2-005 | qwen3.8:27b | strict | v0_old gives it, this version does not |
| v3_pn_render_fact_hits | KC-S2-005 | gemma4:26b | strict | v0_old gives it, this version does not |
| v3_pn_render_fact_hits | KC-S2-005 | qwen3.8:27b | strict | v0_old gives it, this version does not |

The name measure uses the given set of v0_old for every version, so an identifier that v0_old gives in its examples is never counted as name use.

## Counts

| item | value |
|---|---|
| records (attempt lines) | 300 |
| failed attempt lines | 0 |
| parse retries | 0 |
| transport failed lines | 0 |
| transport retries made by the client | 0 |
| prompt tokens | 963215 |
| completion tokens | 395032 |
| cost (USD) | 0.6279159800000003 |

## Notes

- Script measures only. They show where names come from. They do not show whether a requirement is right. The judges do that.
- One fixed reference for every version: the documentation passages of the v0_old block, the story and the system text.
- Names from the code-search hits of the v0_old block count as outside. A version that drops or changes the hits changes the outside share by construction. So outside_share is split: outside_code_share (all outside names are in the v0_old code hits) and outside_none_share (an outside name is in no given text). Both texts are the same for every version.
- failed_share is the share of final failed generations (all attempts used) for each story and model. A failed generation has no requirement, so every other measure leaves it out. Read failed_share beside them.
- The standard error is over stories, not over requirements.
- No sentence in this file says that a version is better.
- The name measure uses the given set of v0_old for every version, so an identifier that v0_old gives in its examples is never counted as name use.
- No baseline in this run: there is no comparison.
