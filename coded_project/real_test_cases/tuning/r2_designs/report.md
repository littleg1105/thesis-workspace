# Lab run r2_designs

State: complete. Generated: 2026-11-16T14:30:09Z.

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
| v2_core | v0_old | The shared short frame alone: documents first, plain wording, the documentation as the only source of facts, two rules for the documentation, as many requirements as the story needs. | drop_code_hits |
| v2_evidence_first | v0_old | The short frame plus the design 'evidence first': each requirement starts with at most two exact quotes and their passage numbers, and is written from these quotes only. | drop_code_hits |
| v2_names_first | v0_old | The short frame plus the design 'names first': the answer starts with a list of at most 10 usable names with the exact words of their passage or 'no description'; requirements use only these names. | drop_code_hits |
| v2_passage_notes | v0_old | The short frame plus the design 'passage notes first': one note for each passage (what it is about; fits the story yes, partly or no); requirements use only passages that fit. | drop_code_hits |
| v2_obligations | v0_old | The short frame plus the design 'obligations and facts apart': each sentence of the description is an obligation in a shall form; facts about the product stand only in source_references as exact quotes. | drop_code_hits |
| v2_by_criterion | v0_old | The short frame plus the design 'criterion by criterion': one requirement for each acceptance criterion, from a passage that is about it, or in general words when no passage is. | drop_code_hits |
| v2_contrast_example | v0_old | The short frame plus the design 'one contrast example': a short invented example from a far domain shows a supported statement, a name with no description, a point with no passage, and a code line that is not used. | drop_code_hits |

## Cells

| version | model | good of planned | failed attempt lines | failed share % | requirements per answer | name use % | outside share % | outside in v0_old code hits % | outside in no given text % | all-inside share % | cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|
| v0_old | qwen3.8:27b | 30 of 30 | 0 (final failed: 0) | 0.00 | 5.20 | 49.11 | 62.89 | 3.00 | 59.89 | 31.33 | 0.1429 |
| v0_old | gemma4:26b | 30 of 30 | 0 (final failed: 0) | 0.00 | 4.63 | 50.83 | 57.50 | 6.17 | 51.33 | 40.50 | 0.0445 |
| t_drop_hits | qwen3.8:27b | 30 of 30 | 0 (final failed: 0) | 0.00 | 5.27 | 52.11 | 48.33 | 0.67 | 47.67 | 37.44 | 0.1459 |
| t_drop_hits | gemma4:26b | 30 of 30 | 0 (final failed: 0) | 0.00 | 4.63 | 52.50 | 29.17 | 0.00 | 29.17 | 65.17 | 0.0413 |
| v2_core | qwen3.8:27b | 30 of 30 | 0 (final failed: 0) | 0.00 | 4.77 | 47.11 | 24.61 | 0.00 | 24.61 | 51.83 | 0.0940 |
| v2_core | gemma4:26b | 30 of 30 | 0 (final failed: 0) | 0.00 | 3.43 | 35.67 | 2.22 | 0.00 | 2.22 | 62.94 | 0.0197 |
| v2_evidence_first | qwen3.8:27b | 30 of 30 | 0 (final failed: 0) | 0.00 | 4.43 | 37.33 | 9.72 | 0.83 | 8.89 | 62.50 | 0.0995 |
| v2_evidence_first | gemma4:26b | 30 of 30 | 0 (final failed: 0) | 0.00 | 3.07 | 42.56 | 1.78 | 0.00 | 1.78 | 60.78 | 0.0203 |
| v2_names_first | qwen3.8:27b | 30 of 30 | 0 (final failed: 0) | 0.00 | 5.17 | 35.38 | 16.23 | 0.00 | 16.23 | 58.33 | 0.1182 |
| v2_names_first | gemma4:26b | 30 of 30 | 1 (final failed: 0) | 0.00 | 3.40 | 46.17 | 0.00 | 0.00 | 0.00 | 69.06 | 0.0220 |
| v2_passage_notes | qwen3.8:27b | 30 of 30 | 0 (final failed: 0) | 0.00 | 4.57 | 47.94 | 22.23 | 0.00 | 22.23 | 55.29 | 0.0955 |
| v2_passage_notes | gemma4:26b | 30 of 30 | 0 (final failed: 0) | 0.00 | 3.13 | 32.83 | 1.67 | 0.00 | 1.67 | 62.06 | 0.0199 |
| v2_obligations | qwen3.8:27b | 30 of 30 | 0 (final failed: 0) | 0.00 | 4.83 | 34.74 | 6.67 | 0.00 | 6.67 | 47.34 | 0.0855 |
| v2_obligations | gemma4:26b | 30 of 30 | 0 (final failed: 0) | 0.00 | 3.77 | 27.28 | 0.00 | 0.00 | 0.00 | 42.00 | 0.0201 |
| v2_by_criterion | qwen3.8:27b | 30 of 30 | 0 (final failed: 0) | 0.00 | 4.60 | 50.17 | 24.33 | 0.00 | 24.33 | 57.67 | 0.0920 |
| v2_by_criterion | gemma4:26b | 30 of 30 | 0 (final failed: 0) | 0.00 | 4.60 | 32.00 | 1.33 | 0.00 | 1.33 | 43.00 | 0.0204 |
| v2_contrast_example | qwen3.8:27b | 30 of 30 | 0 (final failed: 0) | 0.00 | 4.50 | 48.89 | 19.06 | 0.00 | 19.06 | 56.22 | 0.0921 |
| v2_contrast_example | gemma4:26b | 30 of 30 | 0 (final failed: 0) | 0.00 | 3.60 | 46.00 | 0.67 | 0.00 | 0.67 | 66.83 | 0.0194 |

