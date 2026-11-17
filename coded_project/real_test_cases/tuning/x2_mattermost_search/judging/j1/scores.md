# Judging scores: round j1

Judges: final. Items: 288. Stories scored: 8.

## Versions

| version | model | S | G | U | net (S - U) |
|---|---|---|---|---|---|
| s1_both_3000 | qwen3.8:27b | 79.2% | 14.6% | 6.2% | 72.9% |
| s1_both_3000 | gemma4:26b | 79.2% | 20.8% | 0.0% | 79.2% |
| s1_both_3000 | all_models | 79.2% | 17.7% | 3.1% | 76.0% |
| s1_word_3000 | qwen3.8:27b | 77.1% | 18.8% | 4.2% | 72.9% |
| s1_word_3000 | gemma4:26b | 85.4% | 12.5% | 2.1% | 83.3% |
| s1_word_3000 | all_models | 81.2% | 15.6% | 3.1% | 78.1% |
| v3_pn_render_fact_hits | qwen3.8:27b | 66.7% | 22.9% | 10.4% | 56.2% |
| v3_pn_render_fact_hits | gemma4:26b | 79.2% | 20.8% | 0.0% | 79.2% |
| v3_pn_render_fact_hits | all_models | 72.9% | 21.9% | 5.2% | 67.7% |

## Failed generations (final, not in S, G or U)

| version | qwen3.8:27b | gemma4:26b |
|---|---|---|
| s1_both_3000 | 0 | 0 |
| s1_word_3000 | 0 | 0 |
| v3_pn_render_fact_hits | 0 | 0 |

## Each version against the baseline

| version | metric | stories | mean difference | SE | up | equal | down | sign by model |
|---|---|---|---|---|---|---|---|---|
| s1_both_3000 | u_share | 8 | -0.021 | 0.034 | 2 | 4 | 2 | qwen3.8:27b: -, gemma4:26b: 0 |
| s1_both_3000 | s_share | 8 | 0.062 | 0.060 | 5 | 1 | 2 | qwen3.8:27b: +, gemma4:26b: 0 |
| s1_both_3000 | g_share | 8 | -0.042 | 0.042 | 2 | 1 | 5 | qwen3.8:27b: -, gemma4:26b: 0 |
| s1_both_3000 | net | 8 | 0.083 | 0.089 | 5 | 0 | 3 | qwen3.8:27b: +, gemma4:26b: 0 |
| s1_word_3000 | u_share | 8 | -0.021 | 0.030 | 2 | 3 | 3 | qwen3.8:27b: -, gemma4:26b: + |
| s1_word_3000 | s_share | 8 | 0.083 | 0.077 | 6 | 0 | 2 | qwen3.8:27b: +, gemma4:26b: + |
| s1_word_3000 | g_share | 8 | -0.062 | 0.064 | 1 | 2 | 5 | qwen3.8:27b: -, gemma4:26b: - |
| s1_word_3000 | net | 8 | 0.104 | 0.098 | 5 | 1 | 2 | qwen3.8:27b: +, gemma4:26b: + |

## Differences by story

