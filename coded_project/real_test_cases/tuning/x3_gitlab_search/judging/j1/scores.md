# Judging scores: round j1

Judges: final. Items: 252. Stories scored: 7.

## Versions

| version | model | S | G | U | net (S - U) |
|---|---|---|---|---|---|
| s1_both_3000 | qwen3.8:27b | 73.8% | 14.3% | 11.9% | 61.9% |
| s1_both_3000 | gemma4:26b | 76.2% | 23.8% | 0.0% | 76.2% |
| s1_both_3000 | all_models | 75.0% | 19.0% | 6.0% | 69.0% |
| s1_word_3000 | qwen3.8:27b | 78.6% | 14.3% | 7.1% | 71.4% |
| s1_word_3000 | gemma4:26b | 81.0% | 19.0% | 0.0% | 81.0% |
| s1_word_3000 | all_models | 79.8% | 16.7% | 3.6% | 76.2% |
| v3_pn_render_fact_hits | qwen3.8:27b | 69.0% | 28.6% | 2.4% | 66.7% |
| v3_pn_render_fact_hits | gemma4:26b | 85.7% | 14.3% | 0.0% | 85.7% |
| v3_pn_render_fact_hits | all_models | 77.4% | 21.4% | 1.2% | 76.2% |

## Failed generations (final, not in S, G or U)

| version | qwen3.8:27b | gemma4:26b |
|---|---|---|
| s1_both_3000 | 0 | 0 |
| s1_word_3000 | 0 | 0 |
| v3_pn_render_fact_hits | 0 | 0 |

## Each version against the baseline

| version | metric | stories | mean difference | SE | up | equal | down | sign by model |
|---|---|---|---|---|---|---|---|---|
| s1_both_3000 | u_share | 7 | 0.048 | 0.036 | 2 | 5 | 0 | qwen3.8:27b: +, gemma4:26b: 0 |
| s1_both_3000 | s_share | 7 | -0.024 | 0.104 | 2 | 2 | 3 | qwen3.8:27b: +, gemma4:26b: - |
| s1_both_3000 | g_share | 7 | -0.024 | 0.097 | 2 | 2 | 3 | qwen3.8:27b: -, gemma4:26b: + |
| s1_both_3000 | net | 7 | -0.071 | 0.121 | 2 | 1 | 4 | qwen3.8:27b: -, gemma4:26b: - |
| s1_word_3000 | u_share | 7 | 0.024 | 0.030 | 2 | 4 | 1 | qwen3.8:27b: +, gemma4:26b: 0 |
| s1_word_3000 | s_share | 7 | 0.024 | 0.116 | 3 | 1 | 3 | qwen3.8:27b: +, gemma4:26b: - |
| s1_word_3000 | g_share | 7 | -0.048 | 0.110 | 2 | 1 | 4 | qwen3.8:27b: -, gemma4:26b: + |
| s1_word_3000 | net | 7 | -0.000 | 0.129 | 3 | 0 | 4 | qwen3.8:27b: +, gemma4:26b: - |

## Differences by story

