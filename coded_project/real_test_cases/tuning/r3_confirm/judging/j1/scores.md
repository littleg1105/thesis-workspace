# Judging scores: round j1

Judges: judge1, judge2. Items: 800. Stories scored: 10.

## Versions

| version | model | S | G | U | net (S - U) |
|---|---|---|---|---|---|
| t_minimal_nohits | qwen3.8:27b | 52.5% | 35.0% | 12.5% | 40.0% |
| t_minimal_nohits | gemma4:26b | 59.5% | 29.0% | 11.5% | 48.0% |
| t_minimal_nohits | all_models | 56.0% | 32.0% | 12.0% | 44.0% |
| v0_old | qwen3.8:27b | 51.5% | 13.5% | 35.0% | 16.5% |
| v0_old | gemma4:26b | 51.5% | 3.0% | 45.5% | 6.0% |
| v0_old | all_models | 51.5% | 8.2% | 40.2% | 11.2% |
| v2_core | qwen3.8:27b | 56.0% | 35.0% | 9.0% | 47.0% |
| v2_core | gemma4:26b | 59.0% | 32.5% | 8.5% | 50.5% |
| v2_core | all_models | 57.5% | 33.8% | 8.8% | 48.8% |
| v2_passage_notes | qwen3.8:27b | 64.5% | 29.0% | 6.5% | 58.0% |
| v2_passage_notes | gemma4:26b | 57.0% | 38.0% | 5.0% | 52.0% |
| v2_passage_notes | all_models | 60.8% | 33.5% | 5.8% | 55.0% |

## Failed generations (final, not in S, G or U)

| version | qwen3.8:27b | gemma4:26b |
|---|---|---|
| t_minimal_nohits | 0 | 0 |
| v0_old | 0 | 0 |
| v2_core | 0 | 0 |
| v2_passage_notes | 0 | 0 |

## Each version against the baseline

| version | metric | stories | mean difference | SE | up | equal | down | sign by model |
|---|---|---|---|---|---|---|---|---|
| t_minimal_nohits | u_share | 10 | -0.282 | 0.041 | 0 | 0 | 10 | qwen3.8:27b: -, gemma4:26b: - |
| t_minimal_nohits | s_share | 10 | 0.045 | 0.091 | 5 | 1 | 4 | qwen3.8:27b: +, gemma4:26b: + |
| t_minimal_nohits | g_share | 10 | 0.237 | 0.082 | 9 | 0 | 1 | qwen3.8:27b: +, gemma4:26b: + |
| t_minimal_nohits | net | 10 | 0.328 | 0.116 | 6 | 2 | 2 | qwen3.8:27b: +, gemma4:26b: + |
| v2_core | u_share | 10 | -0.315 | 0.049 | 0 | 0 | 10 | qwen3.8:27b: -, gemma4:26b: - |
| v2_core | s_share | 10 | 0.060 | 0.088 | 5 | 0 | 5 | qwen3.8:27b: +, gemma4:26b: + |
| v2_core | g_share | 10 | 0.255 | 0.073 | 8 | 1 | 1 | qwen3.8:27b: +, gemma4:26b: + |
| v2_core | net | 10 | 0.375 | 0.122 | 8 | 0 | 2 | qwen3.8:27b: +, gemma4:26b: + |
| v2_passage_notes | u_share | 10 | -0.345 | 0.056 | 0 | 0 | 10 | qwen3.8:27b: -, gemma4:26b: - |
| v2_passage_notes | s_share | 10 | 0.092 | 0.106 | 6 | 1 | 3 | qwen3.8:27b: +, gemma4:26b: + |
| v2_passage_notes | g_share | 10 | 0.253 | 0.084 | 8 | 0 | 2 | qwen3.8:27b: +, gemma4:26b: + |
| v2_passage_notes | net | 10 | 0.438 | 0.147 | 8 | 1 | 1 | qwen3.8:27b: +, gemma4:26b: + |

## Differences by story

