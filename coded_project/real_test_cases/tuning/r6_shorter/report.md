# Lab run r6_shorter

State: complete. Generated: 2026-11-16T16:23:27Z.

- models: qwen3.8:27b, gemma4:26b
- stories: BW-S2-001, BW-S2-002, BW-S2-005, KC-S2-001, KC-S2-002, KC-S2-003, KC-S2-005, MT-ADV-002, MT-ADV-003, MT-ADV-004
- repeats: 5
- qwen3.8:27b: providers seen ['DeepInfra']
- gemma4:26b: providers seen ['Parasail']

## Versions

| version | parent | description | passage changes |
|---|---|---|---|
| v3_pn_render_fact_hits | v2_passage_notes | v3_pn_render with both changes: the sentence about the documented fact in the rationale, and the code-search hits for a name of the user story with their neighbour lines. | story_name_hits, render_markup |
| v4_core_fact_hits | v2_core | The short frame alone (no passage notes) plus the sentence about the documented fact in the rationale; the passage block of the best version of round 5. | story_name_hits, render_markup |
| v4_min_fact_hits | t_minimal_nohits | The shortest prompt (the templates of v1_minimal) plus the sentence about the documented fact in the rationale; the passage block of the best version of round 5. | story_name_hits, render_markup |

## Cells

| version | model | good of planned | failed attempt lines | failed share % | requirements per answer | name use % | outside share % | outside in v0_old code hits % | outside in no given text % | all-inside share % | cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|
| v3_pn_render_fact_hits | qwen3.8:27b | 50 of 50 | 0 (final failed: 0) | 0.00 | 4.50 | 48.33 | 36.87 | 5.00 | 31.87 | 44.37 | 0.1650 |
| v3_pn_render_fact_hits | gemma4:26b | 50 of 50 | 0 (final failed: 0) | 0.00 | 3.28 | 36.47 | 13.30 | 7.00 | 6.30 | 53.60 | 0.0391 |
| v4_core_fact_hits | qwen3.8:27b | 50 of 50 | 0 (final failed: 0) | 0.00 | 4.88 | 44.54 | 39.92 | 2.50 | 37.42 | 41.44 | 0.1629 |
| v4_core_fact_hits | gemma4:26b | 50 of 50 | 0 (final failed: 0) | 0.00 | 3.22 | 38.93 | 10.33 | 5.00 | 5.33 | 61.30 | 0.0360 |
| v4_min_fact_hits | qwen3.8:27b | 50 of 50 | 0 (final failed: 0) | 0.00 | 5.70 | 45.56 | 46.85 | 1.50 | 45.35 | 37.29 | 0.2001 |
| v4_min_fact_hits | gemma4:26b | 50 of 50 | 0 (final failed: 0) | 0.00 | 4.10 | 42.47 | 19.63 | 3.33 | 16.30 | 54.60 | 0.0408 |

## Requirements with an attributable name, for each story

| story | v3_pn_render_fact_hits qwen3.8:27b | v3_pn_render_fact_hits gemma4:26b | v4_core_fact_hits qwen3.8:27b | v4_core_fact_hits gemma4:26b | v4_min_fact_hits qwen3.8:27b | v4_min_fact_hits gemma4:26b |
|---|---|---|---|---|---|---|
| BW-S2-001 | 1.80 | 1.00 | 1.80 | 1.00 | 1.60 | 1.20 |
| BW-S2-002 | 5.00 | 1.00 | 4.20 | 1.60 | 5.60 | 2.40 |
| BW-S2-005 | 1.80 | 1.00 | 2.20 | 1.00 | 3.00 | 2.00 |
| KC-S2-001 | 3.00 | 1.60 | 2.60 | 1.00 | 3.80 | 2.00 |
| KC-S2-002 | 3.40 | 2.00 | 4.00 | 2.00 | 4.00 | 3.20 |
| KC-S2-003 | 2.60 | 1.80 | 3.60 | 2.80 | 4.00 | 3.00 |
| KC-S2-005 | 4.00 | 2.40 | 4.20 | 2.00 | 4.60 | 2.40 |
| MT-ADV-002 | 0.00 | 0.00 | 0.00 | 0.60 | 0.00 | 0.20 |
| MT-ADV-003 | 1.60 | 1.40 | 1.20 | 1.00 | 1.20 | 1.00 |
| MT-ADV-004 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

## Identifiers that the prompt of a version gives differently from v0_old

| version | story | model | identifier | direction |
|---|---|---|---|---|
| v3_pn_render_fact_hits | KC-S2-005 | gemma4:26b | strict | v0_old gives it, this version does not |
| v3_pn_render_fact_hits | KC-S2-005 | qwen3.8:27b | strict | v0_old gives it, this version does not |
| v4_core_fact_hits | KC-S2-005 | gemma4:26b | strict | v0_old gives it, this version does not |
| v4_core_fact_hits | KC-S2-005 | qwen3.8:27b | strict | v0_old gives it, this version does not |
| v4_min_fact_hits | KC-S2-005 | gemma4:26b | strict | v0_old gives it, this version does not |
| v4_min_fact_hits | KC-S2-005 | qwen3.8:27b | strict | v0_old gives it, this version does not |

The name measure uses the given set of v0_old for every version, so an identifier that v0_old gives in its examples is never counted as name use.

## Counts

| item | value |
|---|---|
| records (attempt lines) | 300 |
| failed attempt lines | 0 |
| parse retries | 0 |
| transport failed lines | 0 |
| transport retries made by the client | 0 |
| prompt tokens | 935435 |
| completion tokens | 415220 |
| cost (USD) | 0.6438841650000003 |

## Notes

- Script measures only. They show where names come from. They do not show whether a requirement is right. The judges do that.
- One fixed reference for every version: the documentation passages of the v0_old block, the story and the system text.
- Names from the code-search hits of the v0_old block count as outside. A version that drops or changes the hits changes the outside share by construction. So outside_share is split: outside_code_share (all outside names are in the v0_old code hits) and outside_none_share (an outside name is in no given text). Both texts are the same for every version.
- failed_share is the share of final failed generations (all attempts used) for each story and model. A failed generation has no requirement, so every other measure leaves it out. Read failed_share beside them.
- The standard error is over stories, not over requirements.
- No sentence in this file says that a version is better.
- The name measure uses the given set of v0_old for every version, so an identifier that v0_old gives in its examples is never counted as name use.
- No baseline in this run: there is no comparison.
