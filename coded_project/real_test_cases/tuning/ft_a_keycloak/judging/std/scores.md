# Judging scores: round std

Judges: final. Items: 120. Stories scored: 5.

## Versions

| version | model | S | G | U | net (S - U) |
|---|---|---|---|---|---|
| s1_word_3000 | qwen3.8:27b | 80.0% | 10.0% | 10.0% | 70.0% |
| s1_word_3000 | gemma4:26b | 86.7% | 13.3% | 0.0% | 86.7% |
| s1_word_3000 | all_models | 83.3% | 11.7% | 5.0% | 78.3% |
| v0_old | qwen3.8:27b | 36.7% | 20.0% | 43.3% | -6.7% |
| v0_old | gemma4:26b | 63.3% | 10.0% | 26.7% | 36.7% |
| v0_old | all_models | 50.0% | 15.0% | 35.0% | 15.0% |

## Failed generations (final, not in S, G or U)

| version | qwen3.8:27b | gemma4:26b |
|---|---|---|
| s1_word_3000 | 0 | 0 |
| v0_old | 0 | 0 |

## Each version against the baseline

| version | metric | stories | mean difference | SE | up | equal | down | sign by model |
|---|---|---|---|---|---|---|---|---|
| s1_word_3000 | u_share | 5 | -0.300 | 0.114 | 0 | 1 | 4 | qwen3.8:27b: -, gemma4:26b: - |
| s1_word_3000 | s_share | 5 | 0.333 | 0.091 | 5 | 0 | 0 | qwen3.8:27b: +, gemma4:26b: + |
| s1_word_3000 | g_share | 5 | -0.033 | 0.086 | 2 | 1 | 2 | qwen3.8:27b: -, gemma4:26b: + |
| s1_word_3000 | net | 5 | 0.633 | 0.187 | 5 | 0 | 0 | qwen3.8:27b: +, gemma4:26b: + |

## Differences by story

| version | metric | story | difference |
|---|---|---|---|
| s1_word_3000 | u_share | KC-FT-001 | 0.000 |
| s1_word_3000 | u_share | KC-FT-002 | -0.250 |
| s1_word_3000 | u_share | KC-FT-003 | -0.167 |
| s1_word_3000 | u_share | KC-FT-005 | -0.417 |
| s1_word_3000 | u_share | KC-FT-006 | -0.667 |
| s1_word_3000 | s_share | KC-FT-001 | 0.083 |
| s1_word_3000 | s_share | KC-FT-002 | 0.250 |
| s1_word_3000 | s_share | KC-FT-003 | 0.500 |
| s1_word_3000 | s_share | KC-FT-005 | 0.250 |
| s1_word_3000 | s_share | KC-FT-006 | 0.583 |
| s1_word_3000 | g_share | KC-FT-001 | -0.083 |
| s1_word_3000 | g_share | KC-FT-002 | 0.000 |
| s1_word_3000 | g_share | KC-FT-003 | -0.333 |
| s1_word_3000 | g_share | KC-FT-005 | 0.167 |
| s1_word_3000 | g_share | KC-FT-006 | 0.083 |
| s1_word_3000 | net | KC-FT-001 | 0.083 |
| s1_word_3000 | net | KC-FT-002 | 0.500 |
| s1_word_3000 | net | KC-FT-003 | 0.667 |
| s1_word_3000 | net | KC-FT-005 | 0.667 |
| s1_word_3000 | net | KC-FT-006 | 1.250 |

## Agreement of the judges

Only one judge: no agreement.

## Kinds of U

| version | none | unsupported_detail | wrong_purpose_or_case | name_not_found | wrong_fact | wrong_name_form | not_usable | items with doubt |
|---|---|---|---|---|---|---|---|---|
| s1_word_3000 | 0.00 | 1.00 | 1.00 | 0.00 | 1.00 | 0.00 | 0.00 | 10 |
| v0_old | 0.00 | 7.00 | 9.00 | 0.00 | 2.00 | 3.00 | 0.00 | 20 |

## Notes

- The judges are AI models. The numbers are exploratory.
- The standard error is over stories.
- No sentence in this file says that a version is better.
- Only one judge, so there is no agreement.
