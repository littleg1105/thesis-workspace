# Lab run r1_options

State: complete. Generated: 2026-11-16T14:09:20Z.

- models: qwen3.8:27b, gemma4:26b
- stories: BW-S2-001, BW-S2-002, BW-S2-005, KC-S2-001, KC-S2-002, KC-S2-003, KC-S2-005, MT-ADV-002, MT-ADV-003, MT-ADV-004
- repeats: 3
- qwen3.8:27b: providers seen ['DeepInfra']
- gemma4:26b: providers seen ['Parasail']

## Versions

| version | parent | description | passage changes |
|---|---|---|---|
| v0_old | - | The old tool: a byte copy of data/winning_prompts_s2b/rep (arm B2 of Study 2b), with no passage change. | - |
| v1_no_pressure | v0_old | No fixed number of requirements, no fixed topics, no order to supplement from the standard, and no CRITICAL order to use the documentation. | - |
| v1_grounding_rules | v0_old | Four grounding rules added: present-state statements only from a passage, names only from the given text, a bare name proves only that it exists, a name is used for the feature of its passage. | - |
| v1_no_token_rules | v0_old | The rules about a token list are removed (the old tool gives no token list): the block in the system prompt and the block in the user prompt. | - |
| v1_no_examples | v0_old | The two invented examples are removed from the user prompt. | - |
| v1_format_rules | v0_old | Three rules about the raw form of the documentation: template markup is not a command, no guessed forms, a source-code name is not an operator setting. | - |
| v1_quote_sources | v0_old | Each statement about the product needs a passage number and an exact quote in source_references, or the requirement stays general. | - |
| v1_minimal | v0_old | A short prompt: no examples, no rules, only the context, the documentation, the story and one task sentence. | - |
| v1_minimal_rules | v0_old | A short prompt with four rules: as many requirements as the story needs, names only from the given text, present-state statements only from the documentation, testable. | - |

## Cells

| version | model | good of planned | failed attempt lines | failed share % | requirements per answer | name use % | outside share % | outside in v0_old code hits % | outside in no given text % | all-inside share % | cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|
| v0_old | qwen3.8:27b | 30 of 30 | 0 (final failed: 0) | 0.00 | 5.23 | 48.89 | 71.11 | 2.44 | 68.67 | 22.44 | 0.1484 |
| v0_old | gemma4:26b | 30 of 30 | 0 (final failed: 0) | 0.00 | 4.63 | 46.17 | 55.83 | 9.00 | 46.83 | 42.17 | 0.0400 |
| v1_no_pressure | qwen3.8:27b | 30 of 30 | 0 (final failed: 0) | 0.00 | 4.00 | 50.50 | 64.78 | 1.94 | 62.83 | 30.56 | 0.1162 |
| v1_no_pressure | gemma4:26b | 30 of 30 | 0 (final failed: 0) | 0.00 | 3.27 | 53.33 | 55.83 | 14.17 | 41.67 | 44.17 | 0.0356 |
| v1_grounding_rules | qwen3.8:27b | 30 of 30 | 0 (final failed: 0) | 0.00 | 5.13 | 49.22 | 58.56 | 3.78 | 54.78 | 33.44 | 0.1418 |
| v1_grounding_rules | gemma4:26b | 30 of 30 | 0 (final failed: 0) | 0.00 | 4.50 | 47.00 | 58.83 | 10.67 | 48.17 | 39.83 | 0.0402 |
| v1_no_token_rules | qwen3.8:27b | 30 of 30 | 0 (final failed: 0) | 0.00 | 5.50 | 52.11 | 73.44 | 2.67 | 70.78 | 18.67 | 0.1574 |
| v1_no_token_rules | gemma4:26b | 30 of 30 | 0 (final failed: 0) | 0.00 | 4.97 | 47.83 | 66.50 | 11.00 | 55.50 | 28.67 | 0.0452 |
| v1_no_examples | qwen3.8:27b | 30 of 30 | 0 (final failed: 0) | 0.00 | 5.47 | 49.89 | 66.33 | 5.56 | 60.78 | 27.56 | 0.1331 |
| v1_no_examples | gemma4:26b | 30 of 30 | 0 (final failed: 0) | 0.00 | 4.93 | 45.33 | 50.17 | 14.17 | 36.00 | 47.83 | 0.0325 |
| v1_format_rules | qwen3.8:27b | 30 of 30 | 0 (final failed: 0) | 0.00 | 5.27 | 49.33 | 60.89 | 5.00 | 55.89 | 28.00 | 0.1467 |
| v1_format_rules | gemma4:26b | 30 of 30 | 0 (final failed: 0) | 0.00 | 4.67 | 49.00 | 47.83 | 9.33 | 38.50 | 46.83 | 0.0400 |
| v1_quote_sources | qwen3.8:27b | 30 of 30 | 2 (final failed: 0) | 0.00 | 5.23 | 49.78 | 52.33 | 5.11 | 47.22 | 40.44 | 0.1481 |
| v1_quote_sources | gemma4:26b | 30 of 30 | 1 (final failed: 0) | 0.00 | 4.60 | 45.83 | 48.67 | 10.17 | 38.50 | 49.33 | 0.0413 |
| v1_minimal | qwen3.8:27b | 30 of 30 | 0 (final failed: 0) | 0.00 | 5.50 | 51.03 | 49.57 | 3.83 | 45.74 | 37.25 | 0.1217 |
| v1_minimal | gemma4:26b | 29 of 30 | 6 (final failed: 1) | 3.33 | 4.03 | 43.50 | 32.67 | 10.28 | 22.39 | 46.06 | 0.0294 |
| v1_minimal_rules | qwen3.8:27b | 30 of 30 | 0 (final failed: 0) | 0.00 | 4.83 | 53.17 | 46.22 | 5.11 | 41.11 | 42.83 | 0.0983 |
| v1_minimal_rules | gemma4:26b | 30 of 30 | 0 (final failed: 0) | 0.00 | 4.13 | 45.06 | 29.22 | 7.44 | 21.78 | 50.28 | 0.0258 |