## Requirements with an attributable name, for each story

| story | v0_old qwen3.8:27b | v0_old gemma4:26b | t_drop_hits qwen3.8:27b | t_drop_hits gemma4:26b | v2_core qwen3.8:27b | v2_core gemma4:26b | v2_evidence_first qwen3.8:27b | v2_evidence_first gemma4:26b | v2_names_first qwen3.8:27b | v2_names_first gemma4:26b | v2_passage_notes qwen3.8:27b | v2_passage_notes gemma4:26b | v2_obligations qwen3.8:27b | v2_obligations gemma4:26b | v2_by_criterion qwen3.8:27b | v2_by_criterion gemma4:26b | v2_contrast_example qwen3.8:27b | v2_contrast_example gemma4:26b |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BW-S2-001 | 2.33 | 1.67 | 2.00 | 1.00 | 1.00 | 1.00 | 1.33 | 1.00 | 2.00 | 1.00 | 2.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.67 | 1.33 | 1.00 |
| BW-S2-002 | 3.00 | 4.67 | 3.67 | 4.33 | 5.00 | 2.00 | 3.67 | 1.00 | 3.67 | 1.33 | 4.00 | 1.00 | 2.33 | 0.00 | 2.00 | 1.00 | 3.00 | 2.33 |
| BW-S2-005 | 2.00 | 1.33 | 2.67 | 1.33 | 1.67 | 1.00 | 2.00 | 1.33 | 2.67 | 1.67 | 1.67 | 1.00 | 1.67 | 1.33 | 2.67 | 2.00 | 2.33 | 1.67 |
| KC-S2-001 | 2.33 | 1.33 | 3.00 | 2.00 | 3.00 | 1.00 | 2.33 | 2.33 | 2.00 | 2.00 | 3.00 | 2.00 | 2.00 | 1.67 | 2.33 | 1.00 | 2.33 | 2.00 |
| KC-S2-002 | 5.33 | 3.67 | 4.67 | 4.00 | 4.67 | 1.67 | 2.67 | 2.00 | 1.33 | 3.00 | 3.67 | 0.33 | 1.67 | 1.33 | 4.00 | 2.33 | 5.00 | 2.33 |
| KC-S2-003 | 3.33 | 3.00 | 2.67 | 4.00 | 4.33 | 3.00 | 3.00 | 2.00 | 3.00 | 2.67 | 3.33 | 2.33 | 3.33 | 1.33 | 3.67 | 3.00 | 3.67 | 3.00 |
| KC-S2-005 | 4.00 | 3.33 | 4.00 | 2.33 | 4.00 | 2.00 | 2.33 | 2.00 | 3.67 | 2.00 | 4.67 | 2.33 | 4.67 | 1.67 | 5.00 | 3.00 | 4.67 | 2.00 |
| MT-ADV-002 | 1.67 | 1.67 | 1.33 | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.33 | 0.00 | 0.33 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.33 | 1.00 |
| MT-ADV-003 | 2.00 | 2.67 | 3.33 | 3.33 | 1.00 | 1.00 | 0.67 | 1.00 | 1.33 | 2.00 | 1.00 | 1.00 | 1.67 | 2.00 | 3.00 | 2.00 | 1.33 | 1.67 |
| MT-ADV-004 | 0.00 | 0.33 | 0.33 | 0.33 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

