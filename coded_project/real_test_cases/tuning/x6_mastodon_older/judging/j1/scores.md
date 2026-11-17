# Judging scores: round j1

Judges: final. Items: 252. Stories scored: 7.

## Versions

| version | model | S | G | U | net (S - U) |
|---|---|---|---|---|---|
| s1_both_3000 | qwen3.8:27b | 88.1% | 4.8% | 7.1% | 81.0% |
| s1_both_3000 | gemma4:26b | 90.5% | 9.5% | 0.0% | 90.5% |
| s1_both_3000 | all_models | 89.3% | 7.1% | 3.6% | 85.7% |
| s1_word_3000 | qwen3.8:27b | 88.1% | 11.9% | 0.0% | 88.1% |
| s1_word_3000 | gemma4:26b | 81.0% | 19.0% | 0.0% | 81.0% |
| s1_word_3000 | all_models | 84.5% | 15.5% | 0.0% | 84.5% |
| v3_pn_render_fact_hits | qwen3.8:27b | 71.4% | 28.6% | 0.0% | 71.4% |
| v3_pn_render_fact_hits | gemma4:26b | 73.8% | 26.2% | 0.0% | 73.8% |
| v3_pn_render_fact_hits | all_models | 72.6% | 27.4% | 0.0% | 72.6% |

## Failed generations (final, not in S, G or U)

| version | qwen3.8:27b | gemma4:26b |
|---|---|---|
| s1_both_3000 | 0 | 0 |
| s1_word_3000 | 0 | 0 |
| v3_pn_render_fact_hits | 0 | 0 |

## Each version against the baseline

| version | metric | stories | mean difference | SE | up | equal | down | sign by model |
|---|---|---|---|---|---|---|---|---|
| s1_both_3000 | u_share | 7 | 0.036 | 0.025 | 2 | 5 | 0 | qwen3.8:27b: +, gemma4:26b: 0 |
| s1_both_3000 | s_share | 7 | 0.167 | 0.127 | 5 | 1 | 1 | qwen3.8:27b: +, gemma4:26b: + |
| s1_both_3000 | g_share | 7 | -0.202 | 0.120 | 0 | 1 | 6 | qwen3.8:27b: -, gemma4:26b: - |
| s1_both_3000 | net | 7 | 0.131 | 0.138 | 4 | 2 | 1 | qwen3.8:27b: +, gemma4:26b: + |
| s1_word_3000 | u_share | 7 | 0.000 | 0.000 | 0 | 7 | 0 | qwen3.8:27b: 0, gemma4:26b: 0 |
| s1_word_3000 | s_share | 7 | 0.119 | 0.152 | 2 | 2 | 3 | qwen3.8:27b: +, gemma4:26b: + |
| s1_word_3000 | g_share | 7 | -0.119 | 0.152 | 3 | 2 | 2 | qwen3.8:27b: -, gemma4:26b: - |
| s1_word_3000 | net | 7 | 0.119 | 0.152 | 2 | 2 | 3 | qwen3.8:27b: +, gemma4:26b: + |

## Differences by story