## Requirements with an attributable name, for each story

| story | v0_old qwen3.8:27b | v0_old gemma4:26b | v1_no_pressure qwen3.8:27b | v1_no_pressure gemma4:26b | v1_grounding_rules qwen3.8:27b | v1_grounding_rules gemma4:26b | v1_no_token_rules qwen3.8:27b | v1_no_token_rules gemma4:26b | v1_no_examples qwen3.8:27b | v1_no_examples gemma4:26b | v1_format_rules qwen3.8:27b | v1_format_rules gemma4:26b | v1_quote_sources qwen3.8:27b | v1_quote_sources gemma4:26b | v1_minimal qwen3.8:27b | v1_minimal gemma4:26b | v1_minimal_rules qwen3.8:27b | v1_minimal_rules gemma4:26b |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BW-S2-001 | 2.33 | 1.00 | 1.00 | 1.33 | 2.00 | 1.00 | 1.33 | 1.00 | 1.67 | 1.00 | 1.33 | 1.33 | 1.67 | 1.00 | 2.00 | 1.00 | 3.33 | 1.00 |
| BW-S2-002 | 3.33 | 4.67 | 3.33 | 3.33 | 3.67 | 3.67 | 3.67 | 4.33 | 5.00 | 2.67 | 3.00 | 4.33 | 4.33 | 3.67 | 4.67 | 2.67 | 4.33 | 3.33 |
| BW-S2-005 | 2.67 | 1.00 | 1.67 | 1.00 | 2.00 | 1.33 | 3.67 | 1.00 | 3.33 | 1.00 | 2.00 | 1.33 | 2.67 | 1.00 | 3.00 | 1.00 | 2.00 | 2.00 |
| KC-S2-001 | 2.33 | 2.33 | 2.67 | 1.33 | 2.33 | 2.00 | 3.00 | 2.67 | 2.67 | 2.33 | 2.67 | 2.00 | 3.00 | 2.00 | 2.67 | 1.33 | 2.33 | 2.00 |
| KC-S2-002 | 5.00 | 3.33 | 4.00 | 2.00 | 4.67 | 4.00 | 5.00 | 4.00 | 5.00 | 3.67 | 5.00 | 3.33 | 2.67 | 4.00 | 5.00 | 3.00 | 5.33 | 1.33 |
| KC-S2-003 | 3.00 | 2.33 | 3.00 | 2.33 | 4.00 | 2.00 | 3.33 | 3.33 | 3.00 | 3.33 | 4.33 | 2.67 | 4.00 | 2.67 | 5.00 | 3.00 | 4.67 | 3.00 |
| KC-S2-005 | 3.00 | 3.00 | 2.33 | 3.00 | 3.33 | 3.00 | 4.33 | 3.67 | 3.67 | 3.33 | 4.00 | 3.67 | 3.00 | 3.00 | 4.00 | 3.00 | 4.00 | 3.00 |
| MT-ADV-002 | 1.33 | 1.33 | 1.67 | 1.00 | 1.33 | 1.00 | 1.67 | 1.67 | 1.00 | 2.00 | 1.33 | 1.00 | 1.67 | 1.00 | 1.33 | 1.33 | 0.67 | 0.67 |
| MT-ADV-003 | 2.33 | 2.67 | 1.00 | 2.67 | 2.00 | 3.33 | 3.33 | 2.00 | 2.33 | 2.67 | 2.67 | 3.00 | 3.33 | 2.67 | 1.33 | 1.00 | 1.00 | 2.67 |
| MT-ADV-004 | 0.33 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