## t_drop_hits against v0_old

| metric | stories | mean difference | standard error | up | equal | down | sign per model |
|---|---|---|---|---|---|---|---|
| failed_share | 10 | 0.000 | 0.000 | 0 | 10 | 0 | qwen3.8:27b 0, gemma4:26b 0 |
| name_use | 10 | 0.023 | 0.030 | 7 | 0 | 3 | qwen3.8:27b +, gemma4:26b + |
| n_with_name | 10 | 0.083 | 0.161 | 6 | 0 | 4 | qwen3.8:27b +, gemma4:26b 0 |
| n_requirements | 10 | 0.033 | 0.069 | 3 | 5 | 2 | qwen3.8:27b +, gemma4:26b 0 |
| outside_share | 10 | -0.214 | 0.063 | 1 | 0 | 9 | qwen3.8:27b -, gemma4:26b - |
| outside_code_share | 10 | -0.042 | 0.025 | 1 | 5 | 4 | qwen3.8:27b -, gemma4:26b - |
| outside_none_share | 10 | -0.172 | 0.063 | 2 | 0 | 8 | qwen3.8:27b -, gemma4:26b - |
| all_inside_share | 10 | 0.154 | 0.043 | 9 | 0 | 1 | qwen3.8:27b +, gemma4:26b + |

Difference by story, name_use:

| story | difference |
|---|---|
| BW-S2-001 | -0.100 |
| BW-S2-002 | +0.039 |
| BW-S2-005 | +0.058 |
| KC-S2-001 | +0.133 |
| KC-S2-002 | +0.042 |
| KC-S2-003 | +0.092 |
| KC-S2-005 | -0.100 |
| MT-ADV-002 | -0.100 |
| MT-ADV-003 | +0.144 |
| MT-ADV-004 | +0.025 |

Difference by story, outside_share:

| story | difference |
|---|---|
| BW-S2-001 | -0.550 |
| BW-S2-002 | +0.100 |
| BW-S2-005 | -0.317 |
| KC-S2-001 | -0.133 |
| KC-S2-002 | -0.081 |
| KC-S2-003 | -0.275 |
| KC-S2-005 | -0.489 |
| MT-ADV-002 | -0.067 |
| MT-ADV-003 | -0.200 |
| MT-ADV-004 | -0.133 |

## v2_core against v0_old

| metric | stories | mean difference | standard error | up | equal | down | sign per model |
|---|---|---|---|---|---|---|---|
| failed_share | 10 | 0.000 | 0.000 | 0 | 10 | 0 | qwen3.8:27b 0, gemma4:26b 0 |
| name_use | 10 | -0.086 | 0.058 | 3 | 0 | 7 | qwen3.8:27b -, gemma4:26b - |
| n_with_name | 10 | -0.617 | 0.224 | 2 | 0 | 8 | qwen3.8:27b -, gemma4:26b - |
| n_requirements | 10 | -0.817 | 0.243 | 0 | 1 | 9 | qwen3.8:27b -, gemma4:26b - |
| outside_share | 10 | -0.468 | 0.060 | 0 | 0 | 10 | qwen3.8:27b -, gemma4:26b - |
| outside_code_share | 10 | -0.046 | 0.024 | 0 | 6 | 4 | qwen3.8:27b -, gemma4:26b - |
| outside_none_share | 10 | -0.422 | 0.053 | 0 | 0 | 10 | qwen3.8:27b -, gemma4:26b - |
| all_inside_share | 10 | 0.215 | 0.081 | 9 | 0 | 1 | qwen3.8:27b +, gemma4:26b + |

Difference by story, name_use:

| story | difference |
|---|---|
| BW-S2-001 | -0.169 |
| BW-S2-002 | -0.089 |
| BW-S2-005 | +0.036 |
| KC-S2-001 | +0.042 |
| KC-S2-002 | -0.306 |
| KC-S2-003 | +0.292 |
| KC-S2-005 | -0.089 |
| MT-ADV-002 | -0.333 |
| MT-ADV-003 | -0.200 |
| MT-ADV-004 | -0.042 |

