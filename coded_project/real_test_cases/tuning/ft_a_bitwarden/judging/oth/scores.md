# Judging scores: round oth

Judges: final. Items: 96. Stories scored: 8.

## Versions

| version | model | S | G | U | net (S - U) |
|---|---|---|---|---|---|
| s1_word_3000 | qwen3.8:27b | 79.2% | 20.8% | 0.0% | 79.2% |
| s1_word_3000 | gemma4:26b | 91.7% | 8.3% | 0.0% | 91.7% |
| s1_word_3000 | all_models | 85.4% | 14.6% | 0.0% | 85.4% |
| v0_old | qwen3.8:27b | 50.0% | 25.0% | 25.0% | 25.0% |
| v0_old | gemma4:26b | 54.2% | 4.2% | 41.7% | 12.5% |
| v0_old | all_models | 52.1% | 14.6% | 33.3% | 18.8% |

## Failed generations (final, not in S, G or U)

| version | qwen3.8:27b | gemma4:26b |
|---|---|---|
| s1_word_3000 | 0 | 0 |
| v0_old | 0 | 0 |

## Each version against the baseline

| version | metric | stories | mean difference | SE | up | equal | down | sign by model |
|---|---|---|---|---|---|---|---|---|
| s1_word_3000 | u_share | 8 | -0.333 | 0.077 | 0 | 1 | 7 | qwen3.8:27b: -, gemma4:26b: - |
| s1_word_3000 | s_share | 8 | 0.333 | 0.173 | 6 | 0 | 2 | qwen3.8:27b: +, gemma4:26b: + |
| s1_word_3000 | g_share | 8 | -0.000 | 0.148 | 2 | 2 | 4 | qwen3.8:27b: -, gemma4:26b: + |
| s1_word_3000 | net | 8 | 0.667 | 0.223 | 7 | 1 | 0 | qwen3.8:27b: +, gemma4:26b: + |

## Differences by story

| version | metric | story | difference |
|---|---|---|---|
| s1_word_3000 | u_share | BW-FT-002-B | -0.667 |
| s1_word_3000 | u_share | BW-FT-003-B | 0.000 |
| s1_word_3000 | u_share | BW-FT-004-B | -0.333 |
| s1_word_3000 | u_share | BW-FT-005-B | -0.333 |
| s1_word_3000 | u_share | BW-FT-006-B | -0.500 |
| s1_word_3000 | u_share | BW-NF-002 | -0.167 |
| s1_word_3000 | u_share | BW-TR-001 | -0.500 |
| s1_word_3000 | u_share | BW-TR-002 | -0.167 |
| s1_word_3000 | s_share | BW-FT-002-B | 1.000 |
| s1_word_3000 | s_share | BW-FT-003-B | 0.167 |
| s1_word_3000 | s_share | BW-FT-004-B | 0.500 |
| s1_word_3000 | s_share | BW-FT-005-B | 0.333 |
| s1_word_3000 | s_share | BW-FT-006-B | 1.000 |
| s1_word_3000 | s_share | BW-NF-002 | -0.167 |
| s1_word_3000 | s_share | BW-TR-001 | -0.333 |
| s1_word_3000 | s_share | BW-TR-002 | 0.167 |
| s1_word_3000 | g_share | BW-FT-002-B | -0.333 |
| s1_word_3000 | g_share | BW-FT-003-B | -0.167 |
| s1_word_3000 | g_share | BW-FT-004-B | -0.167 |
| s1_word_3000 | g_share | BW-FT-005-B | 0.000 |
| s1_word_3000 | g_share | BW-FT-006-B | -0.500 |
| s1_word_3000 | g_share | BW-NF-002 | 0.333 |
| s1_word_3000 | g_share | BW-TR-001 | 0.833 |
| s1_word_3000 | g_share | BW-TR-002 | 0.000 |
| s1_word_3000 | net | BW-FT-002-B | 1.667 |
| s1_word_3000 | net | BW-FT-003-B | 0.167 |
| s1_word_3000 | net | BW-FT-004-B | 0.833 |
| s1_word_3000 | net | BW-FT-005-B | 0.667 |
| s1_word_3000 | net | BW-FT-006-B | 1.500 |
| s1_word_3000 | net | BW-NF-002 | 0.000 |
| s1_word_3000 | net | BW-TR-001 | 0.167 |
| s1_word_3000 | net | BW-TR-002 | 0.333 |

## Agreement of the judges

Only one judge: no agreement.

## Kinds of U

| version | none | unsupported_detail | wrong_purpose_or_case | name_not_found | wrong_fact | wrong_name_form | not_usable | items with doubt |
|---|---|---|---|---|---|---|---|---|
| s1_word_3000 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0 |
| v0_old | 0.00 | 3.00 | 8.00 | 3.00 | 2.00 | 0.00 | 0.00 | 10 |

## Notes

- The judges are AI models. The numbers are exploratory.
- The standard error is over stories.
- No sentence in this file says that a version is better.
- Only one judge, so there is no agreement.