## v1_no_pressure against v0_old

| metric | stories | mean difference | standard error | up | equal | down | sign per model |
|---|---|---|---|---|---|---|---|
| failed_share | 10 | 0.000 | 0.000 | 0 | 10 | 0 | qwen3.8:27b 0, gemma4:26b 0 |
| name_use | 10 | 0.044 | 0.024 | 6 | 0 | 4 | qwen3.8:27b +, gemma4:26b + |
| n_with_name | 10 | -0.433 | 0.112 | 0 | 2 | 8 | qwen3.8:27b -, gemma4:26b - |
| n_requirements | 10 | -1.300 | 0.054 | 0 | 0 | 10 | qwen3.8:27b -, gemma4:26b - |
| outside_share | 10 | -0.032 | 0.026 | 4 | 0 | 6 | qwen3.8:27b -, gemma4:26b 0 |
| outside_code_share | 10 | 0.023 | 0.022 | 4 | 4 | 2 | qwen3.8:27b -, gemma4:26b + |
| outside_none_share | 10 | -0.055 | 0.040 | 4 | 0 | 6 | qwen3.8:27b -, gemma4:26b - |
| all_inside_share | 10 | 0.051 | 0.026 | 7 | 0 | 3 | qwen3.8:27b +, gemma4:26b + |

Difference by story, name_use:

| story | difference |
|---|---|
| BW-S2-001 | +0.014 |
| BW-S2-002 | +0.092 |
| BW-S2-005 | -0.006 |
| KC-S2-001 | +0.089 |
| KC-S2-002 | -0.050 |
| KC-S2-003 | +0.197 |
| KC-S2-005 | +0.064 |
| MT-ADV-002 | +0.092 |
| MT-ADV-003 | -0.019 |
| MT-ADV-004 | -0.033 |

Difference by story, outside_share:

| story | difference |
|---|---|
| BW-S2-001 | +0.058 |
| BW-S2-002 | +0.111 |
| BW-S2-005 | -0.100 |
| KC-S2-001 | +0.031 |
| KC-S2-002 | -0.111 |
| KC-S2-003 | -0.031 |
| KC-S2-005 | +0.008 |
| MT-ADV-002 | -0.094 |
| MT-ADV-003 | -0.042 |
| MT-ADV-004 | -0.147 |

## v1_grounding_rules against v0_old

| metric | stories | mean difference | standard error | up | equal | down | sign per model |
|---|---|---|---|---|---|---|---|
| failed_share | 10 | 0.000 | 0.000 | 0 | 10 | 0 | qwen3.8:27b 0, gemma4:26b 0 |
| name_use | 10 | 0.006 | 0.014 | 5 | 0 | 5 | qwen3.8:27b +, gemma4:26b + |
| n_with_name | 10 | -0.033 | 0.069 | 4 | 0 | 6 | qwen3.8:27b -, gemma4:26b - |
| n_requirements | 10 | -0.117 | 0.075 | 2 | 3 | 5 | qwen3.8:27b -, gemma4:26b - |
| outside_share | 10 | -0.048 | 0.035 | 4 | 1 | 5 | qwen3.8:27b -, gemma4:26b + |
| outside_code_share | 10 | 0.015 | 0.021 | 3 | 5 | 2 | qwen3.8:27b +, gemma4:26b + |
| outside_none_share | 10 | -0.063 | 0.043 | 3 | 0 | 7 | qwen3.8:27b -, gemma4:26b + |
| all_inside_share | 10 | 0.043 | 0.037 | 5 | 0 | 5 | qwen3.8:27b +, gemma4:26b - |