Difference by story, outside_share:

| story | difference |
|---|---|
| BW-S2-001 | -0.550 |
| BW-S2-002 | -0.172 |
| BW-S2-005 | -0.717 |
| KC-S2-001 | -0.500 |
| KC-S2-002 | -0.483 |
| KC-S2-003 | -0.456 |
| KC-S2-005 | -0.572 |
| MT-ADV-002 | -0.142 |
| MT-ADV-003 | -0.400 |
| MT-ADV-004 | -0.686 |

## v2_evidence_first against v0_old

| metric | stories | mean difference | standard error | up | equal | down | sign per model |
|---|---|---|---|---|---|---|---|
| failed_share | 10 | 0.000 | 0.000 | 0 | 10 | 0 | qwen3.8:27b 0, gemma4:26b 0 |
| name_use | 10 | -0.100 | 0.052 | 2 | 0 | 8 | qwen3.8:27b -, gemma4:26b - |
| n_with_name | 10 | -0.950 | 0.271 | 1 | 1 | 8 | qwen3.8:27b -, gemma4:26b - |
| n_requirements | 10 | -1.167 | 0.270 | 1 | 1 | 8 | qwen3.8:27b -, gemma4:26b - |
| outside_share | 10 | -0.544 | 0.055 | 0 | 0 | 10 | qwen3.8:27b -, gemma4:26b - |
| outside_code_share | 10 | -0.042 | 0.025 | 1 | 5 | 4 | qwen3.8:27b -, gemma4:26b - |
| outside_none_share | 10 | -0.503 | 0.048 | 0 | 0 | 10 | qwen3.8:27b -, gemma4:26b - |
| all_inside_share | 10 | 0.257 | 0.069 | 9 | 0 | 1 | qwen3.8:27b +, gemma4:26b + |

Difference by story, name_use:

| story | difference |
|---|---|
| BW-S2-001 | -0.108 |
| BW-S2-002 | -0.339 |
| BW-S2-005 | +0.161 |
| KC-S2-001 | +0.125 |
| KC-S2-002 | -0.189 |
| KC-S2-003 | -0.044 |
| KC-S2-005 | -0.100 |
| MT-ADV-002 | -0.333 |
| MT-ADV-003 | -0.133 |
| MT-ADV-004 | -0.042 |

Difference by story, outside_share:

| story | difference |
|---|---|
| BW-S2-001 | -0.550 |
| BW-S2-002 | -0.306 |
| BW-S2-005 | -0.469 |
| KC-S2-001 | -0.583 |
| KC-S2-002 | -0.806 |
| KC-S2-003 | -0.683 |
| KC-S2-005 | -0.539 |
| MT-ADV-002 | -0.267 |
| MT-ADV-003 | -0.500 |
| MT-ADV-004 | -0.742 |

## v2_names_first against v0_old

| metric | stories | mean difference | standard error | up | equal | down | sign per model |
|---|---|---|---|---|---|---|---|
| failed_share | 10 | 0.000 | 0.000 | 0 | 10 | 0 | qwen3.8:27b 0, gemma4:26b 0 |
| name_use | 10 | -0.092 | 0.067 | 3 | 1 | 6 | qwen3.8:27b -, gemma4:26b - |
| n_with_name | 10 | -0.700 | 0.266 | 2 | 0 | 8 | qwen3.8:27b -, gemma4:26b - |
| n_requirements | 10 | -0.633 | 0.249 | 2 | 0 | 8 | qwen3.8:27b -, gemma4:26b - |
| outside_share | 10 | -0.521 | 0.050 | 0 | 0 | 10 | qwen3.8:27b -, gemma4:26b - |
| outside_code_share | 10 | -0.046 | 0.024 | 0 | 6 | 4 | qwen3.8:27b -, gemma4:26b - |
| outside_none_share | 10 | -0.475 | 0.044 | 0 | 0 | 10 | qwen3.8:27b -, gemma4:26b - |
| all_inside_share | 10 | 0.278 | 0.071 | 9 | 0 | 1 | qwen3.8:27b +, gemma4:26b + |

Difference by story, name_use:

