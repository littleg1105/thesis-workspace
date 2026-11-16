# Judging scores: round j1

Judges: judge1, judge2. Items: 598. Stories scored: 10.

## Versions

| version | model | S | G | U | net (S - U) |
|---|---|---|---|---|---|
| v3_pn_render_fact_hits | qwen3.8:27b | 79.5% | 14.0% | 6.5% | 73.0% |
| v3_pn_render_fact_hits | gemma4:26b | 73.5% | 25.5% | 1.0% | 72.5% |
| v3_pn_render_fact_hits | all_models | 76.5% | 19.8% | 3.8% | 72.8% |
| v4_core_fact_hits | qwen3.8:27b | 75.0% | 15.0% | 10.0% | 65.0% |
| v4_core_fact_hits | gemma4:26b | 74.5% | 23.0% | 2.5% | 72.0% |
| v4_core_fact_hits | all_models | 74.8% | 19.0% | 6.2% | 68.5% |
| v4_min_fact_hits | qwen3.8:27b | 74.5% | 11.5% | 14.0% | 60.5% |
| v4_min_fact_hits | gemma4:26b | 85.0% | 10.5% | 4.5% | 80.5% |
| v4_min_fact_hits | all_models | 79.8% | 11.0% | 9.2% | 70.5% |

## Failed generations (final, not in S, G or U)

| version | qwen3.8:27b | gemma4:26b |
|---|---|---|
| v3_pn_render_fact_hits | 0 | 0 |
| v4_core_fact_hits | 0 | 0 |
| v4_min_fact_hits | 0 | 0 |

## Each version against the baseline

| version | metric | stories | mean difference | SE | up | equal | down | sign by model |
|---|---|---|---|---|---|---|---|---|
| v4_core_fact_hits | u_share | 10 | 0.025 | 0.023 | 4 | 4 | 2 | qwen3.8:27b: +, gemma4:26b: + |
| v4_core_fact_hits | s_share | 10 | -0.018 | 0.023 | 2 | 3 | 5 | qwen3.8:27b: -, gemma4:26b: + |
| v4_core_fact_hits | g_share | 10 | -0.008 | 0.027 | 4 | 2 | 4 | qwen3.8:27b: +, gemma4:26b: - |
| v4_core_fact_hits | net | 10 | -0.043 | 0.037 | 2 | 2 | 6 | qwen3.8:27b: -, gemma4:26b: - |
| v4_min_fact_hits | u_share | 10 | 0.055 | 0.019 | 8 | 0 | 2 | qwen3.8:27b: +, gemma4:26b: + |
| v4_min_fact_hits | s_share | 10 | 0.033 | 0.036 | 5 | 1 | 4 | qwen3.8:27b: -, gemma4:26b: + |
| v4_min_fact_hits | g_share | 10 | -0.087 | 0.043 | 2 | 2 | 6 | qwen3.8:27b: -, gemma4:26b: - |
| v4_min_fact_hits | net | 10 | -0.023 | 0.039 | 4 | 2 | 4 | qwen3.8:27b: -, gemma4:26b: + |

## Differences by story