Difference by story, name_use:

| story | difference |
|---|---|
| BW-S2-001 | -0.033 |
| BW-S2-002 | -0.050 |
| BW-S2-005 | -0.031 |
| KC-S2-001 | +0.017 |
| KC-S2-002 | +0.083 |
| KC-S2-003 | +0.058 |
| KC-S2-005 | +0.017 |
| MT-ADV-002 | -0.008 |
| MT-ADV-003 | +0.039 |
| MT-ADV-004 | -0.033 |

Difference by story, outside_share:

| story | difference |
|---|---|
| BW-S2-001 | -0.067 |
| BW-S2-002 | +0.083 |
| BW-S2-005 | -0.000 |
| KC-S2-001 | +0.050 |
| KC-S2-002 | -0.214 |
| KC-S2-003 | -0.083 |
| KC-S2-005 | +0.028 |
| MT-ADV-002 | +0.033 |
| MT-ADV-003 | -0.067 |
| MT-ADV-004 | -0.242 |

## v1_no_token_rules against v0_old

| metric | stories | mean difference | standard error | up | equal | down | sign per model |
|---|---|---|---|---|---|---|---|
| failed_share | 10 | 0.000 | 0.000 | 0 | 10 | 0 | qwen3.8:27b 0, gemma4:26b 0 |
| name_use | 10 | 0.024 | 0.026 | 5 | 1 | 4 | qwen3.8:27b +, gemma4:26b + |
| n_with_name | 10 | 0.283 | 0.136 | 7 | 1 | 2 | qwen3.8:27b +, gemma4:26b + |
| n_requirements | 10 | 0.300 | 0.092 | 7 | 3 | 0 | qwen3.8:27b +, gemma4:26b + |
| outside_share | 10 | 0.065 | 0.057 | 6 | 0 | 4 | qwen3.8:27b +, gemma4:26b + |
| outside_code_share | 10 | 0.011 | 0.018 | 2 | 3 | 5 | qwen3.8:27b +, gemma4:26b + |
| outside_none_share | 10 | 0.054 | 0.056 | 6 | 0 | 4 | qwen3.8:27b +, gemma4:26b + |
| all_inside_share | 10 | -0.086 | 0.053 | 2 | 0 | 8 | qwen3.8:27b -, gemma4:26b - |

Difference by story, name_use:

| story | difference |
|---|---|
| BW-S2-001 | -0.100 |
| BW-S2-002 | -0.044 |
| BW-S2-005 | +0.025 |
| KC-S2-001 | +0.100 |
| KC-S2-002 | -0.039 |
| KC-S2-003 | +0.103 |
| KC-S2-005 | +0.167 |
| MT-ADV-002 | +0.067 |
| MT-ADV-003 | +0.000 |
| MT-ADV-004 | -0.033 |

Difference by story, outside_share:

| story | difference |
|---|---|
| BW-S2-001 | +0.133 |
| BW-S2-002 | +0.139 |
| BW-S2-005 | +0.086 |
| KC-S2-001 | +0.167 |
| KC-S2-002 | -0.069 |
| KC-S2-003 | -0.025 |
| KC-S2-005 | -0.011 |
| MT-ADV-002 | +0.433 |
| MT-ADV-003 | +0.056 |
| MT-ADV-004 | -0.258 |

## v1_no_examples against v0_old

| metric | stories | mean difference | standard error | up | equal | down | sign per model |
|---|---|---|---|---|---|---|---|
| failed_share | 10 | 0.000 | 0.000 | 0 | 10 | 0 | qwen3.8:27b 0, gemma4:26b 0 |
| name_use | 10 | 0.001 | 0.020 | 5 | 1 | 4 | qwen3.8:27b +, gemma4:26b - |
| n_with_name | 10 | 0.117 | 0.090 | 6 | 1 | 3 | qwen3.8:27b +, gemma4:26b + |
| n_requirements | 10 | 0.267 | 0.097 | 6 | 3 | 1 | qwen3.8:27b +, gemma4:26b + |
| outside_share | 10 | -0.052 | 0.029 | 2 | 1 | 7 | qwen3.8:27b -, gemma4:26b - |
| outside_code_share | 10 | 0.041 | 0.026 | 5 | 3 | 2 | qwen3.8:27b +, gemma4:26b + |
| outside_none_share | 10 | -0.094 | 0.032 | 2 | 1 | 7 | qwen3.8:27b -, gemma4:26b - |
| all_inside_share | 10 | 0.054 | 0.035 | 5 | 1 | 4 | qwen3.8:27b +, gemma4:26b + |