| story | difference |
|---|---|
| BW-S2-001 | -0.089 |
| BW-S2-002 | -0.275 |
| BW-S2-005 | +0.264 |
| KC-S2-001 | +0.122 |
| KC-S2-002 | -0.439 |
| KC-S2-003 | +0.015 |
| KC-S2-005 | -0.176 |
| MT-ADV-002 | -0.300 |
| MT-ADV-003 | +0.000 |
| MT-ADV-004 | -0.042 |

Difference by story, outside_share:

| story | difference |
|---|---|
| BW-S2-001 | -0.583 |
| BW-S2-002 | -0.306 |
| BW-S2-005 | -0.600 |
| KC-S2-001 | -0.500 |
| KC-S2-002 | -0.694 |
| KC-S2-003 | -0.641 |
| KC-S2-005 | -0.539 |
| MT-ADV-002 | -0.225 |
| MT-ADV-003 | -0.433 |
| MT-ADV-004 | -0.686 |

## v2_passage_notes against v0_old

| metric | stories | mean difference | standard error | up | equal | down | sign per model |
|---|---|---|---|---|---|---|---|
| failed_share | 10 | 0.000 | 0.000 | 0 | 10 | 0 | qwen3.8:27b 0, gemma4:26b 0 |
| name_use | 10 | -0.096 | 0.073 | 5 | 0 | 5 | qwen3.8:27b -, gemma4:26b - |
| n_with_name | 10 | -0.750 | 0.287 | 1 | 0 | 9 | qwen3.8:27b -, gemma4:26b - |
| n_requirements | 10 | -1.067 | 0.225 | 0 | 0 | 10 | qwen3.8:27b -, gemma4:26b - |
| outside_share | 10 | -0.482 | 0.058 | 0 | 0 | 10 | qwen3.8:27b -, gemma4:26b - |
| outside_code_share | 10 | -0.046 | 0.024 | 0 | 6 | 4 | qwen3.8:27b -, gemma4:26b - |
| outside_none_share | 10 | -0.437 | 0.048 | 0 | 0 | 10 | qwen3.8:27b -, gemma4:26b - |
| all_inside_share | 10 | 0.228 | 0.061 | 9 | 0 | 1 | qwen3.8:27b +, gemma4:26b + |

Difference by story, name_use:

| story | difference |
|---|---|
| BW-S2-001 | +0.003 |
| BW-S2-002 | -0.295 |
| BW-S2-005 | +0.117 |
| KC-S2-001 | +0.200 |
| KC-S2-002 | -0.553 |
| KC-S2-003 | +0.003 |
| KC-S2-005 | +0.092 |
| MT-ADV-002 | -0.292 |
| MT-ADV-003 | -0.192 |
| MT-ADV-004 | -0.042 |

Difference by story, outside_share:

| story | difference |
|---|---|
| BW-S2-001 | -0.583 |
| BW-S2-002 | -0.163 |
| BW-S2-005 | -0.550 |
| KC-S2-001 | -0.425 |
| KC-S2-002 | -0.606 |
| KC-S2-003 | -0.533 |
| KC-S2-005 | -0.539 |
| MT-ADV-002 | -0.183 |
| MT-ADV-003 | -0.500 |
| MT-ADV-004 | -0.742 |

## v2_obligations against v0_old

| metric | stories | mean difference | standard error | up | equal | down | sign per model |
|---|---|---|---|---|---|---|---|
| failed_share | 10 | 0.000 | 0.000 | 0 | 10 | 0 | qwen3.8:27b 0, gemma4:26b 0 |
| name_use | 10 | -0.190 | 0.080 | 3 | 0 | 7 | qwen3.8:27b -, gemma4:26b - |
| n_with_name | 10 | -1.050 | 0.335 | 0 | 1 | 9 | qwen3.8:27b -, gemma4:26b - |
| n_requirements | 10 | -0.617 | 0.319 | 3 | 1 | 6 | qwen3.8:27b -, gemma4:26b - |
| outside_share | 10 | -0.569 | 0.059 | 0 | 0 | 10 | qwen3.8:27b -, gemma4:26b - |
| outside_code_share | 10 | -0.046 | 0.024 | 0 | 6 | 4 | qwen3.8:27b -, gemma4:26b - |
| outside_none_share | 10 | -0.523 | 0.054 | 0 | 0 | 10 | qwen3.8:27b -, gemma4:26b - |
| all_inside_share | 10 | 0.088 | 0.087 | 7 | 0 | 3 | qwen3.8:27b +, gemma4:26b + |