| version | metric | story | difference |
|---|---|---|---|
| v4_core_fact_hits | u_share | BW-S2-001 | 0.000 |
| v4_core_fact_hits | u_share | BW-S2-002 | 0.000 |
| v4_core_fact_hits | u_share | BW-S2-005 | 0.025 |
| v4_core_fact_hits | u_share | KC-S2-001 | 0.175 |
| v4_core_fact_hits | u_share | KC-S2-002 | 0.125 |
| v4_core_fact_hits | u_share | KC-S2-003 | 0.000 |
| v4_core_fact_hits | u_share | KC-S2-005 | 0.025 |
| v4_core_fact_hits | u_share | MT-ADV-002 | 0.000 |
| v4_core_fact_hits | u_share | MT-ADV-003 | -0.050 |
| v4_core_fact_hits | u_share | MT-ADV-004 | -0.050 |
| v4_core_fact_hits | s_share | BW-S2-001 | -0.025 |
| v4_core_fact_hits | s_share | BW-S2-002 | 0.000 |
| v4_core_fact_hits | s_share | BW-S2-005 | -0.050 |
| v4_core_fact_hits | s_share | KC-S2-001 | -0.125 |
| v4_core_fact_hits | s_share | KC-S2-002 | 0.075 |
| v4_core_fact_hits | s_share | KC-S2-003 | -0.125 |
| v4_core_fact_hits | s_share | KC-S2-005 | 0.000 |
| v4_core_fact_hits | s_share | MT-ADV-002 | 0.000 |
| v4_core_fact_hits | s_share | MT-ADV-003 | 0.100 |
| v4_core_fact_hits | s_share | MT-ADV-004 | -0.025 |
| v4_core_fact_hits | g_share | BW-S2-001 | 0.025 |
| v4_core_fact_hits | g_share | BW-S2-002 | 0.000 |
| v4_core_fact_hits | g_share | BW-S2-005 | 0.025 |
| v4_core_fact_hits | g_share | KC-S2-001 | -0.050 |
| v4_core_fact_hits | g_share | KC-S2-002 | -0.200 |
| v4_core_fact_hits | g_share | KC-S2-003 | 0.125 |
| v4_core_fact_hits | g_share | KC-S2-005 | -0.025 |
| v4_core_fact_hits | g_share | MT-ADV-002 | 0.000 |
| v4_core_fact_hits | g_share | MT-ADV-003 | -0.050 |
| v4_core_fact_hits | g_share | MT-ADV-004 | 0.075 |
| v4_core_fact_hits | net | BW-S2-001 | -0.025 |
| v4_core_fact_hits | net | BW-S2-002 | 0.000 |
| v4_core_fact_hits | net | BW-S2-005 | -0.075 |
| v4_core_fact_hits | net | KC-S2-001 | -0.300 |
| v4_core_fact_hits | net | KC-S2-002 | -0.050 |
| v4_core_fact_hits | net | KC-S2-003 | -0.125 |
| v4_core_fact_hits | net | KC-S2-005 | -0.025 |
| v4_core_fact_hits | net | MT-ADV-002 | 0.000 |
| v4_core_fact_hits | net | MT-ADV-003 | 0.150 |
| v4_core_fact_hits | net | MT-ADV-004 | 0.025 |
| v4_min_fact_hits | u_share | BW-S2-001 | 0.075 |
| v4_min_fact_hits | u_share | BW-S2-002 | 0.050 |
| v4_min_fact_hits | u_share | BW-S2-005 | 0.075 |
| v4_min_fact_hits | u_share | KC-S2-001 | 0.025 |
| v4_min_fact_hits | u_share | KC-S2-002 | 0.150 |
| v4_min_fact_hits | u_share | KC-S2-003 | -0.025 |
| v4_min_fact_hits | u_share | KC-S2-005 | 0.075 |
| v4_min_fact_hits | u_share | MT-ADV-002 | 0.050 |
| v4_min_fact_hits | u_share | MT-ADV-003 | -0.050 |
| v4_min_fact_hits | u_share | MT-ADV-004 | 0.125 |
| v4_min_fact_hits | s_share | BW-S2-001 | 0.225 |
| v4_min_fact_hits | s_share | BW-S2-002 | 0.100 |
| v4_min_fact_hits | s_share | BW-S2-005 | 0.200 |
| v4_min_fact_hits | s_share | KC-S2-001 | 0.025 |
| v4_min_fact_hits | s_share | KC-S2-002 | 0.050 |
| v4_min_fact_hits | s_share | KC-S2-003 | 0.000 |
| v4_min_fact_hits | s_share | KC-S2-005 | -0.050 |
| v4_min_fact_hits | s_share | MT-ADV-002 | -0.050 |
| v4_min_fact_hits | s_share | MT-ADV-003 | -0.050 |
| v4_min_fact_hits | s_share | MT-ADV-004 | -0.125 |
| v4_min_fact_hits | g_share | BW-S2-001 | -0.300 |
| v4_min_fact_hits | g_share | BW-S2-002 | -0.150 |
| v4_min_fact_hits | g_share | BW-S2-005 | -0.275 |
| v4_min_fact_hits | g_share | KC-S2-001 | -0.050 |
| v4_min_fact_hits | g_share | KC-S2-002 | -0.200 |
| v4_min_fact_hits | g_share | KC-S2-003 | 0.025 |
| v4_min_fact_hits | g_share | KC-S2-005 | -0.025 |
| v4_min_fact_hits | g_share | MT-ADV-002 | 0.000 |
| v4_min_fact_hits | g_share | MT-ADV-003 | 0.100 |
| v4_min_fact_hits | g_share | MT-ADV-004 | 0.000 |
| v4_min_fact_hits | net | BW-S2-001 | 0.150 |
| v4_min_fact_hits | net | BW-S2-002 | 0.050 |
| v4_min_fact_hits | net | BW-S2-005 | 0.125 |
| v4_min_fact_hits | net | KC-S2-001 | 0.000 |
| v4_min_fact_hits | net | KC-S2-002 | -0.100 |
| v4_min_fact_hits | net | KC-S2-003 | 0.025 |
| v4_min_fact_hits | net | KC-S2-005 | -0.125 |
| v4_min_fact_hits | net | MT-ADV-002 | -0.100 |
| v4_min_fact_hits | net | MT-ADV-003 | 0.000 |
| v4_min_fact_hits | net | MT-ADV-004 | -0.250 |

## Agreement of the judges

| set | items | all judges equal | mean kappa |
|---|---|---|---|
| all | 598 | 92.6% | 0.804 |
| v3_pn_render_fact_hits | 198 | 95.5% | 0.879 |
| v4_core_fact_hits | 200 | 92.5% | 0.813 |
| v4_min_fact_hits | 200 | 90.0% | 0.709 |

| pair | items | equal labels | kappa |
|---|---|---|---|
| judge1 and judge2 | 598 | 92.6% | 0.804 |

## Kinds of U

| version | none | unsupported_detail | wrong_purpose_or_case | name_not_found | wrong_fact | wrong_name_form | not_usable | items with doubt |
|---|---|---|---|---|---|---|---|---|
| v3_pn_render_fact_hits | 0.00 | 2.50 | 2.00 | 1.00 | 0.50 | 1.50 | 0.00 | 15 |
| v4_core_fact_hits | 0.00 | 2.00 | 3.50 | 2.50 | 2.00 | 2.50 | 0.00 | 21 |
| v4_min_fact_hits | 0.00 | 6.50 | 4.50 | 5.00 | 2.50 | 0.00 | 0.00 | 34 |

## Notes

- The judges are AI models. The numbers are exploratory.
- The standard error is over stories.
- No sentence in this file says that a version is better.
