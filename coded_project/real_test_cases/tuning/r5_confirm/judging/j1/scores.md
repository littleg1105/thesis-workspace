# Judging scores: round j1

Judges: judge1, judge2. Items: 599. Stories scored: 10.

## Versions

| version | model | S | G | U | net (S - U) |
|---|---|---|---|---|---|
| v2_passage_notes | qwen3.8:27b | 60.5% | 30.5% | 9.0% | 51.5% |
| v2_passage_notes | gemma4:26b | 62.5% | 33.5% | 4.0% | 58.5% |
| v2_passage_notes | all_models | 61.5% | 32.0% | 6.5% | 55.0% |
| v3_pn_render_fact | qwen3.8:27b | 79.0% | 14.5% | 6.5% | 72.5% |
| v3_pn_render_fact | gemma4:26b | 70.5% | 29.5% | 0.0% | 70.5% |
| v3_pn_render_fact | all_models | 74.8% | 22.0% | 3.2% | 71.5% |
| v3_pn_render_fact_hits | qwen3.8:27b | 84.0% | 11.5% | 4.5% | 79.5% |
| v3_pn_render_fact_hits | gemma4:26b | 77.2% | 22.8% | 0.0% | 77.2% |
| v3_pn_render_fact_hits | all_models | 80.6% | 17.1% | 2.2% | 78.4% |

## Failed generations (final, not in S, G or U)

| version | qwen3.8:27b | gemma4:26b |
|---|---|---|
| v2_passage_notes | 0 | 0 |
| v3_pn_render_fact | 0 | 0 |
| v3_pn_render_fact_hits | 0 | 0 |

## Each version against the baseline

| version | metric | stories | mean difference | SE | up | equal | down | sign by model |
|---|---|---|---|---|---|---|---|---|
| v3_pn_render_fact | u_share | 10 | -0.032 | 0.027 | 1 | 5 | 4 | qwen3.8:27b: -, gemma4:26b: - |
| v3_pn_render_fact | s_share | 10 | 0.132 | 0.060 | 9 | 0 | 1 | qwen3.8:27b: +, gemma4:26b: + |
| v3_pn_render_fact | g_share | 10 | -0.100 | 0.061 | 1 | 3 | 6 | qwen3.8:27b: -, gemma4:26b: - |
| v3_pn_render_fact | net | 10 | 0.165 | 0.070 | 9 | 0 | 1 | qwen3.8:27b: +, gemma4:26b: + |
| v3_pn_render_fact_hits | u_share | 10 | -0.042 | 0.027 | 1 | 3 | 6 | qwen3.8:27b: -, gemma4:26b: - |
| v3_pn_render_fact_hits | s_share | 10 | 0.191 | 0.087 | 7 | 0 | 3 | qwen3.8:27b: +, gemma4:26b: + |
| v3_pn_render_fact_hits | g_share | 10 | -0.149 | 0.087 | 2 | 1 | 7 | qwen3.8:27b: -, gemma4:26b: - |
| v3_pn_render_fact_hits | net | 10 | 0.234 | 0.096 | 7 | 0 | 3 | qwen3.8:27b: +, gemma4:26b: + |

## Differences by story

