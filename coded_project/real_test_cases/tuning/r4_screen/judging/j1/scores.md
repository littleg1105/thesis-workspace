# Judging scores: round j1

Judges: judge1. Items: 597. Stories scored: 10.

## Versions

| version | model | S | G | U | net (S - U) |
|---|---|---|---|---|---|
| v2_passage_notes | qwen3.8:27b | 58.3% | 28.3% | 13.3% | 45.0% |
| v2_passage_notes | gemma4:26b | 60.0% | 36.7% | 3.3% | 56.7% |
| v2_passage_notes | all_models | 59.2% | 32.5% | 8.3% | 50.8% |
| v3_pn_render | qwen3.8:27b | 56.7% | 33.3% | 10.0% | 46.7% |
| v3_pn_render | gemma4:26b | 65.3% | 31.3% | 3.3% | 62.0% |
| v3_pn_render | all_models | 61.0% | 32.3% | 6.7% | 54.3% |
| v3_pn_render_fact | qwen3.8:27b | 86.7% | 5.0% | 8.3% | 78.3% |
| v3_pn_render_fact | gemma4:26b | 70.0% | 30.0% | 0.0% | 70.0% |
| v3_pn_render_fact | all_models | 78.3% | 17.5% | 4.2% | 74.2% |
| v3_pn_render_fact_hits | qwen3.8:27b | 88.3% | 5.0% | 6.7% | 81.7% |
| v3_pn_render_fact_hits | gemma4:26b | 76.7% | 21.7% | 1.7% | 75.0% |
| v3_pn_render_fact_hits | all_models | 82.5% | 13.3% | 4.2% | 78.3% |
| v3_pn_render_hits | qwen3.8:27b | 68.3% | 28.3% | 3.3% | 65.0% |
| v3_pn_render_hits | gemma4:26b | 76.3% | 23.7% | 0.0% | 76.3% |
| v3_pn_render_hits | all_models | 72.3% | 26.0% | 1.7% | 70.7% |

## Failed generations (final, not in S, G or U)

| version | qwen3.8:27b | gemma4:26b |
|---|---|---|
| v2_passage_notes | 0 | 0 |
| v3_pn_render | 0 | 0 |
| v3_pn_render_fact | 0 | 0 |
| v3_pn_render_fact_hits | 0 | 0 |
| v3_pn_render_hits | 0 | 0 |

## Each version against the baseline

| version | metric | stories | mean difference | SE | up | equal | down | sign by model |
|---|---|---|---|---|---|---|---|---|
| v3_pn_render | u_share | 10 | -0.017 | 0.032 | 1 | 7 | 2 | qwen3.8:27b: -, gemma4:26b: 0 |
| v3_pn_render | s_share | 10 | 0.018 | 0.054 | 5 | 1 | 4 | qwen3.8:27b: -, gemma4:26b: + |
| v3_pn_render | g_share | 10 | -0.002 | 0.034 | 4 | 2 | 4 | qwen3.8:27b: +, gemma4:26b: - |
| v3_pn_render | net | 10 | 0.035 | 0.083 | 5 | 1 | 4 | qwen3.8:27b: +, gemma4:26b: + |
| v3_pn_render_fact | u_share | 10 | -0.042 | 0.033 | 2 | 4 | 4 | qwen3.8:27b: -, gemma4:26b: - |
| v3_pn_render_fact | s_share | 10 | 0.192 | 0.086 | 7 | 0 | 3 | qwen3.8:27b: +, gemma4:26b: + |
| v3_pn_render_fact | g_share | 10 | -0.150 | 0.074 | 2 | 1 | 7 | qwen3.8:27b: -, gemma4:26b: - |
| v3_pn_render_fact | net | 10 | 0.233 | 0.107 | 7 | 0 | 3 | qwen3.8:27b: +, gemma4:26b: + |
| v3_pn_render_fact_hits | u_share | 10 | -0.042 | 0.047 | 2 | 5 | 3 | qwen3.8:27b: -, gemma4:26b: - |
| v3_pn_render_fact_hits | s_share | 10 | 0.233 | 0.112 | 6 | 1 | 3 | qwen3.8:27b: +, gemma4:26b: + |
| v3_pn_render_fact_hits | g_share | 10 | -0.192 | 0.097 | 2 | 1 | 7 | qwen3.8:27b: -, gemma4:26b: - |
| v3_pn_render_fact_hits | net | 10 | 0.275 | 0.142 | 6 | 1 | 3 | qwen3.8:27b: +, gemma4:26b: + |
| v3_pn_render_hits | u_share | 10 | -0.067 | 0.039 | 0 | 7 | 3 | qwen3.8:27b: -, gemma4:26b: - |
| v3_pn_render_hits | s_share | 10 | 0.132 | 0.076 | 5 | 3 | 2 | qwen3.8:27b: +, gemma4:26b: + |
| v3_pn_render_hits | g_share | 10 | -0.065 | 0.067 | 2 | 5 | 3 | qwen3.8:27b: 0, gemma4:26b: - |
| v3_pn_render_hits | net | 10 | 0.198 | 0.099 | 5 | 3 | 2 | qwen3.8:27b: +, gemma4:26b: + |

