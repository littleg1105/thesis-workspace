# Lab run r0_baseline

State: complete. Generated: 2026-11-16T14:09:21Z.

- models: qwen3.8:27b, gemma4:26b
- stories: BW-S2-001, BW-S2-002, BW-S2-005, KC-S2-001, KC-S2-002, KC-S2-003, KC-S2-005, MT-ADV-002, MT-ADV-003, MT-ADV-004
- repeats: 3
- qwen3.8:27b: providers seen ['DeepInfra']
- gemma4:26b: providers seen ['Parasail']

## Versions

| version | parent | description | passage changes |
|---|---|---|---|
| v0_old | - | The old tool: a byte copy of data/winning_prompts_s2b/rep (arm B2 of Study 2b), with no passage change. | - |
| t_drop_hits | v0_old | Mechanical test of the path: drop the code-search hits from the passage block, with no change of the template text. | drop_code_hits |

## Cells

| version | model | good of planned | failed attempt lines | failed share % | requirements per answer | name use % | outside share % | outside in v0_old code hits % | outside in no given text % | all-inside share % | cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|
| v0_old | qwen3.8:27b | 30 of 30 | 0 (final failed: 0) | 0.00 | 5.20 | 49.78 | 55.22 | 1.33 | 53.89 | 34.67 | 0.1429 |
| v0_old | gemma4:26b | 30 of 30 | 0 (final failed: 0) | 0.00 | 4.60 | 49.17 | 58.50 | 9.17 | 49.33 | 40.17 | 0.0423 |
| t_drop_hits | qwen3.8:27b | 30 of 30 | 0 (final failed: 0) | 0.00 | 5.30 | 51.33 | 44.22 | 0.00 | 44.22 | 43.00 | 0.1455 |
| t_drop_hits | gemma4:26b | 30 of 30 | 0 (final failed: 0) | 0.00 | 4.60 | 48.83 | 25.83 | 0.00 | 25.83 | 68.67 | 0.0403 |

## Requirements with an attributable name, for each story

| story | v0_old qwen3.8:27b | v0_old gemma4:26b | t_drop_hits qwen3.8:27b | t_drop_hits gemma4:26b |
|---|---|---|---|---|
| BW-S2-001 | 1.33 | 1.00 | 2.67 | 1.33 |
| BW-S2-002 | 3.33 | 4.67 | 3.67 | 4.33 |
| BW-S2-005 | 2.33 | 1.33 | 2.67 | 1.00 |
| KC-S2-001 | 3.00 | 2.33 | 3.00 | 2.33 |
| KC-S2-002 | 4.33 | 3.67 | 4.67 | 4.00 |
| KC-S2-003 | 3.67 | 2.33 | 3.00 | 3.33 |
| KC-S2-005 | 3.33 | 3.00 | 3.00 | 2.00 |
| MT-ADV-002 | 1.67 | 1.33 | 1.00 | 0.33 |
| MT-ADV-003 | 2.67 | 3.00 | 3.00 | 3.33 |
| MT-ADV-004 | 0.33 | 0.00 | 0.33 | 0.33 |

## t_drop_hits against v0_old

| metric | stories | mean difference | standard error | up | equal | down | sign per model |
|---|---|---|---|---|---|---|---|
| failed_share | 10 | 0.000 | 0.000 | 0 | 10 | 0 | qwen3.8:27b 0, gemma4:26b 0 |
| name_use | 10 | 0.006 | 0.032 | 6 | 0 | 4 | qwen3.8:27b +, gemma4:26b - |
| n_with_name | 10 | 0.033 | 0.153 | 5 | 3 | 2 | qwen3.8:27b +, gemma4:26b - |
| n_requirements | 10 | 0.050 | 0.066 | 4 | 4 | 2 | qwen3.8:27b +, gemma4:26b 0 |
| outside_share | 10 | -0.218 | 0.035 | 0 | 0 | 10 | qwen3.8:27b -, gemma4:26b - |
| outside_code_share | 10 | -0.053 | 0.026 | 0 | 5 | 5 | qwen3.8:27b -, gemma4:26b - |
| outside_none_share | 10 | -0.166 | 0.050 | 1 | 1 | 8 | qwen3.8:27b -, gemma4:26b - |
| all_inside_share | 10 | 0.184 | 0.042 | 10 | 0 | 0 | qwen3.8:27b +, gemma4:26b + |

Difference by story, name_use:

| story | difference |
|---|---|
| BW-S2-001 | +0.158 |
| BW-S2-002 | +0.033 |
| BW-S2-005 | -0.008 |
| KC-S2-001 | -0.033 |
| KC-S2-002 | +0.075 |
| KC-S2-003 | +0.083 |
| KC-S2-005 | -0.144 |
| MT-ADV-002 | -0.172 |
| MT-ADV-003 | +0.033 |
| MT-ADV-004 | +0.036 |

Difference by story, outside_share:

| story | difference |
|---|---|
| BW-S2-001 | -0.283 |
| BW-S2-002 | -0.200 |
| BW-S2-005 | -0.233 |
| KC-S2-001 | -0.025 |
| KC-S2-002 | -0.083 |
| KC-S2-003 | -0.217 |
| KC-S2-005 | -0.372 |
| MT-ADV-002 | -0.339 |
| MT-ADV-003 | -0.300 |
| MT-ADV-004 | -0.131 |

## Counts

| item | value |
|---|---|
| records (attempt lines) | 120 |
| failed attempt lines | 0 |
| parse retries | 0 |
| transport failed lines | 0 |
| transport retries made by the client | 0 |
| prompt tokens | 763002 |
| completion tokens | 251573 |
| cost (USD) | 0.3708850350000001 |

## Notes

- Script measures only. They show where names come from. They do not show whether a requirement is right. The judges do that.
- One fixed reference for every version: the documentation passages of the v0_old block, the story and the system text.
- Names from the code-search hits of the v0_old block count as outside. A version that drops or changes the hits changes the outside share by construction. So outside_share is split: outside_code_share (all outside names are in the v0_old code hits) and outside_none_share (an outside name is in no given text). Both texts are the same for every version.
- failed_share is the share of final failed generations (all attempts used) for each story and model. A failed generation has no requirement, so every other measure leaves it out. Read failed_share beside them.
- The standard error is over stories, not over requirements.
- No sentence in this file says that a version is better.