| version | metric | story | difference |
|---|---|---|---|
| s1_both_3000 | u_share | MM-US-001 | 0.083 |
| s1_both_3000 | u_share | MM-US-002 | 0.000 |
| s1_both_3000 | u_share | MM-US-003 | 0.000 |
| s1_both_3000 | u_share | MM-US-004 | 0.000 |
| s1_both_3000 | u_share | MM-US-005 | 0.083 |
| s1_both_3000 | u_share | MM-US-006 | -0.167 |
| s1_both_3000 | u_share | MM-US-007 | 0.000 |
| s1_both_3000 | u_share | MM-US-008 | -0.167 |
| s1_both_3000 | s_share | MM-US-001 | -0.167 |
| s1_both_3000 | s_share | MM-US-002 | 0.083 |
| s1_both_3000 | s_share | MM-US-003 | 0.083 |
| s1_both_3000 | s_share | MM-US-004 | -0.167 |
| s1_both_3000 | s_share | MM-US-005 | 0.000 |
| s1_both_3000 | s_share | MM-US-006 | 0.167 |
| s1_both_3000 | s_share | MM-US-007 | 0.167 |
| s1_both_3000 | s_share | MM-US-008 | 0.333 |
| s1_both_3000 | g_share | MM-US-001 | 0.083 |
| s1_both_3000 | g_share | MM-US-002 | -0.083 |
| s1_both_3000 | g_share | MM-US-003 | -0.083 |
| s1_both_3000 | g_share | MM-US-004 | 0.167 |
| s1_both_3000 | g_share | MM-US-005 | -0.083 |
| s1_both_3000 | g_share | MM-US-006 | 0.000 |
| s1_both_3000 | g_share | MM-US-007 | -0.167 |
| s1_both_3000 | g_share | MM-US-008 | -0.167 |
| s1_both_3000 | net | MM-US-001 | -0.250 |
| s1_both_3000 | net | MM-US-002 | 0.083 |
| s1_both_3000 | net | MM-US-003 | 0.083 |
| s1_both_3000 | net | MM-US-004 | -0.167 |
| s1_both_3000 | net | MM-US-005 | -0.083 |
| s1_both_3000 | net | MM-US-006 | 0.333 |
| s1_both_3000 | net | MM-US-007 | 0.167 |
| s1_both_3000 | net | MM-US-008 | 0.500 |
| s1_word_3000 | u_share | MM-US-001 | 0.000 |
| s1_word_3000 | u_share | MM-US-002 | 0.083 |
| s1_word_3000 | u_share | MM-US-003 | 0.000 |
| s1_word_3000 | u_share | MM-US-004 | 0.000 |
| s1_word_3000 | u_share | MM-US-005 | -0.083 |
| s1_word_3000 | u_share | MM-US-006 | -0.083 |
| s1_word_3000 | u_share | MM-US-007 | 0.083 |
| s1_word_3000 | u_share | MM-US-008 | -0.167 |
| s1_word_3000 | s_share | MM-US-001 | -0.333 |
| s1_word_3000 | s_share | MM-US-002 | -0.083 |
| s1_word_3000 | s_share | MM-US-003 | 0.083 |
| s1_word_3000 | s_share | MM-US-004 | 0.167 |
| s1_word_3000 | s_share | MM-US-005 | 0.333 |
| s1_word_3000 | s_share | MM-US-006 | 0.083 |
| s1_word_3000 | s_share | MM-US-007 | 0.083 |
| s1_word_3000 | s_share | MM-US-008 | 0.333 |
| s1_word_3000 | g_share | MM-US-001 | 0.333 |
| s1_word_3000 | g_share | MM-US-002 | 0.000 |
| s1_word_3000 | g_share | MM-US-003 | -0.083 |
| s1_word_3000 | g_share | MM-US-004 | -0.167 |
| s1_word_3000 | g_share | MM-US-005 | -0.250 |
| s1_word_3000 | g_share | MM-US-006 | 0.000 |
| s1_word_3000 | g_share | MM-US-007 | -0.167 |
| s1_word_3000 | g_share | MM-US-008 | -0.167 |
| s1_word_3000 | net | MM-US-001 | -0.333 |
| s1_word_3000 | net | MM-US-002 | -0.167 |
| s1_word_3000 | net | MM-US-003 | 0.083 |
| s1_word_3000 | net | MM-US-004 | 0.167 |
| s1_word_3000 | net | MM-US-005 | 0.417 |
| s1_word_3000 | net | MM-US-006 | 0.167 |
| s1_word_3000 | net | MM-US-007 | 0.000 |
| s1_word_3000 | net | MM-US-008 | 0.500 |

## Agreement of the judges

Only one judge: no agreement.

## Kinds of U

| version | none | unsupported_detail | wrong_purpose_or_case | name_not_found | wrong_fact | wrong_name_form | not_usable | items with doubt |
|---|---|---|---|---|---|---|---|---|
| s1_both_3000 | 0.00 | 1.00 | 2.00 | 0.00 | 0.00 | 0.00 | 0.00 | 3 |
| s1_word_3000 | 0.00 | 0.00 | 0.00 | 1.00 | 2.00 | 0.00 | 0.00 | 4 |
| v3_pn_render_fact_hits | 0.00 | 0.00 | 2.00 | 0.00 | 2.00 | 1.00 | 0.00 | 7 |

## Notes

- The judges are AI models. The numbers are exploratory.
- The standard error is over stories.
- No sentence in this file says that a version is better.
- Only one judge, so there is no agreement.