Difference by story, name_use:

| story | difference |
|---|---|
| BW-S2-001 | -0.083 |
| BW-S2-002 | -0.067 |
| BW-S2-005 | +0.003 |
| KC-S2-001 | +0.033 |
| KC-S2-002 | -0.050 |
| KC-S2-003 | +0.050 |
| KC-S2-005 | +0.122 |
| MT-ADV-002 | +0.033 |
| MT-ADV-003 | +0.000 |
| MT-ADV-004 | -0.033 |

Difference by story, outside_share:

| story | difference |
|---|---|
| BW-S2-001 | -0.006 |
| BW-S2-002 | -0.058 |
| BW-S2-005 | -0.047 |
| KC-S2-001 | +0.067 |
| KC-S2-002 | -0.014 |
| KC-S2-003 | -0.194 |
| KC-S2-005 | -0.094 |
| MT-ADV-002 | +0.000 |
| MT-ADV-003 | +0.039 |
| MT-ADV-004 | -0.214 |

## v1_format_rules against v0_old

| metric | stories | mean difference | standard error | up | equal | down | sign per model |
|---|---|---|---|---|---|---|---|
| failed_share | 10 | 0.000 | 0.000 | 0 | 10 | 0 | qwen3.8:27b 0, gemma4:26b 0 |
| name_use | 10 | 0.016 | 0.022 | 4 | 1 | 5 | qwen3.8:27b +, gemma4:26b + |
| n_with_name | 10 | 0.083 | 0.139 | 3 | 2 | 5 | qwen3.8:27b +, gemma4:26b + |
| n_requirements | 10 | 0.033 | 0.089 | 3 | 3 | 4 | qwen3.8:27b +, gemma4:26b + |
| outside_share | 10 | -0.091 | 0.039 | 2 | 0 | 8 | qwen3.8:27b -, gemma4:26b - |
| outside_code_share | 10 | 0.014 | 0.020 | 3 | 3 | 4 | qwen3.8:27b +, gemma4:26b + |
| outside_none_share | 10 | -0.106 | 0.054 | 3 | 0 | 7 | qwen3.8:27b -, gemma4:26b - |
| all_inside_share | 10 | 0.051 | 0.040 | 6 | 0 | 4 | qwen3.8:27b +, gemma4:26b + |

Difference by story, name_use:

| story | difference |
|---|---|
| BW-S2-001 | -0.050 |
| BW-S2-002 | -0.061 |
| BW-S2-005 | -0.031 |
| KC-S2-001 | +0.033 |
| KC-S2-002 | +0.000 |
| KC-S2-003 | +0.108 |
| KC-S2-005 | +0.139 |
| MT-ADV-002 | -0.025 |
| MT-ADV-003 | +0.083 |
| MT-ADV-004 | -0.033 |

Difference by story, outside_share:

| story | difference |
|---|---|
| BW-S2-001 | +0.050 |
| BW-S2-002 | -0.139 |
| BW-S2-005 | -0.225 |
| KC-S2-001 | -0.008 |
| KC-S2-002 | -0.111 |
| KC-S2-003 | -0.028 |
| KC-S2-005 | -0.133 |
| MT-ADV-002 | +0.075 |
| MT-ADV-003 | -0.067 |
| MT-ADV-004 | -0.325 |

## v1_quote_sources against v0_old

