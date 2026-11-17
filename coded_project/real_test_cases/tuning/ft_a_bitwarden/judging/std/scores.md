# Judging scores: round std

Judges: final. Items: 120. Stories scored: 5.

## Versions

| version | model | S | G | U | net (S - U) |
|---|---|---|---|---|---|
| s1_word_3000 | qwen3.8:27b | 93.3% | 0.0% | 6.7% | 86.7% |
| s1_word_3000 | gemma4:26b | 80.0% | 20.0% | 0.0% | 80.0% |
| s1_word_3000 | all_models | 86.7% | 10.0% | 3.3% | 83.3% |
| v0_old | qwen3.8:27b | 56.7% | 16.7% | 26.7% | 30.0% |
| v0_old | gemma4:26b | 70.0% | 10.0% | 20.0% | 50.0% |
| v0_old | all_models | 63.3% | 13.3% | 23.3% | 40.0% |

## Failed generations (final, not in S, G or U)

| version | qwen3.8:27b | gemma4:26b |
|---|---|---|
| s1_word_3000 | 0 | 0 |
| v0_old | 0 | 0 |

## Each version against the baseline

| version | metric | stories | mean difference | SE | up | equal | down | sign by model |
|---|---|---|---|---|---|---|---|---|
| s1_word_3000 | u_share | 5 | -0.200 | 0.101 | 1 | 0 | 4 | qwen3.8:27b: -, gemma4:26b: - |
| s1_word_3000 | s_share | 5 | 0.233 | 0.096 | 4 | 1 | 0 | qwen3.8:27b: +, gemma4:26b: + |
| s1_word_3000 | g_share | 5 | -0.033 | 0.155 | 2 | 1 | 2 | qwen3.8:27b: -, gemma4:26b: + |
| s1_word_3000 | net | 5 | 0.433 | 0.122 | 5 | 0 | 0 | qwen3.8:27b: +, gemma4:26b: + |

## Differences by story

| version | metric | story | difference |
|---|---|---|---|
| s1_word_3000 | u_share | BW-FT-002 | 0.167 |
| s1_word_3000 | u_share | BW-FT-003 | -0.333 |
| s1_word_3000 | u_share | BW-FT-004 | -0.167 |
| s1_word_3000 | u_share | BW-FT-005 | -0.417 |
| s1_word_3000 | u_share | BW-FT-006 | -0.250 |
| s1_word_3000 | s_share | BW-FT-002 | 0.417 |
| s1_word_3000 | s_share | BW-FT-003 | -0.000 |
| s1_word_3000 | s_share | BW-FT-004 | 0.167 |
| s1_word_3000 | s_share | BW-FT-005 | 0.500 |
| s1_word_3000 | s_share | BW-FT-006 | 0.083 |
| s1_word_3000 | g_share | BW-FT-002 | -0.583 |
| s1_word_3000 | g_share | BW-FT-003 | 0.333 |
| s1_word_3000 | g_share | BW-FT-004 | 0.000 |
| s1_word_3000 | g_share | BW-FT-005 | -0.083 |
| s1_word_3000 | g_share | BW-FT-006 | 0.167 |
| s1_word_3000 | net | BW-FT-002 | 0.250 |
| s1_word_3000 | net | BW-FT-003 | 0.333 |
| s1_word_3000 | net | BW-FT-004 | 0.333 |
| s1_word_3000 | net | BW-FT-005 | 0.917 |
| s1_word_3000 | net | BW-FT-006 | 0.333 |

## Agreement of the judges

Only one judge: no agreement.

## Kinds of U

| version | none | unsupported_detail | wrong_purpose_or_case | name_not_found | wrong_fact | wrong_name_form | not_usable | items with doubt |
|---|---|---|---|---|---|---|---|---|
| s1_word_3000 | 0.00 | 2.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 3 |
| v0_old | 0.00 | 4.00 | 7.00 | 1.00 | 0.00 | 2.00 | 0.00 | 18 |

## Notes

- The judges are AI models. The numbers are exploratory.
- The standard error is over stories.
- No sentence in this file says that a version is better.
- Only one judge, so there is no agreement.