Difference by story, name_use:

| story | difference |
|---|---|
| BW-S2-001 | -0.208 |
| BW-S2-002 | -0.550 |
| BW-S2-005 | +0.072 |
| KC-S2-001 | +0.058 |
| KC-S2-002 | -0.619 |
| KC-S2-003 | -0.274 |
| KC-S2-005 | -0.033 |
| MT-ADV-002 | -0.333 |
| MT-ADV-003 | +0.033 |
| MT-ADV-004 | -0.042 |

Difference by story, outside_share:

| story | difference |
|---|---|
| BW-S2-001 | -0.583 |
| BW-S2-002 | -0.300 |
| BW-S2-005 | -0.633 |
| KC-S2-001 | -0.667 |
| KC-S2-002 | -0.806 |
| KC-S2-003 | -0.717 |
| KC-S2-005 | -0.572 |
| MT-ADV-002 | -0.267 |
| MT-ADV-003 | -0.400 |
| MT-ADV-004 | -0.742 |

## v2_by_criterion against v0_old

| metric | stories | mean difference | standard error | up | equal | down | sign per model |
|---|---|---|---|---|---|---|---|
| failed_share | 10 | 0.000 | 0.000 | 0 | 10 | 0 | qwen3.8:27b 0, gemma4:26b 0 |
| name_use | 10 | -0.089 | 0.074 | 3 | 0 | 7 | qwen3.8:27b +, gemma4:26b - |
| n_with_name | 10 | -0.550 | 0.316 | 4 | 0 | 6 | qwen3.8:27b -, gemma4:26b - |
| n_requirements | 10 | -0.317 | 0.173 | 4 | 0 | 6 | qwen3.8:27b -, gemma4:26b - |
| outside_share | 10 | -0.474 | 0.069 | 0 | 0 | 10 | qwen3.8:27b -, gemma4:26b - |
| outside_code_share | 10 | -0.046 | 0.024 | 0 | 6 | 4 | qwen3.8:27b -, gemma4:26b - |
| outside_none_share | 10 | -0.428 | 0.060 | 0 | 0 | 10 | qwen3.8:27b -, gemma4:26b - |
| all_inside_share | 10 | 0.144 | 0.085 | 7 | 0 | 3 | qwen3.8:27b +, gemma4:26b + |

Difference by story, name_use:

| story | difference |
|---|---|
| BW-S2-001 | -0.242 |
| BW-S2-002 | -0.456 |
| BW-S2-005 | +0.242 |
| KC-S2-001 | -0.050 |
| KC-S2-002 | -0.292 |
| KC-S2-003 | -0.008 |
| KC-S2-005 | +0.133 |
| MT-ADV-002 | -0.333 |
| MT-ADV-003 | +0.158 |
| MT-ADV-004 | -0.042 |

Difference by story, outside_share:

| story | difference |
|---|---|
| BW-S2-001 | -0.583 |
| BW-S2-002 | -0.117 |
| BW-S2-005 | -0.550 |
| KC-S2-001 | -0.433 |
| KC-S2-002 | -0.606 |
| KC-S2-003 | -0.650 |
| KC-S2-005 | -0.539 |
| MT-ADV-002 | -0.058 |
| MT-ADV-003 | -0.500 |
| MT-ADV-004 | -0.700 |

## v2_contrast_example against v0_old

| metric | stories | mean difference | standard error | up | equal | down | sign per model |
|---|---|---|---|---|---|---|---|
| failed_share | 10 | 0.000 | 0.000 | 0 | 10 | 0 | qwen3.8:27b 0, gemma4:26b 0 |
| name_use | 10 | -0.025 | 0.050 | 3 | 1 | 6 | qwen3.8:27b -, gemma4:26b - |
| n_with_name | 10 | -0.433 | 0.181 | 3 | 0 | 7 | qwen3.8:27b -, gemma4:26b - |
| n_requirements | 10 | -0.867 | 0.225 | 1 | 0 | 9 | qwen3.8:27b -, gemma4:26b - |
| outside_share | 10 | -0.503 | 0.060 | 0 | 0 | 10 | qwen3.8:27b -, gemma4:26b - |
| outside_code_share | 10 | -0.046 | 0.024 | 0 | 6 | 4 | qwen3.8:27b -, gemma4:26b - |
| outside_none_share | 10 | -0.458 | 0.049 | 0 | 0 | 10 | qwen3.8:27b -, gemma4:26b - |
| all_inside_share | 10 | 0.256 | 0.065 | 9 | 0 | 1 | qwen3.8:27b +, gemma4:26b + |