| metric | stories | mean difference | standard error | up | equal | down | sign per model |
|---|---|---|---|---|---|---|---|
| failed_share | 10 | 0.000 | 0.000 | 0 | 10 | 0 | qwen3.8:27b 0, gemma4:26b 0 |
| name_use | 10 | 0.003 | 0.024 | 4 | 0 | 6 | qwen3.8:27b +, gemma4:26b - |
| n_with_name | 10 | -0.000 | 0.131 | 3 | 4 | 3 | qwen3.8:27b +, gemma4:26b - |
| n_requirements | 10 | -0.017 | 0.072 | 4 | 2 | 4 | qwen3.8:27b 0, gemma4:26b - |
| outside_share | 10 | -0.130 | 0.040 | 1 | 0 | 9 | qwen3.8:27b -, gemma4:26b - |
| outside_code_share | 10 | 0.019 | 0.021 | 4 | 4 | 2 | qwen3.8:27b +, gemma4:26b + |
| outside_none_share | 10 | -0.149 | 0.051 | 1 | 0 | 9 | qwen3.8:27b -, gemma4:26b - |
| all_inside_share | 10 | 0.126 | 0.034 | 9 | 0 | 1 | qwen3.8:27b +, gemma4:26b + |

Difference by story, name_use:

| story | difference |
|---|---|
| BW-S2-001 | -0.058 |
| BW-S2-002 | -0.011 |
| BW-S2-005 | +0.011 |
| KC-S2-001 | +0.067 |
| KC-S2-002 | -0.139 |
| KC-S2-003 | +0.092 |
| KC-S2-005 | -0.011 |
| MT-ADV-002 | -0.011 |
| MT-ADV-003 | +0.122 |
| MT-ADV-004 | -0.033 |

Difference by story, outside_share:

| story | difference |
|---|---|
| BW-S2-001 | -0.017 |
| BW-S2-002 | -0.117 |
| BW-S2-005 | -0.200 |
| KC-S2-001 | +0.017 |
| KC-S2-002 | -0.203 |
| KC-S2-003 | -0.108 |
| KC-S2-005 | -0.006 |
| MT-ADV-002 | -0.039 |
| MT-ADV-003 | -0.250 |
| MT-ADV-004 | -0.375 |

## v1_minimal against v0_old

| metric | stories | mean difference | standard error | up | equal | down | sign per model |
|---|---|---|---|---|---|---|---|
| failed_share | 10 | 0.017 | 0.017 | 1 | 9 | 0 | qwen3.8:27b 0, gemma4:26b + |
| name_use | 10 | -0.003 | 0.042 | 4 | 0 | 6 | qwen3.8:27b +, gemma4:26b - |
| n_with_name | 10 | -0.050 | 0.214 | 3 | 1 | 6 | qwen3.8:27b +, gemma4:26b - |
| n_requirements | 10 | -0.167 | 0.114 | 1 | 4 | 5 | qwen3.8:27b +, gemma4:26b - |
| outside_share | 10 | -0.224 | 0.031 | 0 | 0 | 10 | qwen3.8:27b -, gemma4:26b - |
| outside_code_share | 10 | 0.013 | 0.038 | 3 | 3 | 4 | qwen3.8:27b +, gemma4:26b + |
| outside_none_share | 10 | -0.237 | 0.051 | 0 | 0 | 10 | qwen3.8:27b -, gemma4:26b - |
| all_inside_share | 10 | 0.093 | 0.049 | 8 | 0 | 2 | qwen3.8:27b +, gemma4:26b + |

Difference by story, name_use:

| story | difference |
|---|---|
| BW-S2-001 | -0.031 |
| BW-S2-002 | -0.061 |
| BW-S2-005 | +0.028 |
| KC-S2-001 | -0.033 |
| KC-S2-002 | -0.026 |
| KC-S2-003 | +0.275 |
| KC-S2-005 | +0.100 |
| MT-ADV-002 | +0.017 |
| MT-ADV-003 | -0.261 |
| MT-ADV-004 | -0.033 |

Difference by story, outside_share:

| story | difference |
|---|---|
| BW-S2-001 | -0.064 |
| BW-S2-002 | -0.111 |
| BW-S2-005 | -0.281 |
| KC-S2-001 | -0.267 |
| KC-S2-002 | -0.363 |
| KC-S2-003 | -0.206 |
| KC-S2-005 | -0.328 |
| MT-ADV-002 | -0.108 |
| MT-ADV-003 | -0.250 |
| MT-ADV-004 | -0.258 |

## v1_minimal_rules against v0_old