| version | metric | story | difference |
|---|---|---|---|
| s1_both_3000 | u_share | MT-US-001 | 0.000 |
| s1_both_3000 | u_share | MT-US-002 | 0.000 |
| s1_both_3000 | u_share | MT-US-003 | 0.000 |
| s1_both_3000 | u_share | MT-US-005 | 0.083 |
| s1_both_3000 | u_share | MT-US-006 | 0.167 |
| s1_both_3000 | u_share | MT-US-007 | 0.000 |
| s1_both_3000 | u_share | MT-US-008 | 0.000 |
| s1_both_3000 | s_share | MT-US-001 | 0.917 |
| s1_both_3000 | s_share | MT-US-002 | 0.083 |
| s1_both_3000 | s_share | MT-US-003 | 0.000 |
| s1_both_3000 | s_share | MT-US-005 | 0.083 |
| s1_both_3000 | s_share | MT-US-006 | -0.083 |
| s1_both_3000 | s_share | MT-US-007 | 0.083 |
| s1_both_3000 | s_share | MT-US-008 | 0.083 |
| s1_both_3000 | g_share | MT-US-001 | -0.917 |
| s1_both_3000 | g_share | MT-US-002 | -0.083 |
| s1_both_3000 | g_share | MT-US-003 | 0.000 |
| s1_both_3000 | g_share | MT-US-005 | -0.167 |
| s1_both_3000 | g_share | MT-US-006 | -0.083 |
| s1_both_3000 | g_share | MT-US-007 | -0.083 |
| s1_both_3000 | g_share | MT-US-008 | -0.083 |
| s1_both_3000 | net | MT-US-001 | 0.917 |
| s1_both_3000 | net | MT-US-002 | 0.083 |
| s1_both_3000 | net | MT-US-003 | 0.000 |
| s1_both_3000 | net | MT-US-005 | 0.000 |
| s1_both_3000 | net | MT-US-006 | -0.250 |
| s1_both_3000 | net | MT-US-007 | 0.083 |
| s1_both_3000 | net | MT-US-008 | 0.083 |
| s1_word_3000 | u_share | MT-US-001 | 0.000 |
| s1_word_3000 | u_share | MT-US-002 | 0.000 |
| s1_word_3000 | u_share | MT-US-003 | 0.000 |
| s1_word_3000 | u_share | MT-US-005 | 0.000 |
| s1_word_3000 | u_share | MT-US-006 | 0.000 |
| s1_word_3000 | u_share | MT-US-007 | 0.000 |
| s1_word_3000 | u_share | MT-US-008 | 0.000 |
| s1_word_3000 | s_share | MT-US-001 | 1.000 |
| s1_word_3000 | s_share | MT-US-002 | 0.167 |
| s1_word_3000 | s_share | MT-US-003 | 0.000 |
| s1_word_3000 | s_share | MT-US-005 | -0.167 |
| s1_word_3000 | s_share | MT-US-006 | -0.083 |
| s1_word_3000 | s_share | MT-US-007 | -0.083 |
| s1_word_3000 | s_share | MT-US-008 | 0.000 |
| s1_word_3000 | g_share | MT-US-001 | -1.000 |
| s1_word_3000 | g_share | MT-US-002 | -0.167 |
| s1_word_3000 | g_share | MT-US-003 | 0.000 |
| s1_word_3000 | g_share | MT-US-005 | 0.167 |
| s1_word_3000 | g_share | MT-US-006 | 0.083 |
| s1_word_3000 | g_share | MT-US-007 | 0.083 |
| s1_word_3000 | g_share | MT-US-008 | 0.000 |
| s1_word_3000 | net | MT-US-001 | 1.000 |
| s1_word_3000 | net | MT-US-002 | 0.167 |
| s1_word_3000 | net | MT-US-003 | 0.000 |
| s1_word_3000 | net | MT-US-005 | -0.167 |
| s1_word_3000 | net | MT-US-006 | -0.083 |
| s1_word_3000 | net | MT-US-007 | -0.083 |
| s1_word_3000 | net | MT-US-008 | 0.000 |

## Agreement of the judges

Only one judge: no agreement.

## Kinds of U

| version | none | unsupported_detail | wrong_purpose_or_case | name_not_found | wrong_fact | wrong_name_form | not_usable | items with doubt |
|---|---|---|---|---|---|---|---|---|
| s1_both_3000 | 0.00 | 1.00 | 1.00 | 0.00 | 1.00 | 0.00 | 0.00 | 7 |
| s1_word_3000 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 6 |
| v3_pn_render_fact_hits | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 4 |

## Notes

- The judges are AI models. The numbers are exploratory.
- The standard error is over stories.
- No sentence in this file says that a version is better.
- Only one judge, so there is no agreement.