| version | metric | story | difference |
|---|---|---|---|
| v3_pn_render_fact | u_share | BW-S2-001 | 0.000 |
| v3_pn_render_fact | u_share | BW-S2-002 | 0.000 |
| v3_pn_render_fact | u_share | BW-S2-005 | 0.000 |
| v3_pn_render_fact | u_share | KC-S2-001 | 0.100 |
| v3_pn_render_fact | u_share | KC-S2-002 | -0.175 |
| v3_pn_render_fact | u_share | KC-S2-003 | -0.175 |
| v3_pn_render_fact | u_share | KC-S2-005 | -0.050 |
| v3_pn_render_fact | u_share | MT-ADV-002 | -0.025 |
| v3_pn_render_fact | u_share | MT-ADV-003 | 0.000 |
| v3_pn_render_fact | u_share | MT-ADV-004 | 0.000 |
| v3_pn_render_fact | s_share | BW-S2-001 | 0.075 |
| v3_pn_render_fact | s_share | BW-S2-002 | 0.050 |
| v3_pn_render_fact | s_share | BW-S2-005 | 0.025 |
| v3_pn_render_fact | s_share | KC-S2-001 | -0.100 |
| v3_pn_render_fact | s_share | KC-S2-002 | 0.150 |
| v3_pn_render_fact | s_share | KC-S2-003 | 0.175 |
| v3_pn_render_fact | s_share | KC-S2-005 | 0.075 |
| v3_pn_render_fact | s_share | MT-ADV-002 | 0.025 |
| v3_pn_render_fact | s_share | MT-ADV-003 | 0.250 |
| v3_pn_render_fact | s_share | MT-ADV-004 | 0.600 |
| v3_pn_render_fact | g_share | BW-S2-001 | -0.075 |
| v3_pn_render_fact | g_share | BW-S2-002 | -0.050 |
| v3_pn_render_fact | g_share | BW-S2-005 | -0.025 |
| v3_pn_render_fact | g_share | KC-S2-001 | 0.000 |
| v3_pn_render_fact | g_share | KC-S2-002 | 0.025 |
| v3_pn_render_fact | g_share | KC-S2-003 | 0.000 |
| v3_pn_render_fact | g_share | KC-S2-005 | -0.025 |
| v3_pn_render_fact | g_share | MT-ADV-002 | 0.000 |
| v3_pn_render_fact | g_share | MT-ADV-003 | -0.250 |
| v3_pn_render_fact | g_share | MT-ADV-004 | -0.600 |
| v3_pn_render_fact | net | BW-S2-001 | 0.075 |
| v3_pn_render_fact | net | BW-S2-002 | 0.050 |
| v3_pn_render_fact | net | BW-S2-005 | 0.025 |
| v3_pn_render_fact | net | KC-S2-001 | -0.200 |
| v3_pn_render_fact | net | KC-S2-002 | 0.325 |
| v3_pn_render_fact | net | KC-S2-003 | 0.350 |
| v3_pn_render_fact | net | KC-S2-005 | 0.125 |
| v3_pn_render_fact | net | MT-ADV-002 | 0.050 |
| v3_pn_render_fact | net | MT-ADV-003 | 0.250 |
| v3_pn_render_fact | net | MT-ADV-004 | 0.600 |
| v3_pn_render_fact_hits | u_share | BW-S2-001 | 0.000 |
| v3_pn_render_fact_hits | u_share | BW-S2-002 | -0.050 |
| v3_pn_render_fact_hits | u_share | BW-S2-005 | -0.050 |
| v3_pn_render_fact_hits | u_share | KC-S2-001 | 0.100 |
| v3_pn_render_fact_hits | u_share | KC-S2-002 | -0.125 |
| v3_pn_render_fact_hits | u_share | KC-S2-003 | -0.225 |
| v3_pn_render_fact_hits | u_share | KC-S2-005 | 0.000 |
| v3_pn_render_fact_hits | u_share | MT-ADV-002 | -0.025 |
| v3_pn_render_fact_hits | u_share | MT-ADV-003 | -0.050 |
| v3_pn_render_fact_hits | u_share | MT-ADV-004 | 0.000 |
| v3_pn_render_fact_hits | s_share | BW-S2-001 | 0.200 |
| v3_pn_render_fact_hits | s_share | BW-S2-002 | 0.250 |
| v3_pn_render_fact_hits | s_share | BW-S2-005 | -0.100 |
| v3_pn_render_fact_hits | s_share | KC-S2-001 | -0.050 |
| v3_pn_render_fact_hits | s_share | KC-S2-002 | 0.225 |
| v3_pn_render_fact_hits | s_share | KC-S2-003 | 0.275 |
| v3_pn_render_fact_hits | s_share | KC-S2-005 | -0.075 |
| v3_pn_render_fact_hits | s_share | MT-ADV-002 | 0.025 |
| v3_pn_render_fact_hits | s_share | MT-ADV-003 | 0.325 |
| v3_pn_render_fact_hits | s_share | MT-ADV-004 | 0.836 |
| v3_pn_render_fact_hits | g_share | BW-S2-001 | -0.200 |
| v3_pn_render_fact_hits | g_share | BW-S2-002 | -0.200 |
| v3_pn_render_fact_hits | g_share | BW-S2-005 | 0.150 |
| v3_pn_render_fact_hits | g_share | KC-S2-001 | -0.050 |
| v3_pn_render_fact_hits | g_share | KC-S2-002 | -0.100 |
| v3_pn_render_fact_hits | g_share | KC-S2-003 | -0.050 |
| v3_pn_render_fact_hits | g_share | KC-S2-005 | 0.075 |
| v3_pn_render_fact_hits | g_share | MT-ADV-002 | 0.000 |
| v3_pn_render_fact_hits | g_share | MT-ADV-003 | -0.275 |
| v3_pn_render_fact_hits | g_share | MT-ADV-004 | -0.836 |
| v3_pn_render_fact_hits | net | BW-S2-001 | 0.200 |
| v3_pn_render_fact_hits | net | BW-S2-002 | 0.300 |
| v3_pn_render_fact_hits | net | BW-S2-005 | -0.050 |
| v3_pn_render_fact_hits | net | KC-S2-001 | -0.150 |
| v3_pn_render_fact_hits | net | KC-S2-002 | 0.350 |
| v3_pn_render_fact_hits | net | KC-S2-003 | 0.500 |
| v3_pn_render_fact_hits | net | KC-S2-005 | -0.075 |
| v3_pn_render_fact_hits | net | MT-ADV-002 | 0.050 |
| v3_pn_render_fact_hits | net | MT-ADV-003 | 0.375 |
| v3_pn_render_fact_hits | net | MT-ADV-004 | 0.836 |

## Agreement of the judges

| set | items | all judges equal | mean kappa |
|---|---|---|---|
| all | 599 | 92.7% | 0.825 |
| v2_passage_notes | 200 | 86.0% | 0.728 |
| v3_pn_render_fact | 200 | 94.5% | 0.860 |
| v3_pn_render_fact_hits | 199 | 97.5% | 0.921 |

| pair | items | equal labels | kappa |
|---|---|---|---|
| judge1 and judge2 | 599 | 92.7% | 0.825 |

## Kinds of U

| version | none | unsupported_detail | wrong_purpose_or_case | name_not_found | wrong_fact | wrong_name_form | not_usable | items with doubt |
|---|---|---|---|---|---|---|---|---|
| v2_passage_notes | 0.00 | 3.50 | 0.00 | 1.00 | 0.50 | 8.00 | 0.00 | 22 |
| v3_pn_render_fact | 0.00 | 1.50 | 0.00 | 3.00 | 2.00 | 0.00 | 0.00 | 19 |
| v3_pn_render_fact_hits | 0.00 | 1.50 | 0.50 | 0.00 | 2.00 | 0.50 | 0.00 | 19 |

## Notes

- The judges are AI models. The numbers are exploratory.
- The standard error is over stories.
- No sentence in this file says that a version is better.
