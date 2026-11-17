# Judging scores: round j1

Judges: final. Items: 288. Stories scored: 8.

## Versions

| version | model | S | G | U | net (S - U) |
|---|---|---|---|---|---|
| s1_both_3000 | qwen3.8:27b | 66.7% | 33.3% | 0.0% | 66.7% |
| s1_both_3000 | gemma4:26b | 47.9% | 52.1% | 0.0% | 47.9% |
| s1_both_3000 | all_models | 57.3% | 42.7% | 0.0% | 57.3% |
| s1_word_3000 | qwen3.8:27b | 66.7% | 25.0% | 8.3% | 58.3% |
| s1_word_3000 | gemma4:26b | 62.5% | 37.5% | 0.0% | 62.5% |
| s1_word_3000 | all_models | 64.6% | 31.2% | 4.2% | 60.4% |
| v3_pn_render_fact_hits | qwen3.8:27b | 56.2% | 41.7% | 2.1% | 54.2% |
| v3_pn_render_fact_hits | gemma4:26b | 56.2% | 43.8% | 0.0% | 56.2% |
| v3_pn_render_fact_hits | all_models | 56.2% | 42.7% | 1.0% | 55.2% |

## Failed generations (final, not in S, G or U)

| version | qwen3.8:27b | gemma4:26b |
|---|---|---|
| s1_both_3000 | 0 | 0 |
| s1_word_3000 | 0 | 0 |
| v3_pn_render_fact_hits | 0 | 0 |

## Each version against the baseline

| version | metric | stories | mean difference | SE | up | equal | down | sign by model |
|---|---|---|---|---|---|---|---|---|
| s1_both_3000 | u_share | 8 | -0.010 | 0.010 | 0 | 7 | 1 | qwen3.8:27b: -, gemma4:26b: 0 |
| s1_both_3000 | s_share | 8 | 0.010 | 0.043 | 3 | 2 | 3 | qwen3.8:27b: +, gemma4:26b: - |
| s1_both_3000 | g_share | 8 | -0.000 | 0.045 | 4 | 1 | 3 | qwen3.8:27b: -, gemma4:26b: + |
| s1_both_3000 | net | 8 | 0.021 | 0.044 | 4 | 1 | 3 | qwen3.8:27b: +, gemma4:26b: - |
| s1_word_3000 | u_share | 8 | 0.031 | 0.027 | 3 | 4 | 1 | qwen3.8:27b: +, gemma4:26b: 0 |
| s1_word_3000 | s_share | 8 | 0.083 | 0.069 | 4 | 2 | 2 | qwen3.8:27b: +, gemma4:26b: + |
| s1_word_3000 | g_share | 8 | -0.115 | 0.077 | 3 | 1 | 4 | qwen3.8:27b: -, gemma4:26b: - |
| s1_word_3000 | net | 8 | 0.052 | 0.070 | 4 | 2 | 2 | qwen3.8:27b: +, gemma4:26b: + |

## Differences by story

