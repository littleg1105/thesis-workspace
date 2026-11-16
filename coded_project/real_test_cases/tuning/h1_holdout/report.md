# Lab run h1_holdout

State: complete. Generated: 2026-11-16T16:31:08Z.

- models: qwen3.8:27b, gemma4:26b
- stories: BW-S2-003, BW-S2-004, KC-S2-004, MT-ADV-001, MT-ADV-005
- repeats: 3
- qwen3.8:27b: providers seen ['DeepInfra']
- gemma4:26b: providers seen ['Parasail']
- HOLD-OUT STORIES USED: BW-S2-003, BW-S2-004, KC-S2-004, MT-ADV-001, MT-ADV-005

## Versions

| version | parent | description | passage changes |
|---|---|---|---|
| v0_old | - | The old tool: a byte copy of data/winning_prompts_s2b/rep (arm B2 of Study 2b), with no passage change. | - |
| v3_pn_render_fact_hits | v2_passage_notes | v3_pn_render with both changes: the sentence about the documented fact in the rationale, and the code-search hits for a name of the user story with their neighbour lines. | story_name_hits, render_markup |

## Cells

| version | model | good of planned | failed attempt lines | failed share % | requirements per answer | name use % | outside share % | outside in v0_old code hits % | outside in no given text % | all-inside share % | cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|
| v0_old | qwen3.8:27b | 15 of 15 | 0 (final failed: 0) | 0.00 | 5.07 | 72.00 | 59.56 | 6.44 | 53.11 | 39.11 | 0.0721 |
| v0_old | gemma4:26b | 15 of 15 | 0 (final failed: 0) | 0.00 | 4.53 | 57.00 | 47.67 | 7.67 | 40.00 | 52.33 | 0.0217 |
| v3_pn_render_fact_hits | qwen3.8:27b | 15 of 15 | 0 (final failed: 0) | 0.00 | 4.87 | 33.00 | 24.11 | 4.67 | 19.44 | 43.67 | 0.0504 |
| v3_pn_render_fact_hits | gemma4:26b | 15 of 15 | 0 (final failed: 0) | 0.00 | 3.20 | 38.78 | 6.11 | 6.11 | 0.00 | 60.78 | 0.0109 |

## Requirements with an attributable name, for each story

| story | v0_old qwen3.8:27b | v0_old gemma4:26b | v3_pn_render_fact_hits qwen3.8:27b | v3_pn_render_fact_hits gemma4:26b |
|---|---|---|---|---|
| BW-S2-003 | 4.33 | 3.33 | 3.33 | 2.33 |
| BW-S2-004 | 4.33 | 3.67 | 1.00 | 1.00 |
| KC-S2-004 | 3.00 | 1.33 | 1.00 | 1.00 |
| MT-ADV-001 | 4.67 | 3.00 | 2.33 | 1.33 |
| MT-ADV-005 | 2.00 | 1.67 | 0.33 | 0.33 |

## v3_pn_render_fact_hits against v0_old

| metric | stories | mean difference | standard error | up | equal | down | sign per model |
|---|---|---|---|---|---|---|---|
| failed_share | 5 | 0.000 | 0.000 | 0 | 5 | 0 | qwen3.8:27b 0, gemma4:26b 0 |
| name_use | 5 | -0.286 | 0.078 | 0 | 0 | 5 | qwen3.8:27b -, gemma4:26b - |
| n_with_name | 5 | -1.733 | 0.360 | 0 | 0 | 5 | qwen3.8:27b -, gemma4:26b - |
| n_requirements | 5 | -0.767 | 0.364 | 1 | 0 | 4 | qwen3.8:27b -, gemma4:26b - |
| outside_share | 5 | -0.385 | 0.126 | 0 | 0 | 5 | qwen3.8:27b -, gemma4:26b - |
| outside_code_share | 5 | -0.017 | 0.034 | 1 | 1 | 3 | qwen3.8:27b -, gemma4:26b - |
| outside_none_share | 5 | -0.368 | 0.106 | 0 | 0 | 5 | qwen3.8:27b -, gemma4:26b - |
| all_inside_share | 5 | 0.065 | 0.216 | 4 | 0 | 1 | qwen3.8:27b +, gemma4:26b + |

Difference by story, name_use:

| story | difference |
|---|---|
| BW-S2-003 | -0.044 |
| BW-S2-004 | -0.536 |
| KC-S2-004 | -0.267 |
| MT-ADV-001 | -0.272 |
| MT-ADV-005 | -0.311 |

Difference by story, outside_share:

| story | difference |
|---|---|
| BW-S2-003 | -0.367 |
| BW-S2-004 | -0.192 |
| KC-S2-004 | -0.556 |
| MT-ADV-001 | -0.053 |
| MT-ADV-005 | -0.758 |

## Counts

| item | value |
|---|---|
| records (attempt lines) | 60 |
| failed attempt lines | 0 |
| parse retries | 0 |
| transport failed lines | 0 |
| transport retries made by the client | 0 |
| prompt tokens | 302817 |
| completion tokens | 100826 |
| cost (USD) | 0.15511482500000004 |

## Notes

- Script measures only. They show where names come from. They do not show whether a requirement is right. The judges do that.
- One fixed reference for every version: the documentation passages of the v0_old block, the story and the system text.
- Names from the code-search hits of the v0_old block count as outside. A version that drops or changes the hits changes the outside share by construction. So outside_share is split: outside_code_share (all outside names are in the v0_old code hits) and outside_none_share (an outside name is in no given text). Both texts are the same for every version.
- failed_share is the share of final failed generations (all attempts used) for each story and model. A failed generation has no requirement, so every other measure leaves it out. Read failed_share beside them.
- The standard error is over stories, not over requirements.
- No sentence in this file says that a version is better.