## Differences by story

| version | metric | story | difference |
|---|---|---|---|
| v3_pn_render | u_share | BW-S2-001 | 0.000 |
| v3_pn_render | u_share | BW-S2-002 | 0.000 |
| v3_pn_render | u_share | BW-S2-005 | 0.000 |
| v3_pn_render | u_share | KC-S2-001 | 0.167 |
| v3_pn_render | u_share | KC-S2-002 | -0.250 |
| v3_pn_render | u_share | KC-S2-003 | 0.000 |
| v3_pn_render | u_share | KC-S2-005 | -0.083 |
| v3_pn_render | u_share | MT-ADV-002 | 0.000 |
| v3_pn_render | u_share | MT-ADV-003 | 0.000 |
| v3_pn_render | u_share | MT-ADV-004 | 0.000 |
| v3_pn_render | s_share | BW-S2-001 | 0.083 |
| v3_pn_render | s_share | BW-S2-002 | -0.083 |
| v3_pn_render | s_share | BW-S2-005 | -0.167 |
| v3_pn_render | s_share | KC-S2-001 | -0.250 |
| v3_pn_render | s_share | KC-S2-002 | 0.333 |
| v3_pn_render | s_share | KC-S2-003 | 0.083 |
| v3_pn_render | s_share | KC-S2-005 | 0.083 |
| v3_pn_render | s_share | MT-ADV-002 | 0.000 |
| v3_pn_render | s_share | MT-ADV-003 | -0.083 |
| v3_pn_render | s_share | MT-ADV-004 | 0.183 |
| v3_pn_render | g_share | BW-S2-001 | -0.083 |
| v3_pn_render | g_share | BW-S2-002 | 0.083 |
| v3_pn_render | g_share | BW-S2-005 | 0.167 |
| v3_pn_render | g_share | KC-S2-001 | 0.083 |
| v3_pn_render | g_share | KC-S2-002 | -0.083 |
| v3_pn_render | g_share | KC-S2-003 | -0.083 |
| v3_pn_render | g_share | KC-S2-005 | 0.000 |
| v3_pn_render | g_share | MT-ADV-002 | 0.000 |
| v3_pn_render | g_share | MT-ADV-003 | 0.083 |
| v3_pn_render | g_share | MT-ADV-004 | -0.183 |
| v3_pn_render | net | BW-S2-001 | 0.083 |
| v3_pn_render | net | BW-S2-002 | -0.083 |
| v3_pn_render | net | BW-S2-005 | -0.167 |
| v3_pn_render | net | KC-S2-001 | -0.417 |
| v3_pn_render | net | KC-S2-002 | 0.583 |
| v3_pn_render | net | KC-S2-003 | 0.083 |
| v3_pn_render | net | KC-S2-005 | 0.167 |
| v3_pn_render | net | MT-ADV-002 | 0.000 |
| v3_pn_render | net | MT-ADV-003 | -0.083 |
| v3_pn_render | net | MT-ADV-004 | 0.183 |
| v3_pn_render_fact | u_share | BW-S2-001 | 0.000 |
| v3_pn_render_fact | u_share | BW-S2-002 | 0.000 |
| v3_pn_render_fact | u_share | BW-S2-005 | -0.083 |
| v3_pn_render_fact | u_share | KC-S2-001 | 0.083 |
| v3_pn_render_fact | u_share | KC-S2-002 | -0.167 |
| v3_pn_render_fact | u_share | KC-S2-003 | -0.250 |
| v3_pn_render_fact | u_share | KC-S2-005 | -0.083 |
| v3_pn_render_fact | u_share | MT-ADV-002 | 0.083 |
| v3_pn_render_fact | u_share | MT-ADV-003 | 0.000 |
| v3_pn_render_fact | u_share | MT-ADV-004 | 0.000 |
| v3_pn_render_fact | s_share | BW-S2-001 | 0.250 |
| v3_pn_render_fact | s_share | BW-S2-002 | 0.167 |
| v3_pn_render_fact | s_share | BW-S2-005 | 0.417 |
| v3_pn_render_fact | s_share | KC-S2-001 | -0.250 |
| v3_pn_render_fact | s_share | KC-S2-002 | 0.333 |
| v3_pn_render_fact | s_share | KC-S2-003 | 0.333 |
| v3_pn_render_fact | s_share | KC-S2-005 | 0.167 |
| v3_pn_render_fact | s_share | MT-ADV-002 | -0.083 |
| v3_pn_render_fact | s_share | MT-ADV-003 | -0.083 |
| v3_pn_render_fact | s_share | MT-ADV-004 | 0.667 |
| v3_pn_render_fact | g_share | BW-S2-001 | -0.250 |
| v3_pn_render_fact | g_share | BW-S2-002 | -0.167 |
| v3_pn_render_fact | g_share | BW-S2-005 | -0.333 |
| v3_pn_render_fact | g_share | KC-S2-001 | 0.167 |
| v3_pn_render_fact | g_share | KC-S2-002 | -0.167 |
| v3_pn_render_fact | g_share | KC-S2-003 | -0.083 |
| v3_pn_render_fact | g_share | KC-S2-005 | -0.083 |
| v3_pn_render_fact | g_share | MT-ADV-002 | 0.000 |
| v3_pn_render_fact | g_share | MT-ADV-003 | 0.083 |
| v3_pn_render_fact | g_share | MT-ADV-004 | -0.667 |
| v3_pn_render_fact | net | BW-S2-001 | 0.250 |
| v3_pn_render_fact | net | BW-S2-002 | 0.167 |
| v3_pn_render_fact | net | BW-S2-005 | 0.500 |
| v3_pn_render_fact | net | KC-S2-001 | -0.333 |
| v3_pn_render_fact | net | KC-S2-002 | 0.500 |
| v3_pn_render_fact | net | KC-S2-003 | 0.583 |
| v3_pn_render_fact | net | KC-S2-005 | 0.250 |
| v3_pn_render_fact | net | MT-ADV-002 | -0.167 |
| v3_pn_render_fact | net | MT-ADV-003 | -0.083 |
| v3_pn_render_fact | net | MT-ADV-004 | 0.667 |
| v3_pn_render_fact_hits | u_share | BW-S2-001 | 0.000 |
| v3_pn_render_fact_hits | u_share | BW-S2-002 | 0.000 |
| v3_pn_render_fact_hits | u_share | BW-S2-005 | -0.083 |
| v3_pn_render_fact_hits | u_share | KC-S2-001 | 0.000 |
| v3_pn_render_fact_hits | u_share | KC-S2-002 | -0.333 |
| v3_pn_render_fact_hits | u_share | KC-S2-003 | -0.250 |
| v3_pn_render_fact_hits | u_share | KC-S2-005 | 0.167 |
| v3_pn_render_fact_hits | u_share | MT-ADV-002 | 0.000 |
| v3_pn_render_fact_hits | u_share | MT-ADV-003 | 0.083 |
| v3_pn_render_fact_hits | u_share | MT-ADV-004 | 0.000 |
| v3_pn_render_fact_hits | s_share | BW-S2-001 | 0.417 |
| v3_pn_render_fact_hits | s_share | BW-S2-002 | 0.167 |
| v3_pn_render_fact_hits | s_share | BW-S2-005 | 0.333 |
| v3_pn_render_fact_hits | s_share | KC-S2-001 | -0.083 |
| v3_pn_render_fact_hits | s_share | KC-S2-002 | 0.583 |
| v3_pn_render_fact_hits | s_share | KC-S2-003 | 0.333 |
| v3_pn_render_fact_hits | s_share | KC-S2-005 | -0.083 |
| v3_pn_render_fact_hits | s_share | MT-ADV-002 | 0.000 |
| v3_pn_render_fact_hits | s_share | MT-ADV-003 | -0.250 |
| v3_pn_render_fact_hits | s_share | MT-ADV-004 | 0.917 |
| v3_pn_render_fact_hits | g_share | BW-S2-001 | -0.417 |
| v3_pn_render_fact_hits | g_share | BW-S2-002 | -0.167 |
| v3_pn_render_fact_hits | g_share | BW-S2-005 | -0.250 |
| v3_pn_render_fact_hits | g_share | KC-S2-001 | 0.083 |
| v3_pn_render_fact_hits | g_share | KC-S2-002 | -0.250 |
| v3_pn_render_fact_hits | g_share | KC-S2-003 | -0.083 |
| v3_pn_render_fact_hits | g_share | KC-S2-005 | -0.083 |
| v3_pn_render_fact_hits | g_share | MT-ADV-002 | 0.000 |
| v3_pn_render_fact_hits | g_share | MT-ADV-003 | 0.167 |
| v3_pn_render_fact_hits | g_share | MT-ADV-004 | -0.917 |
| v3_pn_render_fact_hits | net | BW-S2-001 | 0.417 |
| v3_pn_render_fact_hits | net | BW-S2-002 | 0.167 |
| v3_pn_render_fact_hits | net | BW-S2-005 | 0.417 |
| v3_pn_render_fact_hits | net | KC-S2-001 | -0.083 |
| v3_pn_render_fact_hits | net | KC-S2-002 | 0.917 |
| v3_pn_render_fact_hits | net | KC-S2-003 | 0.583 |
| v3_pn_render_fact_hits | net | KC-S2-005 | -0.250 |
| v3_pn_render_fact_hits | net | MT-ADV-002 | 0.000 |
| v3_pn_render_fact_hits | net | MT-ADV-003 | -0.333 |
| v3_pn_render_fact_hits | net | MT-ADV-004 | 0.917 |
| v3_pn_render_hits | u_share | BW-S2-001 | 0.000 |
| v3_pn_render_hits | u_share | BW-S2-002 | 0.000 |
| v3_pn_render_hits | u_share | BW-S2-005 | -0.083 |
| v3_pn_render_hits | u_share | KC-S2-001 | 0.000 |
| v3_pn_render_hits | u_share | KC-S2-002 | -0.333 |
| v3_pn_render_hits | u_share | KC-S2-003 | -0.250 |
| v3_pn_render_hits | u_share | KC-S2-005 | 0.000 |
| v3_pn_render_hits | u_share | MT-ADV-002 | 0.000 |
| v3_pn_render_hits | u_share | MT-ADV-003 | 0.000 |
| v3_pn_render_hits | u_share | MT-ADV-004 | 0.000 |
| v3_pn_render_hits | s_share | BW-S2-001 | 0.083 |
| v3_pn_render_hits | s_share | BW-S2-002 | 0.000 |
| v3_pn_render_hits | s_share | BW-S2-005 | 0.083 |
| v3_pn_render_hits | s_share | KC-S2-001 | -0.083 |
| v3_pn_render_hits | s_share | KC-S2-002 | 0.417 |
| v3_pn_render_hits | s_share | KC-S2-003 | 0.250 |
| v3_pn_render_hits | s_share | KC-S2-005 | -0.083 |
| v3_pn_render_hits | s_share | MT-ADV-002 | 0.000 |
| v3_pn_render_hits | s_share | MT-ADV-003 | 0.000 |
| v3_pn_render_hits | s_share | MT-ADV-004 | 0.650 |
| v3_pn_render_hits | g_share | BW-S2-001 | -0.083 |
| v3_pn_render_hits | g_share | BW-S2-002 | 0.000 |
| v3_pn_render_hits | g_share | BW-S2-005 | 0.000 |
| v3_pn_render_hits | g_share | KC-S2-001 | 0.083 |
| v3_pn_render_hits | g_share | KC-S2-002 | -0.083 |
| v3_pn_render_hits | g_share | KC-S2-003 | 0.000 |
| v3_pn_render_hits | g_share | KC-S2-005 | 0.083 |
| v3_pn_render_hits | g_share | MT-ADV-002 | 0.000 |
| v3_pn_render_hits | g_share | MT-ADV-003 | 0.000 |
| v3_pn_render_hits | g_share | MT-ADV-004 | -0.650 |
| v3_pn_render_hits | net | BW-S2-001 | 0.083 |
| v3_pn_render_hits | net | BW-S2-002 | 0.000 |
| v3_pn_render_hits | net | BW-S2-005 | 0.167 |
| v3_pn_render_hits | net | KC-S2-001 | -0.083 |
| v3_pn_render_hits | net | KC-S2-002 | 0.750 |
| v3_pn_render_hits | net | KC-S2-003 | 0.500 |
| v3_pn_render_hits | net | KC-S2-005 | -0.083 |
| v3_pn_render_hits | net | MT-ADV-002 | 0.000 |
| v3_pn_render_hits | net | MT-ADV-003 | 0.000 |
| v3_pn_render_hits | net | MT-ADV-004 | 0.650 |

## Agreement of the judges

Only one judge: no agreement.

## Kinds of U

| version | none | unsupported_detail | wrong_purpose_or_case | name_not_found | wrong_fact | wrong_name_form | not_usable | items with doubt |
|---|---|---|---|---|---|---|---|---|
| v2_passage_notes | 0.00 | 3.00 | 2.00 | 0.00 | 0.00 | 5.00 | 0.00 | 8 |
| v3_pn_render | 0.00 | 3.00 | 1.00 | 0.00 | 4.00 | 0.00 | 0.00 | 12 |
| v3_pn_render_fact | 0.00 | 3.00 | 0.00 | 2.00 | 0.00 | 0.00 | 0.00 | 6 |
| v3_pn_render_fact_hits | 0.00 | 2.00 | 1.00 | 2.00 | 0.00 | 0.00 | 0.00 | 1 |
| v3_pn_render_hits | 0.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 0.00 | 17 |

## Notes

- The judges are AI models. The numbers are exploratory.
- The standard error is over stories.
- No sentence in this file says that a version is better.
- Only one judge, so there is no agreement.
