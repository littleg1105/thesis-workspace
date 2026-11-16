# Lab run r3_confirm

State: complete. Generated: 2026-11-16T14:59:57Z.

- models: qwen3.8:27b, gemma4:26b
- stories: BW-S2-001, BW-S2-002, BW-S2-005, KC-S2-001, KC-S2-002, KC-S2-003, KC-S2-005, MT-ADV-002, MT-ADV-003, MT-ADV-004
- repeats: 5
- qwen3.8:27b: providers seen ['DeepInfra']
- gemma4:26b: providers seen ['Parasail']

## Versions

| version | parent | description | passage changes |
|---|---|---|---|
| v0_old | - | The old tool: a byte copy of data/winning_prompts_s2b/rep (arm B2 of Study 2b), with no passage change. | - |
| v2_passage_notes | v0_old | The short frame plus the design 'passage notes first': one note for each passage (what it is about; fits the story yes, partly or no); requirements use only passages that fit. | drop_code_hits |
| v2_core | v0_old | The shared short frame alone: documents first, plain wording, the documentation as the only source of facts, two rules for the documentation, as many requirements as the story needs. | drop_code_hits |
| t_minimal_nohits | v1_minimal | The short prompt of v1_minimal with no code-search hits in the passage block (the raw template markup stays). | drop_code_hits |

## Cells

| version | model | good of planned | failed attempt lines | failed share % | requirements per answer | name use % | outside share % | outside in v0_old code hits % | outside in no given text % | all-inside share % | cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|
| v0_old | qwen3.8:27b | 50 of 50 | 0 (final failed: 0) | 0.00 | 5.18 | 47.53 | 63.53 | 2.60 | 60.93 | 28.33 | 0.2371 |
| v0_old | gemma4:26b | 50 of 50 | 0 (final failed: 0) | 0.00 | 4.54 | 46.80 | 55.00 | 9.00 | 46.00 | 43.80 | 0.0724 |
| v2_passage_notes | qwen3.8:27b | 50 of 50 | 0 (final failed: 0) | 0.00 | 4.70 | 45.93 | 17.00 | 0.00 | 17.00 | 53.87 | 0.1635 |
| v2_passage_notes | gemma4:26b | 50 of 50 | 0 (final failed: 0) | 0.00 | 3.08 | 33.77 | 3.00 | 0.00 | 3.00 | 58.73 | 0.0362 |
| v2_core | qwen3.8:27b | 50 of 50 | 0 (final failed: 0) | 0.00 | 4.82 | 43.10 | 23.67 | 0.00 | 23.67 | 50.83 | 0.1597 |
| v2_core | gemma4:26b | 50 of 50 | 0 (final failed: 0) | 0.00 | 3.56 | 38.60 | 1.83 | 0.00 | 1.83 | 67.83 | 0.0370 |
| t_minimal_nohits | qwen3.8:27b | 50 of 50 | 0 (final failed: 0) | 0.00 | 5.50 | 48.83 | 44.63 | 0.33 | 44.30 | 40.94 | 0.1966 |
| t_minimal_nohits | gemma4:26b | 50 of 50 | 2 (final failed: 0) | 0.00 | 4.04 | 44.80 | 10.37 | 0.00 | 10.37 | 65.43 | 0.0420 |

## Requirements with an attributable name, for each story

| story | v0_old qwen3.8:27b | v0_old gemma4:26b | v2_passage_notes qwen3.8:27b | v2_passage_notes gemma4:26b | v2_core qwen3.8:27b | v2_core gemma4:26b | t_minimal_nohits qwen3.8:27b | t_minimal_nohits gemma4:26b |
|---|---|---|---|---|---|---|---|---|
| BW-S2-001 | 1.60 | 1.20 | 1.80 | 1.00 | 1.40 | 1.00 | 1.60 | 1.80 |
| BW-S2-002 | 3.60 | 3.80 | 3.60 | 1.00 | 4.00 | 1.80 | 5.40 | 2.60 |
| BW-S2-005 | 1.80 | 1.20 | 1.80 | 1.00 | 1.80 | 1.60 | 2.60 | 1.80 |
| KC-S2-001 | 2.40 | 2.20 | 3.00 | 1.60 | 2.00 | 1.20 | 3.00 | 2.00 |
| KC-S2-002 | 4.60 | 3.60 | 3.20 | 1.00 | 4.80 | 2.20 | 5.20 | 3.20 |
| KC-S2-003 | 4.00 | 2.40 | 3.20 | 1.80 | 4.20 | 3.00 | 3.60 | 3.00 |
| KC-S2-005 | 3.60 | 3.40 | 4.40 | 2.40 | 4.00 | 2.00 | 5.60 | 2.00 |
| MT-ADV-002 | 1.40 | 1.00 | 1.00 | 0.00 | 0.00 | 0.00 | 0.60 | 0.60 |
| MT-ADV-003 | 1.40 | 2.80 | 1.00 | 1.00 | 1.00 | 1.20 | 1.20 | 1.60 |
| MT-ADV-004 | 0.20 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

