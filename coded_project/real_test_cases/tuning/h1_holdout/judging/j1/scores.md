# Judging scores: round j1

Judges: final. Items: 194. Stories scored: 5.

## Versions

| version | model | S | G | U | net (S - U) |
|---|---|---|---|---|---|
| v0_old | qwen3.8:27b | 74.0% | 4.0% | 22.0% | 52.0% |
| v0_old | gemma4:26b | 76.0% | 0.0% | 24.0% | 52.0% |
| v0_old | all_models | 75.0% | 2.0% | 23.0% | 52.0% |
| v3_pn_render_fact_hits | qwen3.8:27b | 72.0% | 8.0% | 20.0% | 52.0% |
| v3_pn_render_fact_hits | gemma4:26b | 85.6% | 8.4% | 6.0% | 79.6% |
| v3_pn_render_fact_hits | all_models | 78.8% | 8.2% | 13.0% | 65.8% |

## Failed generations (final, not in S, G or U)

| version | qwen3.8:27b | gemma4:26b |
|---|---|---|
| v0_old | 0 | 0 |
| v3_pn_render_fact_hits | 0 | 0 |

## Each version against the baseline

| version | metric | stories | mean difference | SE | up | equal | down | sign by model |
|---|---|---|---|---|---|---|---|---|
| v3_pn_render_fact_hits | u_share | 5 | -0.100 | 0.079 | 1 | 0 | 4 | qwen3.8:27b: -, gemma4:26b: - |
| v3_pn_render_fact_hits | s_share | 5 | 0.038 | 0.124 | 4 | 0 | 1 | qwen3.8:27b: -, gemma4:26b: + |
| v3_pn_render_fact_hits | g_share | 5 | 0.062 | 0.061 | 2 | 1 | 2 | qwen3.8:27b: +, gemma4:26b: + |
| v3_pn_render_fact_hits | net | 5 | 0.138 | 0.198 | 4 | 0 | 1 | qwen3.8:27b: 0, gemma4:26b: + |

## Differences by story

| version | metric | story | difference |
|---|---|---|---|
| v3_pn_render_fact_hits | u_share | BW-S2-003 | -0.250 |
| v3_pn_render_fact_hits | u_share | BW-S2-004 | -0.100 |
| v3_pn_render_fact_hits | u_share | KC-S2-004 | 0.200 |
| v3_pn_render_fact_hits | u_share | MT-ADV-001 | -0.200 |
| v3_pn_render_fact_hits | u_share | MT-ADV-005 | -0.150 |
| v3_pn_render_fact_hits | s_share | BW-S2-003 | 0.089 |
| v3_pn_render_fact_hits | s_share | BW-S2-004 | 0.150 |
| v3_pn_render_fact_hits | s_share | KC-S2-004 | -0.450 |
| v3_pn_render_fact_hits | s_share | MT-ADV-001 | 0.200 |
| v3_pn_render_fact_hits | s_share | MT-ADV-005 | 0.200 |
| v3_pn_render_fact_hits | g_share | BW-S2-003 | 0.161 |
| v3_pn_render_fact_hits | g_share | BW-S2-004 | -0.050 |
| v3_pn_render_fact_hits | g_share | KC-S2-004 | 0.250 |
| v3_pn_render_fact_hits | g_share | MT-ADV-001 | 0.000 |
| v3_pn_render_fact_hits | g_share | MT-ADV-005 | -0.050 |
| v3_pn_render_fact_hits | net | BW-S2-003 | 0.339 |
| v3_pn_render_fact_hits | net | BW-S2-004 | 0.250 |
| v3_pn_render_fact_hits | net | KC-S2-004 | -0.650 |
| v3_pn_render_fact_hits | net | MT-ADV-001 | 0.400 |
| v3_pn_render_fact_hits | net | MT-ADV-005 | 0.350 |

## Agreement of the judges

Only one judge: no agreement.

## Kinds of U

| version | none | unsupported_detail | wrong_purpose_or_case | name_not_found | wrong_fact | wrong_name_form | not_usable | items with doubt |
|---|---|---|---|---|---|---|---|---|
| v0_old | 0.00 | 10.00 | 9.00 | 1.00 | 0.00 | 3.00 | 0.00 | 32 |
| v3_pn_render_fact_hits | 0.00 | 1.00 | 3.00 | 6.00 | 2.00 | 0.00 | 1.00 | 7 |

## Notes

- The judges are AI models. The numbers are exploratory.
- The standard error is over stories.
- No sentence in this file says that a version is better.
- Only one judge, so there is no agreement.
