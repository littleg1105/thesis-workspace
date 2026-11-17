# Judging scores: round j1

Judges: final. Items: 288. Stories scored: 8.

## Versions

| version | model | S | G | U | net (S - U) |
|---|---|---|---|---|---|
| s1_both_3000 | qwen3.8:27b | 77.1% | 18.8% | 4.2% | 72.9% |
| s1_both_3000 | gemma4:26b | 72.9% | 27.1% | 0.0% | 72.9% |
| s1_both_3000 | all_models | 75.0% | 22.9% | 2.1% | 72.9% |
| s1_word_3000 | qwen3.8:27b | 72.9% | 14.6% | 12.5% | 60.4% |
| s1_word_3000 | gemma4:26b | 70.8% | 29.2% | 0.0% | 70.8% |
| s1_word_3000 | all_models | 71.9% | 21.9% | 6.2% | 65.6% |
| v3_pn_render_fact_hits | qwen3.8:27b | 60.4% | 37.5% | 2.1% | 58.3% |
| v3_pn_render_fact_hits | gemma4:26b | 47.9% | 52.1% | 0.0% | 47.9% |
| v3_pn_render_fact_hits | all_models | 54.2% | 44.8% | 1.0% | 53.1% |

## Failed generations (final, not in S, G or U)

| version | qwen3.8:27b | gemma4:26b |
|---|---|---|
| s1_both_3000 | 0 | 0 |
| s1_word_3000 | 0 | 0 |
| v3_pn_render_fact_hits | 0 | 0 |

## Each version against the baseline

| version | metric | stories | mean difference | SE | up | equal | down | sign by model |
|---|---|---|---|---|---|---|---|---|
| s1_both_3000 | u_share | 8 | 0.010 | 0.010 | 1 | 7 | 0 | qwen3.8:27b: +, gemma4:26b: 0 |
| s1_both_3000 | s_share | 8 | 0.208 | 0.098 | 6 | 0 | 2 | qwen3.8:27b: +, gemma4:26b: + |
| s1_both_3000 | g_share | 8 | -0.219 | 0.100 | 2 | 0 | 6 | qwen3.8:27b: -, gemma4:26b: - |
| s1_both_3000 | net | 8 | 0.198 | 0.098 | 6 | 0 | 2 | qwen3.8:27b: +, gemma4:26b: + |
| s1_word_3000 | u_share | 8 | 0.052 | 0.022 | 4 | 4 | 0 | qwen3.8:27b: +, gemma4:26b: 0 |
| s1_word_3000 | s_share | 8 | 0.177 | 0.085 | 5 | 1 | 2 | qwen3.8:27b: +, gemma4:26b: + |
| s1_word_3000 | g_share | 8 | -0.229 | 0.083 | 1 | 1 | 6 | qwen3.8:27b: -, gemma4:26b: - |
| s1_word_3000 | net | 8 | 0.125 | 0.093 | 4 | 1 | 3 | qwen3.8:27b: +, gemma4:26b: + |

## Differences by story

