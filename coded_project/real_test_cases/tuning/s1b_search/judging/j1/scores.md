# Judging scores: round j1

Judges: judge1. Items: 714. Stories scored: 15.

## Versions

| version | model | S | G | U | net (S - U) |
|---|---|---|---|---|---|
| s1_both_3000 | qwen3.8:27b | 91.1% | 1.1% | 7.8% | 83.3% |
| s1_both_3000 | gemma4:26b | 85.6% | 8.9% | 5.6% | 80.0% |
| s1_both_3000 | all_models | 88.3% | 5.0% | 6.7% | 81.7% |
| s1_both_4500 | qwen3.8:27b | 84.4% | 2.2% | 13.3% | 71.1% |
| s1_both_4500 | gemma4:26b | 92.2% | 7.8% | 0.0% | 92.2% |
| s1_both_4500 | all_models | 88.3% | 5.0% | 6.7% | 81.7% |
| s1_word_3000 | qwen3.8:27b | 91.1% | 2.2% | 6.7% | 84.4% |
| s1_word_3000 | gemma4:26b | 95.6% | 4.4% | 0.0% | 95.6% |
| s1_word_3000 | all_models | 93.3% | 3.3% | 3.3% | 90.0% |
| v3_pn_render_fact_hits | qwen3.8:27b | 77.8% | 10.0% | 12.2% | 65.6% |
| v3_pn_render_fact_hits | gemma4:26b | 76.7% | 21.1% | 2.2% | 74.4% |
| v3_pn_render_fact_hits | all_models | 77.2% | 15.6% | 7.2% | 70.0% |

## Failed generations (final, not in S, G or U)

| version | qwen3.8:27b | gemma4:26b |
|---|---|---|
| s1_both_3000 | 0 | 0 |
| s1_both_4500 | 0 | 0 |
| s1_word_3000 | 0 | 0 |
| v3_pn_render_fact_hits | 0 | 0 |

## Each version against the baseline

| version | metric | stories | mean difference | SE | up | equal | down | sign by model |
|---|---|---|---|---|---|---|---|---|
| s1_both_3000 | u_share | 15 | -0.006 | 0.025 | 3 | 7 | 5 | qwen3.8:27b: -, gemma4:26b: + |
| s1_both_3000 | s_share | 15 | 0.111 | 0.066 | 8 | 4 | 3 | qwen3.8:27b: +, gemma4:26b: + |
| s1_both_3000 | g_share | 15 | -0.106 | 0.060 | 1 | 6 | 8 | qwen3.8:27b: -, gemma4:26b: - |
| s1_both_3000 | net | 15 | 0.117 | 0.080 | 8 | 3 | 4 | qwen3.8:27b: +, gemma4:26b: + |
| s1_both_4500 | u_share | 15 | -0.006 | 0.024 | 6 | 4 | 5 | qwen3.8:27b: +, gemma4:26b: - |
| s1_both_4500 | s_share | 15 | 0.111 | 0.068 | 8 | 3 | 4 | qwen3.8:27b: +, gemma4:26b: + |
| s1_both_4500 | g_share | 15 | -0.106 | 0.061 | 3 | 5 | 7 | qwen3.8:27b: -, gemma4:26b: - |
| s1_both_4500 | net | 15 | 0.117 | 0.082 | 7 | 3 | 5 | qwen3.8:27b: +, gemma4:26b: + |
| s1_word_3000 | u_share | 15 | -0.039 | 0.032 | 4 | 4 | 7 | qwen3.8:27b: -, gemma4:26b: - |
| s1_word_3000 | s_share | 15 | 0.161 | 0.065 | 10 | 2 | 3 | qwen3.8:27b: +, gemma4:26b: + |
| s1_word_3000 | g_share | 15 | -0.122 | 0.049 | 1 | 6 | 8 | qwen3.8:27b: -, gemma4:26b: - |
| s1_word_3000 | net | 15 | 0.200 | 0.090 | 11 | 1 | 3 | qwen3.8:27b: +, gemma4:26b: + |

## Differences by story

