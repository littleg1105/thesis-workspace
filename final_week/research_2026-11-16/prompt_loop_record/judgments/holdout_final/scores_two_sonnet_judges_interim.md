# Judging scores: round j1

Judges: judge1, judge2. Items: 194. Stories scored: 5.

## Versions

| version | model | S | G | U | net (S - U) |
|---|---|---|---|---|---|
| v0_old | qwen3.8:27b | 72.0% | 6.0% | 22.0% | 50.0% |
| v0_old | gemma4:26b | 73.0% | 2.0% | 25.0% | 48.0% |
| v0_old | all_models | 72.5% | 4.0% | 23.5% | 49.0% |
| v3_pn_render_fact_hits | qwen3.8:27b | 64.0% | 14.0% | 22.0% | 42.0% |
| v3_pn_render_fact_hits | gemma4:26b | 84.1% | 9.9% | 6.0% | 78.1% |
| v3_pn_render_fact_hits | all_models | 74.1% | 11.9% | 14.0% | 60.1% |

## Failed generations (final, not in S, G or U)

| version | qwen3.8:27b | gemma4:26b |
|---|---|---|
| v0_old | 0 | 0 |
| v3_pn_render_fact_hits | 0 | 0 |

## Each version against the baseline

| version | metric | stories | mean difference | SE | up | equal | down | sign by model |
|---|---|---|---|---|---|---|---|---|
| v3_pn_render_fact_hits | u_share | 5 | -0.095 | 0.060 | 1 | 0 | 4 | qwen3.8:27b: 0, gemma4:26b: - |
| v3_pn_render_fact_hits | s_share | 5 | 0.016 | 0.102 | 4 | 0 | 1 | qwen3.8:27b: -, gemma4:26b: + |
| v3_pn_render_fact_hits | g_share | 5 | 0.079 | 0.058 | 3 | 1 | 1 | qwen3.8:27b: +, gemma4:26b: + |
| v3_pn_render_fact_hits | net | 5 | 0.111 | 0.157 | 4 | 0 | 1 | qwen3.8:27b: -, gemma4:26b: + |

## Differences by story

| version | metric | story | difference |
|---|---|---|---|
| v3_pn_render_fact_hits | u_share | BW-S2-003 | -0.225 |
| v3_pn_render_fact_hits | u_share | BW-S2-004 | -0.125 |
| v3_pn_render_fact_hits | u_share | KC-S2-004 | 0.125 |
| v3_pn_render_fact_hits | u_share | MT-ADV-001 | -0.075 |
| v3_pn_render_fact_hits | u_share | MT-ADV-005 | -0.175 |
| v3_pn_render_fact_hits | s_share | BW-S2-003 | 0.064 |
| v3_pn_render_fact_hits | s_share | BW-S2-004 | 0.014 |
| v3_pn_render_fact_hits | s_share | KC-S2-004 | -0.350 |
| v3_pn_render_fact_hits | s_share | MT-ADV-001 | 0.075 |
| v3_pn_render_fact_hits | s_share | MT-ADV-005 | 0.275 |
| v3_pn_render_fact_hits | g_share | BW-S2-003 | 0.161 |
| v3_pn_render_fact_hits | g_share | BW-S2-004 | 0.111 |
| v3_pn_render_fact_hits | g_share | KC-S2-004 | 0.225 |
| v3_pn_render_fact_hits | g_share | MT-ADV-001 | 0.000 |
| v3_pn_render_fact_hits | g_share | MT-ADV-005 | -0.100 |
| v3_pn_render_fact_hits | net | BW-S2-003 | 0.289 |
| v3_pn_render_fact_hits | net | BW-S2-004 | 0.139 |
| v3_pn_render_fact_hits | net | KC-S2-004 | -0.475 |
| v3_pn_render_fact_hits | net | MT-ADV-001 | 0.150 |
| v3_pn_render_fact_hits | net | MT-ADV-005 | 0.450 |

## Agreement of the judges

| set | items | all judges equal | mean kappa |
|---|---|---|---|
| all | 194 | 81.4% | 0.569 |
| v0_old | 100 | 81.0% | 0.547 |
| v3_pn_render_fact_hits | 94 | 81.9% | 0.585 |

| pair | items | equal labels | kappa |
|---|---|---|---|
| judge1 and judge2 | 194 | 81.4% | 0.569 |

## Kinds of U

| version | none | unsupported_detail | wrong_purpose_or_case | name_not_found | wrong_fact | wrong_name_form | not_usable | items with doubt |
|---|---|---|---|---|---|---|---|---|
| v0_old | 0.00 | 7.50 | 10.50 | 1.00 | 1.00 | 3.50 | 0.00 | 42 |
| v3_pn_render_fact_hits | 0.00 | 3.50 | 1.50 | 3.00 | 2.00 | 3.00 | 1.00 | 16 |

## Notes

- The judges are AI models. The numbers are exploratory.
- The standard error is over stories.
- No sentence in this file says that a version is better.