| version | metric | story | difference |
|---|---|---|---|
| s1_both_3000 | u_share | KC-US-001 | 0.000 |
| s1_both_3000 | u_share | KC-US-002 | 0.000 |
| s1_both_3000 | u_share | KC-US-003 | 0.000 |
| s1_both_3000 | u_share | KC-US-004 | 0.000 |
| s1_both_3000 | u_share | KC-US-005 | 0.083 |
| s1_both_3000 | u_share | KC-US-006 | 0.000 |
| s1_both_3000 | u_share | KC-US-007 | 0.000 |
| s1_both_3000 | u_share | KC-US-008 | 0.000 |
| s1_both_3000 | s_share | KC-US-001 | 0.667 |
| s1_both_3000 | s_share | KC-US-002 | -0.083 |
| s1_both_3000 | s_share | KC-US-003 | 0.250 |
| s1_both_3000 | s_share | KC-US-004 | -0.167 |
| s1_both_3000 | s_share | KC-US-005 | 0.250 |
| s1_both_3000 | s_share | KC-US-006 | 0.500 |
| s1_both_3000 | s_share | KC-US-007 | 0.167 |
| s1_both_3000 | s_share | KC-US-008 | 0.083 |
| s1_both_3000 | g_share | KC-US-001 | -0.667 |
| s1_both_3000 | g_share | KC-US-002 | 0.083 |
| s1_both_3000 | g_share | KC-US-003 | -0.250 |
| s1_both_3000 | g_share | KC-US-004 | 0.167 |
| s1_both_3000 | g_share | KC-US-005 | -0.333 |
| s1_both_3000 | g_share | KC-US-006 | -0.500 |
| s1_both_3000 | g_share | KC-US-007 | -0.167 |
| s1_both_3000 | g_share | KC-US-008 | -0.083 |
| s1_both_3000 | net | KC-US-001 | 0.667 |
| s1_both_3000 | net | KC-US-002 | -0.083 |
| s1_both_3000 | net | KC-US-003 | 0.250 |
| s1_both_3000 | net | KC-US-004 | -0.167 |
| s1_both_3000 | net | KC-US-005 | 0.167 |
| s1_both_3000 | net | KC-US-006 | 0.500 |
| s1_both_3000 | net | KC-US-007 | 0.167 |
| s1_both_3000 | net | KC-US-008 | 0.083 |
| s1_word_3000 | u_share | KC-US-001 | 0.083 |
| s1_word_3000 | u_share | KC-US-002 | 0.000 |
| s1_word_3000 | u_share | KC-US-003 | 0.000 |
| s1_word_3000 | u_share | KC-US-004 | 0.000 |
| s1_word_3000 | u_share | KC-US-005 | 0.083 |
| s1_word_3000 | u_share | KC-US-006 | 0.000 |
| s1_word_3000 | u_share | KC-US-007 | 0.083 |
| s1_word_3000 | u_share | KC-US-008 | 0.167 |
| s1_word_3000 | s_share | KC-US-001 | 0.583 |
| s1_word_3000 | s_share | KC-US-002 | -0.083 |
| s1_word_3000 | s_share | KC-US-003 | 0.250 |
| s1_word_3000 | s_share | KC-US-004 | 0.250 |
| s1_word_3000 | s_share | KC-US-005 | 0.083 |
| s1_word_3000 | s_share | KC-US-006 | 0.417 |
| s1_word_3000 | s_share | KC-US-007 | -0.083 |
| s1_word_3000 | s_share | KC-US-008 | -0.000 |
| s1_word_3000 | g_share | KC-US-001 | -0.667 |
| s1_word_3000 | g_share | KC-US-002 | 0.083 |
| s1_word_3000 | g_share | KC-US-003 | -0.250 |
| s1_word_3000 | g_share | KC-US-004 | -0.250 |
| s1_word_3000 | g_share | KC-US-005 | -0.167 |
| s1_word_3000 | g_share | KC-US-006 | -0.417 |
| s1_word_3000 | g_share | KC-US-007 | 0.000 |
| s1_word_3000 | g_share | KC-US-008 | -0.167 |
| s1_word_3000 | net | KC-US-001 | 0.500 |
| s1_word_3000 | net | KC-US-002 | -0.083 |
| s1_word_3000 | net | KC-US-003 | 0.250 |
| s1_word_3000 | net | KC-US-004 | 0.250 |
| s1_word_3000 | net | KC-US-005 | 0.000 |
| s1_word_3000 | net | KC-US-006 | 0.417 |
| s1_word_3000 | net | KC-US-007 | -0.167 |
| s1_word_3000 | net | KC-US-008 | -0.167 |

## Agreement of the judges

Only one judge: no agreement.

## Kinds of U

| version | none | unsupported_detail | wrong_purpose_or_case | name_not_found | wrong_fact | wrong_name_form | not_usable | items with doubt |
|---|---|---|---|---|---|---|---|---|
| s1_both_3000 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 8 |
| s1_word_3000 | 0.00 | 1.00 | 3.00 | 0.00 | 0.00 | 2.00 | 0.00 | 9 |
| v3_pn_render_fact_hits | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 | 6 |

## Notes

- The judges are AI models. The numbers are exploratory.
- The standard error is over stories.
- No sentence in this file says that a version is better.
- Only one judge, so there is no agreement.