Difference by story, name_use:

| story | difference |
|---|---|
| BW-S2-001 | -0.108 |
| BW-S2-002 | -0.228 |
| BW-S2-005 | +0.228 |
| KC-S2-001 | +0.158 |
| KC-S2-002 | -0.217 |
| KC-S2-003 | +0.133 |
| KC-S2-005 | +0.000 |
| MT-ADV-002 | -0.139 |
| MT-ADV-003 | -0.039 |
| MT-ADV-004 | -0.042 |

Difference by story, outside_share:

| story | difference |
|---|---|
| BW-S2-001 | -0.550 |
| BW-S2-002 | -0.183 |
| BW-S2-005 | -0.550 |
| KC-S2-001 | -0.625 |
| KC-S2-002 | -0.528 |
| KC-S2-003 | -0.675 |
| KC-S2-005 | -0.572 |
| MT-ADV-002 | -0.183 |
| MT-ADV-003 | -0.425 |
| MT-ADV-004 | -0.742 |

## Identifiers that the prompt of a version gives differently from v0_old

| version | story | model | identifier | direction |
|---|---|---|---|---|
| v2_by_criterion | KC-S2-005 | gemma4:26b | strict | v0_old gives it, this version does not |
| v2_by_criterion | KC-S2-005 | qwen3.8:27b | strict | v0_old gives it, this version does not |
| v2_contrast_example | KC-S2-005 | gemma4:26b | strict | v0_old gives it, this version does not |
| v2_contrast_example | KC-S2-005 | qwen3.8:27b | strict | v0_old gives it, this version does not |
| v2_core | KC-S2-005 | gemma4:26b | strict | v0_old gives it, this version does not |
| v2_core | KC-S2-005 | qwen3.8:27b | strict | v0_old gives it, this version does not |
| v2_evidence_first | KC-S2-005 | gemma4:26b | strict | v0_old gives it, this version does not |
| v2_evidence_first | KC-S2-005 | qwen3.8:27b | strict | v0_old gives it, this version does not |
| v2_names_first | KC-S2-005 | gemma4:26b | strict | v0_old gives it, this version does not |
| v2_names_first | KC-S2-005 | qwen3.8:27b | strict | v0_old gives it, this version does not |
| v2_obligations | KC-S2-005 | gemma4:26b | strict | v0_old gives it, this version does not |
| v2_obligations | KC-S2-005 | qwen3.8:27b | strict | v0_old gives it, this version does not |
| v2_passage_notes | KC-S2-005 | gemma4:26b | strict | v0_old gives it, this version does not |
| v2_passage_notes | KC-S2-005 | qwen3.8:27b | strict | v0_old gives it, this version does not |

The name measure uses the given set of v0_old for every version, so an identifier that v0_old gives in its examples is never counted as name use.

## Counts

| item | value |
|---|---|
| records (attempt lines) | 541 |
| failed attempt lines | 1 |
| parse retries | 1 |
| transport failed lines | 0 |
| transport retries made by the client | 0 |
| prompt tokens | 2079567 |
| completion tokens | 782904 |
| cost (USD) | 1.1930387700000002 |

## Notes

- Script measures only. They show where names come from. They do not show whether a requirement is right. The judges do that.
- One fixed reference for every version: the documentation passages of the v0_old block, the story and the system text.
- Names from the code-search hits of the v0_old block count as outside. A version that drops or changes the hits changes the outside share by construction. So outside_share is split: outside_code_share (all outside names are in the v0_old code hits) and outside_none_share (an outside name is in no given text). Both texts are the same for every version.
- failed_share is the share of final failed generations (all attempts used) for each story and model. A failed generation has no requirement, so every other measure leaves it out. Read failed_share beside them.
- The standard error is over stories, not over requirements.
- No sentence in this file says that a version is better.
- The name measure uses the given set of v0_old for every version, so an identifier that v0_old gives in its examples is never counted as name use.