| version | metric | story | difference |
|---|---|---|---|
| s1_both_3000 | u_share | BW-S2-001 | 0.000 |
| s1_both_3000 | u_share | BW-S2-002 | 0.250 |
| s1_both_3000 | u_share | BW-S2-003 | -0.167 |
| s1_both_3000 | u_share | BW-S2-004 | -0.083 |
| s1_both_3000 | u_share | BW-S2-005 | -0.083 |
| s1_both_3000 | u_share | KC-S2-001 | 0.000 |
| s1_both_3000 | u_share | KC-S2-002 | -0.083 |
| s1_both_3000 | u_share | KC-S2-003 | 0.083 |
| s1_both_3000 | u_share | KC-S2-004 | -0.083 |
| s1_both_3000 | u_share | KC-S2-005 | 0.000 |
| s1_both_3000 | u_share | MT-ADV-001 | 0.000 |
| s1_both_3000 | u_share | MT-ADV-002 | 0.000 |
| s1_both_3000 | u_share | MT-ADV-003 | 0.000 |
| s1_both_3000 | u_share | MT-ADV-004 | 0.000 |
| s1_both_3000 | u_share | MT-ADV-005 | 0.083 |
| s1_both_3000 | s_share | BW-S2-001 | 0.500 |
| s1_both_3000 | s_share | BW-S2-002 | 0.000 |
| s1_both_3000 | s_share | BW-S2-003 | 0.250 |
| s1_both_3000 | s_share | BW-S2-004 | 0.083 |
| s1_both_3000 | s_share | BW-S2-005 | 0.250 |
| s1_both_3000 | s_share | KC-S2-001 | 0.167 |
| s1_both_3000 | s_share | KC-S2-002 | 0.167 |
| s1_both_3000 | s_share | KC-S2-003 | -0.083 |
| s1_both_3000 | s_share | KC-S2-004 | 0.667 |
| s1_both_3000 | s_share | KC-S2-005 | -0.417 |
| s1_both_3000 | s_share | MT-ADV-001 | 0.000 |
| s1_both_3000 | s_share | MT-ADV-002 | 0.000 |
| s1_both_3000 | s_share | MT-ADV-003 | 0.167 |
| s1_both_3000 | s_share | MT-ADV-004 | 0.000 |
| s1_both_3000 | s_share | MT-ADV-005 | -0.083 |
| s1_both_3000 | g_share | BW-S2-001 | -0.500 |
| s1_both_3000 | g_share | BW-S2-002 | -0.250 |
| s1_both_3000 | g_share | BW-S2-003 | -0.083 |
| s1_both_3000 | g_share | BW-S2-004 | 0.000 |
| s1_both_3000 | g_share | BW-S2-005 | -0.167 |
| s1_both_3000 | g_share | KC-S2-001 | -0.167 |
| s1_both_3000 | g_share | KC-S2-002 | -0.083 |
| s1_both_3000 | g_share | KC-S2-003 | 0.000 |
| s1_both_3000 | g_share | KC-S2-004 | -0.583 |
| s1_both_3000 | g_share | KC-S2-005 | 0.417 |
| s1_both_3000 | g_share | MT-ADV-001 | 0.000 |
| s1_both_3000 | g_share | MT-ADV-002 | 0.000 |
| s1_both_3000 | g_share | MT-ADV-003 | -0.167 |
| s1_both_3000 | g_share | MT-ADV-004 | 0.000 |
| s1_both_3000 | g_share | MT-ADV-005 | 0.000 |
| s1_both_3000 | net | BW-S2-001 | 0.500 |
| s1_both_3000 | net | BW-S2-002 | -0.250 |
| s1_both_3000 | net | BW-S2-003 | 0.417 |
| s1_both_3000 | net | BW-S2-004 | 0.167 |
| s1_both_3000 | net | BW-S2-005 | 0.333 |
| s1_both_3000 | net | KC-S2-001 | 0.167 |
| s1_both_3000 | net | KC-S2-002 | 0.250 |
| s1_both_3000 | net | KC-S2-003 | -0.167 |
| s1_both_3000 | net | KC-S2-004 | 0.750 |
| s1_both_3000 | net | KC-S2-005 | -0.417 |
| s1_both_3000 | net | MT-ADV-001 | 0.000 |
| s1_both_3000 | net | MT-ADV-002 | 0.000 |
| s1_both_3000 | net | MT-ADV-003 | 0.167 |
| s1_both_3000 | net | MT-ADV-004 | 0.000 |
| s1_both_3000 | net | MT-ADV-005 | -0.167 |
| s1_both_4500 | u_share | BW-S2-001 | 0.083 |
| s1_both_4500 | u_share | BW-S2-002 | 0.000 |
| s1_both_4500 | u_share | BW-S2-003 | 0.083 |
| s1_both_4500 | u_share | BW-S2-004 | -0.083 |
| s1_both_4500 | u_share | BW-S2-005 | -0.083 |
| s1_both_4500 | u_share | KC-S2-001 | 0.083 |
| s1_both_4500 | u_share | KC-S2-002 | -0.167 |
| s1_both_4500 | u_share | KC-S2-003 | 0.000 |
| s1_both_4500 | u_share | KC-S2-004 | -0.167 |
| s1_both_4500 | u_share | KC-S2-005 | 0.083 |
| s1_both_4500 | u_share | MT-ADV-001 | 0.083 |
| s1_both_4500 | u_share | MT-ADV-002 | 0.000 |
| s1_both_4500 | u_share | MT-ADV-003 | 0.000 |
| s1_both_4500 | u_share | MT-ADV-004 | -0.083 |
| s1_both_4500 | u_share | MT-ADV-005 | 0.083 |
| s1_both_4500 | s_share | BW-S2-001 | 0.417 |
| s1_both_4500 | s_share | BW-S2-002 | 0.417 |
| s1_both_4500 | s_share | BW-S2-003 | -0.000 |
| s1_both_4500 | s_share | BW-S2-004 | 0.083 |
| s1_both_4500 | s_share | BW-S2-005 | 0.250 |
| s1_both_4500 | s_share | KC-S2-001 | 0.083 |
| s1_both_4500 | s_share | KC-S2-002 | 0.167 |
| s1_both_4500 | s_share | KC-S2-003 | 0.000 |
| s1_both_4500 | s_share | KC-S2-004 | 0.750 |
| s1_both_4500 | s_share | KC-S2-005 | -0.250 |
| s1_both_4500 | s_share | MT-ADV-001 | -0.083 |
| s1_both_4500 | s_share | MT-ADV-002 | 0.000 |
| s1_both_4500 | s_share | MT-ADV-003 | 0.167 |
| s1_both_4500 | s_share | MT-ADV-004 | -0.167 |
| s1_both_4500 | s_share | MT-ADV-005 | -0.167 |
| s1_both_4500 | g_share | BW-S2-001 | -0.500 |
| s1_both_4500 | g_share | BW-S2-002 | -0.417 |
| s1_both_4500 | g_share | BW-S2-003 | -0.083 |
| s1_both_4500 | g_share | BW-S2-004 | 0.000 |
| s1_both_4500 | g_share | BW-S2-005 | -0.167 |
| s1_both_4500 | g_share | KC-S2-001 | -0.167 |
| s1_both_4500 | g_share | KC-S2-002 | 0.000 |
| s1_both_4500 | g_share | KC-S2-003 | 0.000 |
| s1_both_4500 | g_share | KC-S2-004 | -0.583 |
| s1_both_4500 | g_share | KC-S2-005 | 0.167 |
| s1_both_4500 | g_share | MT-ADV-001 | 0.000 |
| s1_both_4500 | g_share | MT-ADV-002 | 0.000 |
| s1_both_4500 | g_share | MT-ADV-003 | -0.167 |
| s1_both_4500 | g_share | MT-ADV-004 | 0.250 |
| s1_both_4500 | g_share | MT-ADV-005 | 0.083 |
| s1_both_4500 | net | BW-S2-001 | 0.333 |
| s1_both_4500 | net | BW-S2-002 | 0.417 |
| s1_both_4500 | net | BW-S2-003 | -0.083 |
| s1_both_4500 | net | BW-S2-004 | 0.167 |
| s1_both_4500 | net | BW-S2-005 | 0.333 |
| s1_both_4500 | net | KC-S2-001 | 0.000 |
| s1_both_4500 | net | KC-S2-002 | 0.333 |
| s1_both_4500 | net | KC-S2-003 | 0.000 |
| s1_both_4500 | net | KC-S2-004 | 0.917 |
| s1_both_4500 | net | KC-S2-005 | -0.333 |
| s1_both_4500 | net | MT-ADV-001 | -0.167 |
| s1_both_4500 | net | MT-ADV-002 | 0.000 |
| s1_both_4500 | net | MT-ADV-003 | 0.167 |
| s1_both_4500 | net | MT-ADV-004 | -0.083 |
| s1_both_4500 | net | MT-ADV-005 | -0.250 |
| s1_word_3000 | u_share | BW-S2-001 | 0.167 |
| s1_word_3000 | u_share | BW-S2-002 | 0.000 |
| s1_word_3000 | u_share | BW-S2-003 | -0.167 |
| s1_word_3000 | u_share | BW-S2-004 | -0.083 |
| s1_word_3000 | u_share | BW-S2-005 | -0.083 |
| s1_word_3000 | u_share | KC-S2-001 | 0.000 |
| s1_word_3000 | u_share | KC-S2-002 | -0.167 |
| s1_word_3000 | u_share | KC-S2-003 | -0.083 |
| s1_word_3000 | u_share | KC-S2-004 | -0.333 |
| s1_word_3000 | u_share | KC-S2-005 | 0.083 |
| s1_word_3000 | u_share | MT-ADV-001 | 0.083 |
| s1_word_3000 | u_share | MT-ADV-002 | 0.000 |
| s1_word_3000 | u_share | MT-ADV-003 | 0.000 |
| s1_word_3000 | u_share | MT-ADV-004 | -0.083 |
| s1_word_3000 | u_share | MT-ADV-005 | 0.083 |
| s1_word_3000 | s_share | BW-S2-001 | 0.333 |
| s1_word_3000 | s_share | BW-S2-002 | 0.250 |
| s1_word_3000 | s_share | BW-S2-003 | 0.250 |
| s1_word_3000 | s_share | BW-S2-004 | 0.083 |
| s1_word_3000 | s_share | BW-S2-005 | 0.250 |
| s1_word_3000 | s_share | KC-S2-001 | 0.083 |
| s1_word_3000 | s_share | KC-S2-002 | 0.250 |
| s1_word_3000 | s_share | KC-S2-003 | 0.000 |
| s1_word_3000 | s_share | KC-S2-004 | 0.917 |
| s1_word_3000 | s_share | KC-S2-005 | -0.083 |
| s1_word_3000 | s_share | MT-ADV-001 | -0.083 |
| s1_word_3000 | s_share | MT-ADV-002 | 0.000 |
| s1_word_3000 | s_share | MT-ADV-003 | 0.167 |
| s1_word_3000 | s_share | MT-ADV-004 | 0.083 |
| s1_word_3000 | s_share | MT-ADV-005 | -0.083 |
| s1_word_3000 | g_share | BW-S2-001 | -0.500 |
| s1_word_3000 | g_share | BW-S2-002 | -0.250 |
| s1_word_3000 | g_share | BW-S2-003 | -0.083 |
| s1_word_3000 | g_share | BW-S2-004 | 0.000 |
| s1_word_3000 | g_share | BW-S2-005 | -0.167 |
| s1_word_3000 | g_share | KC-S2-001 | -0.083 |
| s1_word_3000 | g_share | KC-S2-002 | -0.083 |
| s1_word_3000 | g_share | KC-S2-003 | 0.083 |
| s1_word_3000 | g_share | KC-S2-004 | -0.583 |
| s1_word_3000 | g_share | KC-S2-005 | 0.000 |
| s1_word_3000 | g_share | MT-ADV-001 | 0.000 |
| s1_word_3000 | g_share | MT-ADV-002 | 0.000 |
| s1_word_3000 | g_share | MT-ADV-003 | -0.167 |
| s1_word_3000 | g_share | MT-ADV-004 | 0.000 |
| s1_word_3000 | g_share | MT-ADV-005 | 0.000 |
| s1_word_3000 | net | BW-S2-001 | 0.167 |
| s1_word_3000 | net | BW-S2-002 | 0.250 |
| s1_word_3000 | net | BW-S2-003 | 0.417 |
| s1_word_3000 | net | BW-S2-004 | 0.167 |
| s1_word_3000 | net | BW-S2-005 | 0.333 |
| s1_word_3000 | net | KC-S2-001 | 0.083 |
| s1_word_3000 | net | KC-S2-002 | 0.417 |
| s1_word_3000 | net | KC-S2-003 | 0.083 |
| s1_word_3000 | net | KC-S2-004 | 1.250 |
| s1_word_3000 | net | KC-S2-005 | -0.167 |
| s1_word_3000 | net | MT-ADV-001 | -0.167 |
| s1_word_3000 | net | MT-ADV-002 | 0.000 |
| s1_word_3000 | net | MT-ADV-003 | 0.167 |
| s1_word_3000 | net | MT-ADV-004 | 0.167 |
| s1_word_3000 | net | MT-ADV-005 | -0.167 |

## Agreement of the judges

Only one judge: no agreement.

## Kinds of U

| version | none | unsupported_detail | wrong_purpose_or_case | name_not_found | wrong_fact | wrong_name_form | not_usable | items with doubt |
|---|---|---|---|---|---|---|---|---|
| s1_both_3000 | 0.00 | 1.00 | 3.00 | 0.00 | 5.00 | 3.00 | 0.00 | 16 |
| s1_both_4500 | 0.00 | 8.00 | 1.00 | 0.00 | 3.00 | 0.00 | 0.00 | 17 |
| s1_word_3000 | 0.00 | 5.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 | 14 |
| v3_pn_render_fact_hits | 0.00 | 8.00 | 1.00 | 1.00 | 0.00 | 2.00 | 1.00 | 16 |

## Notes

- The judges are AI models. The numbers are exploratory.
- The standard error is over stories.
- No sentence in this file says that a version is better.
- Only one judge, so there is no agreement.