| version | metric | story | difference |
|---|---|---|---|
| t_minimal_nohits | u_share | BW-S2-001 | -0.375 |
| t_minimal_nohits | u_share | BW-S2-002 | -0.075 |
| t_minimal_nohits | u_share | BW-S2-005 | -0.225 |
| t_minimal_nohits | u_share | KC-S2-001 | -0.375 |
| t_minimal_nohits | u_share | KC-S2-002 | -0.425 |
| t_minimal_nohits | u_share | KC-S2-003 | -0.225 |
| t_minimal_nohits | u_share | KC-S2-005 | -0.200 |
| t_minimal_nohits | u_share | MT-ADV-002 | -0.500 |
| t_minimal_nohits | u_share | MT-ADV-003 | -0.250 |
| t_minimal_nohits | u_share | MT-ADV-004 | -0.175 |
| t_minimal_nohits | s_share | BW-S2-001 | -0.375 |
| t_minimal_nohits | s_share | BW-S2-002 | -0.100 |
| t_minimal_nohits | s_share | BW-S2-005 | -0.225 |
| t_minimal_nohits | s_share | KC-S2-001 | 0.325 |
| t_minimal_nohits | s_share | KC-S2-002 | 0.250 |
| t_minimal_nohits | s_share | KC-S2-003 | 0.175 |
| t_minimal_nohits | s_share | KC-S2-005 | 0.325 |
| t_minimal_nohits | s_share | MT-ADV-002 | 0.400 |
| t_minimal_nohits | s_share | MT-ADV-003 | 0.000 |
| t_minimal_nohits | s_share | MT-ADV-004 | -0.325 |
| t_minimal_nohits | g_share | BW-S2-001 | 0.750 |
| t_minimal_nohits | g_share | BW-S2-002 | 0.175 |
| t_minimal_nohits | g_share | BW-S2-005 | 0.450 |
| t_minimal_nohits | g_share | KC-S2-001 | 0.050 |
| t_minimal_nohits | g_share | KC-S2-002 | 0.175 |
| t_minimal_nohits | g_share | KC-S2-003 | 0.050 |
| t_minimal_nohits | g_share | KC-S2-005 | -0.125 |
| t_minimal_nohits | g_share | MT-ADV-002 | 0.100 |
| t_minimal_nohits | g_share | MT-ADV-003 | 0.250 |
| t_minimal_nohits | g_share | MT-ADV-004 | 0.500 |
| t_minimal_nohits | net | BW-S2-001 | -0.000 |
| t_minimal_nohits | net | BW-S2-002 | -0.025 |
| t_minimal_nohits | net | BW-S2-005 | -0.000 |
| t_minimal_nohits | net | KC-S2-001 | 0.700 |
| t_minimal_nohits | net | KC-S2-002 | 0.675 |
| t_minimal_nohits | net | KC-S2-003 | 0.400 |
| t_minimal_nohits | net | KC-S2-005 | 0.525 |
| t_minimal_nohits | net | MT-ADV-002 | 0.900 |
| t_minimal_nohits | net | MT-ADV-003 | 0.250 |
| t_minimal_nohits | net | MT-ADV-004 | -0.150 |
| v2_core | u_share | BW-S2-001 | -0.375 |
| v2_core | u_share | BW-S2-002 | -0.225 |
| v2_core | u_share | BW-S2-005 | -0.175 |
| v2_core | u_share | KC-S2-001 | -0.350 |
| v2_core | u_share | KC-S2-002 | -0.575 |
| v2_core | u_share | KC-S2-003 | -0.375 |
| v2_core | u_share | KC-S2-005 | -0.225 |
| v2_core | u_share | MT-ADV-002 | -0.525 |
| v2_core | u_share | MT-ADV-003 | -0.250 |
| v2_core | u_share | MT-ADV-004 | -0.075 |
| v2_core | s_share | BW-S2-001 | -0.425 |
| v2_core | s_share | BW-S2-002 | -0.175 |
| v2_core | s_share | BW-S2-005 | -0.025 |
| v2_core | s_share | KC-S2-001 | 0.100 |
| v2_core | s_share | KC-S2-002 | 0.350 |
| v2_core | s_share | KC-S2-003 | 0.375 |
| v2_core | s_share | KC-S2-005 | 0.250 |
| v2_core | s_share | MT-ADV-002 | 0.375 |
| v2_core | s_share | MT-ADV-003 | -0.025 |
| v2_core | s_share | MT-ADV-004 | -0.200 |
| v2_core | g_share | BW-S2-001 | 0.800 |
| v2_core | g_share | BW-S2-002 | 0.400 |
| v2_core | g_share | BW-S2-005 | 0.200 |
| v2_core | g_share | KC-S2-001 | 0.250 |
| v2_core | g_share | KC-S2-002 | 0.225 |
| v2_core | g_share | KC-S2-003 | 0.000 |
| v2_core | g_share | KC-S2-005 | -0.025 |
| v2_core | g_share | MT-ADV-002 | 0.150 |
| v2_core | g_share | MT-ADV-003 | 0.275 |
| v2_core | g_share | MT-ADV-004 | 0.275 |
| v2_core | net | BW-S2-001 | -0.050 |
| v2_core | net | BW-S2-002 | 0.050 |
| v2_core | net | BW-S2-005 | 0.150 |
| v2_core | net | KC-S2-001 | 0.450 |
| v2_core | net | KC-S2-002 | 0.925 |
| v2_core | net | KC-S2-003 | 0.750 |
| v2_core | net | KC-S2-005 | 0.475 |
| v2_core | net | MT-ADV-002 | 0.900 |
| v2_core | net | MT-ADV-003 | 0.225 |
| v2_core | net | MT-ADV-004 | -0.125 |
| v2_passage_notes | u_share | BW-S2-001 | -0.325 |
| v2_passage_notes | u_share | BW-S2-002 | -0.250 |
| v2_passage_notes | u_share | BW-S2-005 | -0.225 |
| v2_passage_notes | u_share | KC-S2-001 | -0.300 |
| v2_passage_notes | u_share | KC-S2-002 | -0.775 |
| v2_passage_notes | u_share | KC-S2-003 | -0.350 |
| v2_passage_notes | u_share | KC-S2-005 | -0.225 |
| v2_passage_notes | u_share | MT-ADV-002 | -0.525 |
| v2_passage_notes | u_share | MT-ADV-003 | -0.250 |
| v2_passage_notes | u_share | MT-ADV-004 | -0.225 |
| v2_passage_notes | s_share | BW-S2-001 | -0.325 |
| v2_passage_notes | s_share | BW-S2-002 | -0.225 |
| v2_passage_notes | s_share | BW-S2-005 | 0.150 |
| v2_passage_notes | s_share | KC-S2-001 | 0.175 |
| v2_passage_notes | s_share | KC-S2-002 | 0.500 |
| v2_passage_notes | s_share | KC-S2-003 | 0.125 |
| v2_passage_notes | s_share | KC-S2-005 | 0.350 |
| v2_passage_notes | s_share | MT-ADV-002 | 0.575 |
| v2_passage_notes | s_share | MT-ADV-003 | 0.000 |
| v2_passage_notes | s_share | MT-ADV-004 | -0.400 |
| v2_passage_notes | g_share | BW-S2-001 | 0.650 |
| v2_passage_notes | g_share | BW-S2-002 | 0.475 |
| v2_passage_notes | g_share | BW-S2-005 | 0.075 |
| v2_passage_notes | g_share | KC-S2-001 | 0.125 |
| v2_passage_notes | g_share | KC-S2-002 | 0.275 |
| v2_passage_notes | g_share | KC-S2-003 | 0.225 |
| v2_passage_notes | g_share | KC-S2-005 | -0.125 |
| v2_passage_notes | g_share | MT-ADV-002 | -0.050 |
| v2_passage_notes | g_share | MT-ADV-003 | 0.250 |
| v2_passage_notes | g_share | MT-ADV-004 | 0.625 |
| v2_passage_notes | net | BW-S2-001 | -0.000 |
| v2_passage_notes | net | BW-S2-002 | 0.025 |
| v2_passage_notes | net | BW-S2-005 | 0.375 |
| v2_passage_notes | net | KC-S2-001 | 0.475 |
| v2_passage_notes | net | KC-S2-002 | 1.275 |
| v2_passage_notes | net | KC-S2-003 | 0.475 |
| v2_passage_notes | net | KC-S2-005 | 0.575 |
| v2_passage_notes | net | MT-ADV-002 | 1.100 |
| v2_passage_notes | net | MT-ADV-003 | 0.250 |
| v2_passage_notes | net | MT-ADV-004 | -0.175 |

