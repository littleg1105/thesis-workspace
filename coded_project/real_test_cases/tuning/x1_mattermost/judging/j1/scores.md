# Judging scores: round j1

Judges: final. Items: 190. Stories scored: 8.

## Versions

| version | model | S | G | U | net (S - U) |
|---|---|---|---|---|---|
| v0_old | qwen3.8:27b | 58.3% | 16.7% | 25.0% | 33.3% |
| v0_old | gemma4:26b | 66.7% | 4.2% | 29.2% | 37.5% |
| v0_old | all_models | 62.5% | 10.4% | 27.1% | 35.4% |
| v3_pn_render_fact_hits | qwen3.8:27b | 70.8% | 22.9% | 6.2% | 64.6% |
| v3_pn_render_fact_hits | gemma4:26b | 77.1% | 22.9% | 0.0% | 77.1% |
| v3_pn_render_fact_hits | all_models | 74.0% | 22.9% | 3.1% | 70.8% |

## Failed generations (final, not in S, G or U)

| version | qwen3.8:27b | gemma4:26b |
|---|---|---|
| v0_old | 0 | 0 |
| v3_pn_render_fact_hits | 0 | 0 |

## Each version against the baseline

| version | metric | stories | mean difference | SE | up | equal | down | sign by model |
|---|---|---|---|---|---|---|---|---|
| v3_pn_render_fact_hits | u_share | 8 | -0.240 | 0.040 | 0 | 1 | 7 | qwen3.8:27b: -, gemma4:26b: - |
| v3_pn_render_fact_hits | s_share | 8 | 0.115 | 0.067 | 5 | 1 | 2 | qwen3.8:27b: +, gemma4:26b: + |
| v3_pn_render_fact_hits | g_share | 8 | 0.125 | 0.045 | 6 | 1 | 1 | qwen3.8:27b: +, gemma4:26b: + |
| v3_pn_render_fact_hits | net | 8 | 0.354 | 0.101 | 7 | 0 | 1 | qwen3.8:27b: +, gemma4:26b: + |

## Differences by story

| version | metric | story | difference |
|---|---|---|---|
| v3_pn_render_fact_hits | u_share | MM-US-001 | -0.333 |
| v3_pn_render_fact_hits | u_share | MM-US-002 | -0.250 |
| v3_pn_render_fact_hits | u_share | MM-US-003 | -0.333 |
| v3_pn_render_fact_hits | u_share | MM-US-004 | -0.250 |
| v3_pn_render_fact_hits | u_share | MM-US-005 | -0.333 |
| v3_pn_render_fact_hits | u_share | MM-US-006 | -0.250 |
| v3_pn_render_fact_hits | u_share | MM-US-007 | -0.167 |
| v3_pn_render_fact_hits | u_share | MM-US-008 | 0.000 |
| v3_pn_render_fact_hits | s_share | MM-US-001 | 0.417 |
| v3_pn_render_fact_hits | s_share | MM-US-002 | 0.250 |
| v3_pn_render_fact_hits | s_share | MM-US-003 | 0.167 |
| v3_pn_render_fact_hits | s_share | MM-US-004 | -0.083 |
| v3_pn_render_fact_hits | s_share | MM-US-005 | 0.167 |
| v3_pn_render_fact_hits | s_share | MM-US-006 | 0.167 |
| v3_pn_render_fact_hits | s_share | MM-US-007 | 0.000 |
| v3_pn_render_fact_hits | s_share | MM-US-008 | -0.167 |
| v3_pn_render_fact_hits | g_share | MM-US-001 | -0.083 |
| v3_pn_render_fact_hits | g_share | MM-US-002 | 0.000 |
| v3_pn_render_fact_hits | g_share | MM-US-003 | 0.167 |
| v3_pn_render_fact_hits | g_share | MM-US-004 | 0.333 |
| v3_pn_render_fact_hits | g_share | MM-US-005 | 0.167 |
| v3_pn_render_fact_hits | g_share | MM-US-006 | 0.083 |
| v3_pn_render_fact_hits | g_share | MM-US-007 | 0.167 |
| v3_pn_render_fact_hits | g_share | MM-US-008 | 0.167 |
| v3_pn_render_fact_hits | net | MM-US-001 | 0.750 |
| v3_pn_render_fact_hits | net | MM-US-002 | 0.500 |
| v3_pn_render_fact_hits | net | MM-US-003 | 0.500 |
| v3_pn_render_fact_hits | net | MM-US-004 | 0.167 |
| v3_pn_render_fact_hits | net | MM-US-005 | 0.500 |
| v3_pn_render_fact_hits | net | MM-US-006 | 0.417 |
| v3_pn_render_fact_hits | net | MM-US-007 | 0.167 |
| v3_pn_render_fact_hits | net | MM-US-008 | -0.167 |

## Agreement of the judges

Only one judge: no agreement.

## Kinds of U

| version | none | unsupported_detail | wrong_purpose_or_case | name_not_found | wrong_fact | wrong_name_form | not_usable | items with doubt |
|---|---|---|---|---|---|---|---|---|
| v0_old | 0.00 | 10.00 | 6.00 | 6.00 | 0.00 | 4.00 | 0.00 | 20 |
| v3_pn_render_fact_hits | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 3.00 | 0.00 | 2 |

## Notes

- The judges are AI models. The numbers are exploratory.
- The standard error is over stories.
- No sentence in this file says that a version is better.
- Only one judge, so there is no agreement.