| version | metric | story | difference |
|---|---|---|---|
| s1_both_3000 | u_share | BW-US-001 | 0.000 |
| s1_both_3000 | u_share | BW-US-002 | 0.000 |
| s1_both_3000 | u_share | BW-US-003 | -0.083 |
| s1_both_3000 | u_share | BW-US-004 | 0.000 |
| s1_both_3000 | u_share | BW-US-005 | 0.000 |
| s1_both_3000 | u_share | BW-US-006 | 0.000 |
| s1_both_3000 | u_share | BW-US-007 | 0.000 |
| s1_both_3000 | u_share | BW-US-008 | 0.000 |
| s1_both_3000 | s_share | BW-US-001 | -0.167 |
| s1_both_3000 | s_share | BW-US-002 | 0.000 |
| s1_both_3000 | s_share | BW-US-003 | 0.000 |
| s1_both_3000 | s_share | BW-US-004 | -0.083 |
| s1_both_3000 | s_share | BW-US-005 | 0.167 |
| s1_both_3000 | s_share | BW-US-006 | -0.083 |
| s1_both_3000 | s_share | BW-US-007 | 0.083 |
| s1_both_3000 | s_share | BW-US-008 | 0.167 |
| s1_both_3000 | g_share | BW-US-001 | 0.167 |
| s1_both_3000 | g_share | BW-US-002 | 0.000 |
| s1_both_3000 | g_share | BW-US-003 | 0.083 |
| s1_both_3000 | g_share | BW-US-004 | 0.083 |
| s1_both_3000 | g_share | BW-US-005 | -0.167 |
| s1_both_3000 | g_share | BW-US-006 | 0.083 |
| s1_both_3000 | g_share | BW-US-007 | -0.083 |
| s1_both_3000 | g_share | BW-US-008 | -0.167 |
| s1_both_3000 | net | BW-US-001 | -0.167 |
| s1_both_3000 | net | BW-US-002 | 0.000 |
| s1_both_3000 | net | BW-US-003 | 0.083 |
| s1_both_3000 | net | BW-US-004 | -0.083 |
| s1_both_3000 | net | BW-US-005 | 0.167 |
| s1_both_3000 | net | BW-US-006 | -0.083 |
| s1_both_3000 | net | BW-US-007 | 0.083 |
| s1_both_3000 | net | BW-US-008 | 0.167 |
| s1_word_3000 | u_share | BW-US-001 | 0.000 |
| s1_word_3000 | u_share | BW-US-002 | 0.000 |
| s1_word_3000 | u_share | BW-US-003 | -0.083 |
| s1_word_3000 | u_share | BW-US-004 | 0.000 |
| s1_word_3000 | u_share | BW-US-005 | 0.167 |
| s1_word_3000 | u_share | BW-US-006 | 0.083 |
| s1_word_3000 | u_share | BW-US-007 | 0.000 |
| s1_word_3000 | u_share | BW-US-008 | 0.083 |
| s1_word_3000 | s_share | BW-US-001 | -0.167 |
| s1_word_3000 | s_share | BW-US-002 | 0.000 |
| s1_word_3000 | s_share | BW-US-003 | 0.000 |
| s1_word_3000 | s_share | BW-US-004 | 0.250 |
| s1_word_3000 | s_share | BW-US-005 | 0.167 |
| s1_word_3000 | s_share | BW-US-006 | -0.167 |
| s1_word_3000 | s_share | BW-US-007 | 0.333 |
| s1_word_3000 | s_share | BW-US-008 | 0.250 |
| s1_word_3000 | g_share | BW-US-001 | 0.167 |
| s1_word_3000 | g_share | BW-US-002 | 0.000 |
| s1_word_3000 | g_share | BW-US-003 | 0.083 |
| s1_word_3000 | g_share | BW-US-004 | -0.250 |
| s1_word_3000 | g_share | BW-US-005 | -0.333 |
| s1_word_3000 | g_share | BW-US-006 | 0.083 |
| s1_word_3000 | g_share | BW-US-007 | -0.333 |
| s1_word_3000 | g_share | BW-US-008 | -0.333 |
| s1_word_3000 | net | BW-US-001 | -0.167 |
| s1_word_3000 | net | BW-US-002 | 0.000 |
| s1_word_3000 | net | BW-US-003 | 0.083 |
| s1_word_3000 | net | BW-US-004 | 0.250 |
| s1_word_3000 | net | BW-US-005 | 0.000 |
| s1_word_3000 | net | BW-US-006 | -0.250 |
| s1_word_3000 | net | BW-US-007 | 0.333 |
| s1_word_3000 | net | BW-US-008 | 0.167 |

## Agreement of the judges

Only one judge: no agreement.

## Kinds of U

| version | none | unsupported_detail | wrong_purpose_or_case | name_not_found | wrong_fact | wrong_name_form | not_usable | items with doubt |
|---|---|---|---|---|---|---|---|---|
| s1_both_3000 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 8 |
| s1_word_3000 | 0.00 | 3.00 | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 | 14 |
| v3_pn_render_fact_hits | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 12 |

## Notes

- The judges are AI models. The numbers are exploratory.
- The standard error is over stories.
- No sentence in this file says that a version is better.
- Only one judge, so there is no agreement.
