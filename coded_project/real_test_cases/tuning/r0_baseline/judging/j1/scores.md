# Judging scores: round j1

Judges: judge1, judge2. Items: 240. Stories scored: 10.

## Versions

| version | model | S | G | U | net (S - U) |
|---|---|---|---|---|---|
| t_drop_hits | qwen3.8:27b | 55.0% | 22.5% | 22.5% | 32.5% |
| t_drop_hits | gemma4:26b | 59.2% | 13.3% | 27.5% | 31.7% |
| t_drop_hits | all_models | 57.1% | 17.9% | 25.0% | 32.1% |
| v0_old | qwen3.8:27b | 51.7% | 19.2% | 29.2% | 22.5% |
| v0_old | gemma4:26b | 56.7% | 5.8% | 37.5% | 19.2% |
| v0_old | all_models | 54.2% | 12.5% | 33.3% | 20.8% |

## Failed generations (final, not in S, G or U)

| version | qwen3.8:27b | gemma4:26b |
|---|---|---|
| t_drop_hits | 0 | 0 |
| v0_old | 0 | 0 |

## Each version against the baseline

| version | metric | stories | mean difference | SE | up | equal | down | sign by model |
|---|---|---|---|---|---|---|---|---|
| t_drop_hits | u_share | 10 | -0.083 | 0.058 | 4 | 0 | 6 | qwen3.8:27b: -, gemma4:26b: - |
| t_drop_hits | s_share | 10 | 0.029 | 0.056 | 4 | 0 | 6 | qwen3.8:27b: +, gemma4:26b: + |
| t_drop_hits | g_share | 10 | 0.054 | 0.031 | 5 | 4 | 1 | qwen3.8:27b: +, gemma4:26b: + |
| t_drop_hits | net | 10 | 0.113 | 0.110 | 4 | 1 | 5 | qwen3.8:27b: +, gemma4:26b: + |

## Differences by story

| version | metric | story | difference |
|---|---|---|---|
| t_drop_hits | u_share | BW-S2-001 | -0.125 |
| t_drop_hits | u_share | BW-S2-002 | 0.042 |
| t_drop_hits | u_share | BW-S2-005 | -0.458 |
| t_drop_hits | u_share | KC-S2-001 | -0.125 |
| t_drop_hits | u_share | KC-S2-002 | 0.167 |
| t_drop_hits | u_share | KC-S2-003 | 0.042 |
| t_drop_hits | u_share | KC-S2-005 | -0.083 |
| t_drop_hits | u_share | MT-ADV-002 | -0.292 |
| t_drop_hits | u_share | MT-ADV-003 | 0.042 |
| t_drop_hits | u_share | MT-ADV-004 | -0.042 |
| t_drop_hits | s_share | BW-S2-001 | -0.125 |
| t_drop_hits | s_share | BW-S2-002 | -0.042 |
| t_drop_hits | s_share | BW-S2-005 | 0.417 |
| t_drop_hits | s_share | KC-S2-001 | 0.125 |
| t_drop_hits | s_share | KC-S2-002 | -0.167 |
| t_drop_hits | s_share | KC-S2-003 | -0.083 |
| t_drop_hits | s_share | KC-S2-005 | 0.167 |
| t_drop_hits | s_share | MT-ADV-002 | 0.125 |
| t_drop_hits | s_share | MT-ADV-003 | -0.042 |
| t_drop_hits | s_share | MT-ADV-004 | -0.083 |
| t_drop_hits | g_share | BW-S2-001 | 0.250 |
| t_drop_hits | g_share | BW-S2-002 | 0.000 |
| t_drop_hits | g_share | BW-S2-005 | 0.042 |
| t_drop_hits | g_share | KC-S2-001 | 0.000 |
| t_drop_hits | g_share | KC-S2-002 | 0.000 |
| t_drop_hits | g_share | KC-S2-003 | 0.042 |
| t_drop_hits | g_share | KC-S2-005 | -0.083 |
| t_drop_hits | g_share | MT-ADV-002 | 0.167 |
| t_drop_hits | g_share | MT-ADV-003 | 0.000 |
| t_drop_hits | g_share | MT-ADV-004 | 0.125 |
| t_drop_hits | net | BW-S2-001 | 0.000 |
| t_drop_hits | net | BW-S2-002 | -0.083 |
| t_drop_hits | net | BW-S2-005 | 0.875 |
| t_drop_hits | net | KC-S2-001 | 0.250 |
| t_drop_hits | net | KC-S2-002 | -0.333 |
| t_drop_hits | net | KC-S2-003 | -0.125 |
| t_drop_hits | net | KC-S2-005 | 0.250 |
| t_drop_hits | net | MT-ADV-002 | 0.417 |
| t_drop_hits | net | MT-ADV-003 | -0.083 |
| t_drop_hits | net | MT-ADV-004 | -0.042 |

## Agreement of the judges

| set | items | all judges equal | mean kappa |
|---|---|---|---|
| all | 240 | 84.6% | 0.735 |
| t_drop_hits | 120 | 85.0% | 0.742 |
| v0_old | 120 | 84.2% | 0.727 |

| pair | items | equal labels | kappa |
|---|---|---|---|
| judge1 and judge2 | 240 | 84.6% | 0.735 |

## Kinds of U

| version | none | unsupported_detail | wrong_purpose_or_case | name_not_found | wrong_fact | wrong_name_form | not_usable | items with doubt |
|---|---|---|---|---|---|---|---|---|
| t_drop_hits | 0.00 | 5.00 | 6.00 | 4.00 | 4.50 | 10.50 | 0.00 | 32 |
| v0_old | 0.00 | 8.00 | 12.00 | 2.50 | 4.50 | 13.00 | 0.00 | 39 |

## Notes

- The judges are AI models. The numbers are exploratory.
- The standard error is over stories.
- No sentence in this file says that a version is better.