## v2_passage_notes against v0_old

| metric | stories | mean difference | standard error | up | equal | down | sign per model |
|---|---|---|---|---|---|---|---|
| failed_share | 10 | 0.000 | 0.000 | 0 | 10 | 0 | qwen3.8:27b 0, gemma4:26b 0 |
| name_use | 10 | -0.073 | 0.056 | 4 | 0 | 6 | qwen3.8:27b -, gemma4:26b - |
| n_with_name | 10 | -0.620 | 0.219 | 0 | 2 | 8 | qwen3.8:27b -, gemma4:26b - |
| n_requirements | 10 | -0.970 | 0.196 | 0 | 0 | 10 | qwen3.8:27b -, gemma4:26b - |
| outside_share | 10 | -0.493 | 0.051 | 0 | 0 | 10 | qwen3.8:27b -, gemma4:26b - |
| outside_code_share | 10 | -0.058 | 0.025 | 0 | 4 | 6 | qwen3.8:27b -, gemma4:26b - |
| outside_none_share | 10 | -0.435 | 0.036 | 0 | 0 | 10 | qwen3.8:27b -, gemma4:26b - |
| all_inside_share | 10 | 0.202 | 0.061 | 9 | 0 | 1 | qwen3.8:27b +, gemma4:26b + |

Difference by story, name_use:

| story | difference |
|---|---|
| BW-S2-001 | +0.100 |
| BW-S2-002 | -0.290 |
| BW-S2-005 | +0.150 |
| KC-S2-001 | +0.053 |
| KC-S2-002 | -0.413 |
| KC-S2-003 | -0.092 |
| KC-S2-005 | +0.040 |
| MT-ADV-002 | -0.115 |
| MT-ADV-003 | -0.145 |
| MT-ADV-004 | -0.020 |

Difference by story, outside_share:

| story | difference |
|---|---|
| BW-S2-001 | -0.460 |
| BW-S2-002 | -0.390 |
| BW-S2-005 | -0.285 |
| KC-S2-001 | -0.385 |
| KC-S2-002 | -0.707 |
| KC-S2-003 | -0.602 |
| KC-S2-005 | -0.520 |
| MT-ADV-002 | -0.280 |
| MT-ADV-003 | -0.563 |
| MT-ADV-004 | -0.735 |

## v2_core against v0_old

| metric | stories | mean difference | standard error | up | equal | down | sign per model |
|---|---|---|---|---|---|---|---|
| failed_share | 10 | 0.000 | 0.000 | 0 | 10 | 0 | qwen3.8:27b 0, gemma4:26b 0 |
| name_use | 10 | -0.063 | 0.045 | 2 | 0 | 8 | qwen3.8:27b -, gemma4:26b - |
| n_with_name | 10 | -0.450 | 0.163 | 2 | 0 | 8 | qwen3.8:27b -, gemma4:26b - |
| n_requirements | 10 | -0.670 | 0.267 | 1 | 1 | 8 | qwen3.8:27b -, gemma4:26b - |
| outside_share | 10 | -0.465 | 0.043 | 0 | 0 | 10 | qwen3.8:27b -, gemma4:26b - |
| outside_code_share | 10 | -0.058 | 0.025 | 0 | 4 | 6 | qwen3.8:27b -, gemma4:26b - |
| outside_none_share | 10 | -0.407 | 0.030 | 0 | 0 | 10 | qwen3.8:27b -, gemma4:26b - |
| all_inside_share | 10 | 0.233 | 0.090 | 8 | 0 | 2 | qwen3.8:27b +, gemma4:26b + |

Difference by story, name_use:

| story | difference |
|---|---|
| BW-S2-001 | -0.035 |
| BW-S2-002 | -0.158 |
| BW-S2-005 | +0.152 |
| KC-S2-001 | -0.155 |
| KC-S2-002 | -0.190 |
| KC-S2-003 | +0.198 |
| KC-S2-005 | -0.067 |
| MT-ADV-002 | -0.240 |
| MT-ADV-003 | -0.117 |
| MT-ADV-004 | -0.020 |

Difference by story, outside_share:

| story | difference |
|---|---|
| BW-S2-001 | -0.460 |
| BW-S2-002 | -0.280 |
| BW-S2-005 | -0.435 |
| KC-S2-001 | -0.335 |
| KC-S2-002 | -0.657 |
| KC-S2-003 | -0.577 |
| KC-S2-005 | -0.537 |
| MT-ADV-002 | -0.280 |
| MT-ADV-003 | -0.457 |
| MT-ADV-004 | -0.635 |

## t_minimal_nohits against v0_old

| metric | stories | mean difference | standard error | up | equal | down | sign per model |
|---|---|---|---|---|---|---|---|
| failed_share | 10 | 0.000 | 0.000 | 0 | 10 | 0 | qwen3.8:27b 0, gemma4:26b 0 |
| name_use | 10 | -0.004 | 0.028 | 5 | 0 | 5 | qwen3.8:27b +, gemma4:26b - |
| n_with_name | 10 | 0.060 | 0.135 | 7 | 0 | 3 | qwen3.8:27b +, gemma4:26b - |
| n_requirements | 10 | -0.090 | 0.165 | 4 | 1 | 5 | qwen3.8:27b +, gemma4:26b - |
| outside_share | 10 | -0.318 | 0.047 | 1 | 0 | 9 | qwen3.8:27b -, gemma4:26b - |
| outside_code_share | 10 | -0.056 | 0.025 | 0 | 4 | 6 | qwen3.8:27b -, gemma4:26b - |
| outside_none_share | 10 | -0.261 | 0.039 | 1 | 0 | 9 | qwen3.8:27b -, gemma4:26b - |
| all_inside_share | 10 | 0.171 | 0.063 | 8 | 0 | 2 | qwen3.8:27b +, gemma4:26b + |

Difference by story, name_use:

| story | difference |
|---|---|
| BW-S2-001 | +0.063 |
| BW-S2-002 | +0.038 |
| BW-S2-005 | +0.155 |
| KC-S2-001 | +0.050 |
| KC-S2-002 | -0.109 |
| KC-S2-003 | +0.025 |
| KC-S2-005 | -0.023 |
| MT-ADV-002 | -0.105 |
| MT-ADV-003 | -0.110 |
| MT-ADV-004 | -0.020 |

Difference by story, outside_share:

| story | difference |
|---|---|
| BW-S2-001 | -0.333 |
| BW-S2-002 | +0.010 |
| BW-S2-005 | -0.297 |
| KC-S2-001 | -0.170 |
| KC-S2-002 | -0.501 |
| KC-S2-003 | -0.320 |
| KC-S2-005 | -0.354 |
| MT-ADV-002 | -0.365 |
| MT-ADV-003 | -0.370 |
| MT-ADV-004 | -0.477 |

## Identifiers that the prompt of a version gives differently from v0_old

| version | story | model | identifier | direction |
|---|---|---|---|---|
| t_minimal_nohits | KC-S2-005 | gemma4:26b | strict | v0_old gives it, this version does not |
| t_minimal_nohits | KC-S2-005 | qwen3.8:27b | strict | v0_old gives it, this version does not |
| v2_core | KC-S2-005 | gemma4:26b | strict | v0_old gives it, this version does not |
| v2_core | KC-S2-005 | qwen3.8:27b | strict | v0_old gives it, this version does not |
| v2_passage_notes | KC-S2-005 | gemma4:26b | strict | v0_old gives it, this version does not |
| v2_passage_notes | KC-S2-005 | qwen3.8:27b | strict | v0_old gives it, this version does not |

The name measure uses the given set of v0_old for every version, so an identifier that v0_old gives in its examples is never counted as name use.

## Counts

| item | value |
|---|---|
| records (attempt lines) | 402 |
| failed attempt lines | 2 |
| parse retries | 1 |
| transport failed lines | 0 |
| transport retries made by the client | 1 |
| prompt tokens | 1544438 |
| completion tokens | 614988 |
| cost (USD) | 0.9443849100000004 |

## Notes

- Script measures only. They show where names come from. They do not show whether a requirement is right. The judges do that.
- One fixed reference for every version: the documentation passages of the v0_old block, the story and the system text.
- Names from the code-search hits of the v0_old block count as outside. A version that drops or changes the hits changes the outside share by construction. So outside_share is split: outside_code_share (all outside names are in the v0_old code hits) and outside_none_share (an outside name is in no given text). Both texts are the same for every version.
- failed_share is the share of final failed generations (all attempts used) for each story and model. A failed generation has no requirement, so every other measure leaves it out. Read failed_share beside them.
- The standard error is over stories, not over requirements.
- No sentence in this file says that a version is better.
- The name measure uses the given set of v0_old for every version, so an identifier that v0_old gives in its examples is never counted as name use.