| metric | stories | mean difference | standard error | up | equal | down | sign per model |
|---|---|---|---|---|---|---|---|
| failed_share | 10 | 0.000 | 0.000 | 0 | 10 | 0 | qwen3.8:27b 0, gemma4:26b 0 |
| name_use | 10 | 0.016 | 0.045 | 4 | 1 | 5 | qwen3.8:27b +, gemma4:26b - |
| n_with_name | 10 | -0.033 | 0.198 | 4 | 0 | 6 | qwen3.8:27b +, gemma4:26b - |
| n_requirements | 10 | -0.450 | 0.199 | 2 | 2 | 6 | qwen3.8:27b -, gemma4:26b - |
| outside_share | 10 | -0.258 | 0.056 | 0 | 1 | 9 | qwen3.8:27b -, gemma4:26b - |
| outside_code_share | 10 | 0.006 | 0.044 | 2 | 5 | 3 | qwen3.8:27b +, gemma4:26b - |
| outside_none_share | 10 | -0.263 | 0.062 | 0 | 0 | 10 | qwen3.8:27b -, gemma4:26b - |
| all_inside_share | 10 | 0.143 | 0.054 | 8 | 0 | 2 | qwen3.8:27b +, gemma4:26b + |

Difference by story, name_use:

| story | difference |
|---|---|
| BW-S2-001 | +0.100 |
| BW-S2-002 | -0.089 |
| BW-S2-005 | +0.142 |
| KC-S2-001 | +0.000 |
| KC-S2-002 | -0.244 |
| KC-S2-003 | +0.242 |
| KC-S2-005 | +0.139 |
| MT-ADV-002 | -0.094 |
| MT-ADV-003 | -0.003 |
| MT-ADV-004 | -0.033 |

Difference by story, outside_share:

| story | difference |
|---|---|
| BW-S2-001 | -0.000 |
| BW-S2-002 | -0.239 |
| BW-S2-005 | -0.456 |
| KC-S2-001 | -0.075 |
| KC-S2-002 | -0.339 |
| KC-S2-003 | -0.458 |
| KC-S2-005 | -0.483 |
| MT-ADV-002 | -0.072 |
| MT-ADV-003 | -0.167 |
| MT-ADV-004 | -0.286 |

## Identifiers that the prompt of a version gives differently from v0_old

| version | story | model | identifier | direction |
|---|---|---|---|---|
| v1_minimal | KC-S2-005 | gemma4:26b | strict | v0_old gives it, this version does not |
| v1_minimal | KC-S2-005 | qwen3.8:27b | strict | v0_old gives it, this version does not |
| v1_minimal_rules | KC-S2-005 | gemma4:26b | strict | v0_old gives it, this version does not |
| v1_minimal_rules | KC-S2-005 | qwen3.8:27b | strict | v0_old gives it, this version does not |
| v1_no_examples | KC-S2-005 | gemma4:26b | strict | v0_old gives it, this version does not |
| v1_no_examples | KC-S2-005 | qwen3.8:27b | strict | v0_old gives it, this version does not |

The name measure uses the given set of v0_old for every version, so an identifier that v0_old gives in its examples is never counted as name use.

## Counts

| item | value |
|---|---|
| records (attempt lines) | 548 |
| failed attempt lines | 9 |
| parse retries | 6 |
| transport failed lines | 0 |
| transport retries made by the client | 0 |
| prompt tokens | 3013849 |
| completion tokens | 1036007 |
| cost (USD) | 1.5412860600000018 |

## Notes

- Script measures only. They show where names come from. They do not show whether a requirement is right. The judges do that.
- One fixed reference for every version: the documentation passages of the v0_old block, the story and the system text.
- Names from the code-search hits of the v0_old block count as outside. A version that drops or changes the hits changes the outside share by construction. So outside_share is split: outside_code_share (all outside names are in the v0_old code hits) and outside_none_share (an outside name is in no given text). Both texts are the same for every version.
- failed_share is the share of final failed generations (all attempts used) for each story and model. A failed generation has no requirement, so every other measure leaves it out. Read failed_share beside them.
- The standard error is over stories, not over requirements.
- No sentence in this file says that a version is better.
- The name measure uses the given set of v0_old for every version, so an identifier that v0_old gives in its examples is never counted as name use.
- Incomplete cell: v1_minimal on gemma4:26b has 29 good of 30 planned.
- Failed generations: v1_minimal on gemma4:26b has 1 final failed of 30 (by story: KC-S2-003 0.33).
