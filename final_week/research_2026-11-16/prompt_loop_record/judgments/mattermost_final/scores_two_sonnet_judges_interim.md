# Judging scores: round j1

Judges: judge1, judge2. Items: 190. Stories scored: 8.

## Versions

| version | model | S | G | U | net (S - U) |
|---|---|---|---|---|---|
| v0_old | qwen3.8:27b | 59.4% | 15.6% | 25.0% | 34.4% |
| v0_old | gemma4:26b | 68.8% | 4.2% | 27.1% | 41.7% |
| v0_old | all_models | 64.1% | 9.9% | 26.0% | 38.0% |
| v3_pn_render_fact_hits | qwen3.8:27b | 71.9% | 22.9% | 5.2% | 66.7% |
| v3_pn_render_fact_hits | gemma4:26b | 77.1% | 22.9% | 0.0% | 77.1% |
| v3_pn_render_fact_hits | all_models | 74.5% | 22.9% | 2.6% | 71.9% |

## Failed generations (final, not in S, G or U)

| version | qwen3.8:27b | gemma4:26b |
|---|---|---|
| v0_old | 0 | 0 |
| v3_pn_render_fact_hits | 0 | 0 |

## Each version against the baseline

| version | metric | stories | mean difference | SE | up | equal | down | sign by model |
|---|---|---|---|---|---|---|---|---|
| v3_pn_render_fact_hits | u_share | 8 | -0.234 | 0.041 | 0 | 1 | 7 | qwen3.8:27b: -, gemma4:26b: - |
| v3_pn_render_fact_hits | s_share | 8 | 0.104 | 0.067 | 5 | 1 | 2 | qwen3.8:27b: +, gemma4:26b: + |
| v3_pn_render_fact_hits | g_share | 8 | 0.130 | 0.041 | 6 | 1 | 1 | qwen3.8:27b: +, gemma4:26b: + |
| v3_pn_render_fact_hits | net | 8 | 0.339 | 0.103 | 7 | 0 | 1 | qwen3.8:27b: +, gemma4:26b: + |

## Differences by story

| version | metric | story | difference |
|---|---|---|---|
| v3_pn_render_fact_hits | u_share | MM-US-001 | -0.333 |
| v3_pn_render_fact_hits | u_share | MM-US-002 | -0.292 |
| v3_pn_render_fact_hits | u_share | MM-US-003 | -0.333 |
| v3_pn_render_fact_hits | u_share | MM-US-004 | -0.208 |
| v3_pn_render_fact_hits | u_share | MM-US-005 | -0.333 |
| v3_pn_render_fact_hits | u_share | MM-US-006 | -0.208 |
| v3_pn_render_fact_hits | u_share | MM-US-007 | -0.167 |
| v3_pn_render_fact_hits | u_share | MM-US-008 | 0.000 |
| v3_pn_render_fact_hits | s_share | MM-US-001 | 0.375 |
| v3_pn_render_fact_hits | s_share | MM-US-002 | 0.292 |
| v3_pn_render_fact_hits | s_share | MM-US-003 | 0.167 |
| v3_pn_render_fact_hits | s_share | MM-US-004 | -0.125 |
| v3_pn_render_fact_hits | s_share | MM-US-005 | 0.167 |
| v3_pn_render_fact_hits | s_share | MM-US-006 | 0.125 |
| v3_pn_render_fact_hits | s_share | MM-US-007 | 0.000 |
| v3_pn_render_fact_hits | s_share | MM-US-008 | -0.167 |
| v3_pn_render_fact_hits | g_share | MM-US-001 | -0.042 |
| v3_pn_render_fact_hits | g_share | MM-US-002 | 0.000 |
| v3_pn_render_fact_hits | g_share | MM-US-003 | 0.167 |
| v3_pn_render_fact_hits | g_share | MM-US-004 | 0.333 |
| v3_pn_render_fact_hits | g_share | MM-US-005 | 0.167 |
| v3_pn_render_fact_hits | g_share | MM-US-006 | 0.083 |
| v3_pn_render_fact_hits | g_share | MM-US-007 | 0.167 |
| v3_pn_render_fact_hits | g_share | MM-US-008 | 0.167 |
| v3_pn_render_fact_hits | net | MM-US-001 | 0.708 |
| v3_pn_render_fact_hits | net | MM-US-002 | 0.583 |
| v3_pn_render_fact_hits | net | MM-US-003 | 0.500 |
| v3_pn_render_fact_hits | net | MM-US-004 | 0.083 |
| v3_pn_render_fact_hits | net | MM-US-005 | 0.500 |
| v3_pn_render_fact_hits | net | MM-US-006 | 0.333 |
| v3_pn_render_fact_hits | net | MM-US-007 | 0.167 |
| v3_pn_render_fact_hits | net | MM-US-008 | -0.167 |

## Agreement of the judges

| set | items | all judges equal | mean kappa |
|---|---|---|---|
| all | 190 | 96.8% | 0.934 |
| v0_old | 96 | 94.8% | 0.898 |
| v3_pn_render_fact_hits | 94 | 98.9% | 0.973 |

| pair | items | equal labels | kappa |
|---|---|---|---|
| judge1 and judge2 | 190 | 96.8% | 0.934 |

## Kinds of U

| version | none | unsupported_detail | wrong_purpose_or_case | name_not_found | wrong_fact | wrong_name_form | not_usable | items with doubt |
|---|---|---|---|---|---|---|---|---|
| v0_old | 0.00 | 10.00 | 5.00 | 7.00 | 0.00 | 3.00 | 0.00 | 23 |
| v3_pn_render_fact_hits | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 2.50 | 0.00 | 4 |

## Notes

- The judges are AI models. The numbers are exploratory.
- The standard error is over stories.
- No sentence in this file says that a version is better.