| version | metric | story | difference |
|---|---|---|---|
| s1_both_3000 | u_share | GL-US-001 | 0.083 |
| s1_both_3000 | u_share | GL-US-002 | 0.250 |
| s1_both_3000 | u_share | GL-US-003 | 0.000 |
| s1_both_3000 | u_share | GL-US-004 | 0.000 |
| s1_both_3000 | u_share | GL-US-005 | 0.000 |
| s1_both_3000 | u_share | GL-US-006 | 0.000 |
| s1_both_3000 | u_share | GL-US-008 | 0.000 |
| s1_both_3000 | s_share | GL-US-001 | 0.000 |
| s1_both_3000 | s_share | GL-US-002 | -0.250 |
| s1_both_3000 | s_share | GL-US-003 | 0.000 |
| s1_both_3000 | s_share | GL-US-004 | -0.333 |
| s1_both_3000 | s_share | GL-US-005 | 0.083 |
| s1_both_3000 | s_share | GL-US-006 | 0.500 |
| s1_both_3000 | s_share | GL-US-008 | -0.167 |
| s1_both_3000 | g_share | GL-US-001 | -0.083 |
| s1_both_3000 | g_share | GL-US-002 | 0.000 |
| s1_both_3000 | g_share | GL-US-003 | 0.000 |
| s1_both_3000 | g_share | GL-US-004 | 0.333 |
| s1_both_3000 | g_share | GL-US-005 | -0.083 |
| s1_both_3000 | g_share | GL-US-006 | -0.500 |
| s1_both_3000 | g_share | GL-US-008 | 0.167 |
| s1_both_3000 | net | GL-US-001 | -0.083 |
| s1_both_3000 | net | GL-US-002 | -0.500 |
| s1_both_3000 | net | GL-US-003 | 0.000 |
| s1_both_3000 | net | GL-US-004 | -0.333 |
| s1_both_3000 | net | GL-US-005 | 0.083 |
| s1_both_3000 | net | GL-US-006 | 0.500 |
| s1_both_3000 | net | GL-US-008 | -0.167 |
| s1_word_3000 | u_share | GL-US-001 | 0.000 |
| s1_word_3000 | u_share | GL-US-002 | 0.167 |
| s1_word_3000 | u_share | GL-US-003 | 0.000 |
| s1_word_3000 | u_share | GL-US-004 | 0.000 |
| s1_word_3000 | u_share | GL-US-005 | 0.083 |
| s1_word_3000 | u_share | GL-US-006 | 0.000 |
| s1_word_3000 | u_share | GL-US-008 | -0.083 |
| s1_word_3000 | s_share | GL-US-001 | -0.417 |
| s1_word_3000 | s_share | GL-US-002 | -0.167 |
| s1_word_3000 | s_share | GL-US-003 | -0.167 |
| s1_word_3000 | s_share | GL-US-004 | 0.250 |
| s1_word_3000 | s_share | GL-US-005 | 0.000 |
| s1_word_3000 | s_share | GL-US-006 | 0.500 |
| s1_word_3000 | s_share | GL-US-008 | 0.167 |
| s1_word_3000 | g_share | GL-US-001 | 0.417 |
| s1_word_3000 | g_share | GL-US-002 | 0.000 |
| s1_word_3000 | g_share | GL-US-003 | 0.167 |
| s1_word_3000 | g_share | GL-US-004 | -0.250 |
| s1_word_3000 | g_share | GL-US-005 | -0.083 |
| s1_word_3000 | g_share | GL-US-006 | -0.500 |
| s1_word_3000 | g_share | GL-US-008 | -0.083 |
| s1_word_3000 | net | GL-US-001 | -0.417 |
| s1_word_3000 | net | GL-US-002 | -0.333 |
| s1_word_3000 | net | GL-US-003 | -0.167 |
| s1_word_3000 | net | GL-US-004 | 0.250 |
| s1_word_3000 | net | GL-US-005 | -0.083 |
| s1_word_3000 | net | GL-US-006 | 0.500 |
| s1_word_3000 | net | GL-US-008 | 0.250 |

## Agreement of the judges

Only one judge: no agreement.

## Kinds of U

| version | none | unsupported_detail | wrong_purpose_or_case | name_not_found | wrong_fact | wrong_name_form | not_usable | items with doubt |
|---|---|---|---|---|---|---|---|---|
| s1_both_3000 | 0.00 | 3.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 9 |
| s1_word_3000 | 0.00 | 1.00 | 0.00 | 1.00 | 1.00 | 0.00 | 0.00 | 10 |
| v3_pn_render_fact_hits | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 | 7 |

## Notes

- The judges are AI models. The numbers are exploratory.
- The standard error is over stories.
- No sentence in this file says that a version is better.
- Only one judge, so there is no agreement.