## Agreement of the judges

| set | items | all judges equal | mean kappa |
|---|---|---|---|
| all | 800 | 88.1% | 0.796 |
| t_minimal_nohits | 200 | 86.0% | 0.755 |
| v0_old | 200 | 87.5% | 0.779 |
| v2_core | 200 | 86.5% | 0.754 |
| v2_passage_notes | 200 | 92.5% | 0.855 |

| pair | items | equal labels | kappa |
|---|---|---|---|
| judge1 and judge2 | 800 | 88.1% | 0.796 |

## Kinds of U

| version | none | unsupported_detail | wrong_purpose_or_case | name_not_found | wrong_fact | wrong_name_form | not_usable | items with doubt |
|---|---|---|---|---|---|---|---|---|
| t_minimal_nohits | 0.00 | 3.50 | 2.00 | 2.00 | 6.00 | 10.50 | 0.00 | 40 |
| v0_old | 0.00 | 13.50 | 22.00 | 6.00 | 7.00 | 32.00 | 0.00 | 80 |
| v2_core | 0.00 | 1.50 | 2.00 | 4.50 | 2.00 | 7.50 | 0.00 | 30 |
| v2_passage_notes | 0.00 | 1.00 | 1.00 | 2.00 | 2.00 | 5.50 | 0.00 | 20 |

## Notes

- The judges are AI models. The numbers are exploratory.
- The standard error is over stories.
- No sentence in this file says that a version is better.
