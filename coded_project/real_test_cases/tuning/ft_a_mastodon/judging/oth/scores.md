# Judging scores: round oth

Judges: final. Items: 96. Stories scored: 8.

## Versions

| version | model | S | G | U | net (S - U) |
|---|---|---|---|---|---|
| s1_word_3000 | qwen3.8:27b | 58.3% | 29.2% | 12.5% | 45.8% |
| s1_word_3000 | gemma4:26b | 50.0% | 41.7% | 8.3% | 41.7% |
| s1_word_3000 | all_models | 54.2% | 35.4% | 10.4% | 43.8% |
| v0_old | qwen3.8:27b | 12.5% | 58.3% | 29.2% | -16.7% |
| v0_old | gemma4:26b | 62.5% | 16.7% | 20.8% | 41.7% |
| v0_old | all_models | 37.5% | 37.5% | 25.0% | 12.5% |

## Failed generations (final, not in S, G or U)

| version | qwen3.8:27b | gemma4:26b |
|---|---|---|
| s1_word_3000 | 0 | 0 |
| v0_old | 0 | 0 |

## Each version against the baseline

| version | metric | stories | mean difference | SE | up | equal | down | sign by model |
|---|---|---|---|---|---|---|---|---|
| s1_word_3000 | u_share | 8 | -0.146 | 0.086 | 2 | 1 | 5 | qwen3.8:27b: -, gemma4:26b: - |
| s1_word_3000 | s_share | 8 | 0.167 | 0.141 | 4 | 1 | 3 | qwen3.8:27b: +, gemma4:26b: - |
| s1_word_3000 | g_share | 8 | -0.021 | 0.187 | 3 | 1 | 4 | qwen3.8:27b: -, gemma4:26b: + |
| s1_word_3000 | net | 8 | 0.312 | 0.139 | 5 | 2 | 1 | qwen3.8:27b: +, gemma4:26b: 0 |

## Differences by story

| version | metric | story | difference |
|---|---|---|---|
| s1_word_3000 | u_share | MT-FT-002-B | -0.333 |
| s1_word_3000 | u_share | MT-FT-003-B | -0.333 |
| s1_word_3000 | u_share | MT-FT-005-B | 0.167 |
| s1_word_3000 | u_share | MT-FT-006-B | 0.167 |
| s1_word_3000 | u_share | MT-NF-001 | -0.167 |
| s1_word_3000 | u_share | MT-NF-002 | -0.500 |
| s1_word_3000 | u_share | MT-TR-001 | -0.167 |
| s1_word_3000 | u_share | MT-TR-002 | 0.000 |
| s1_word_3000 | s_share | MT-FT-002-B | -0.167 |
| s1_word_3000 | s_share | MT-FT-003-B | 0.667 |
| s1_word_3000 | s_share | MT-FT-005-B | 0.667 |
| s1_word_3000 | s_share | MT-FT-006-B | 0.167 |
| s1_word_3000 | s_share | MT-NF-001 | 0.500 |
| s1_word_3000 | s_share | MT-NF-002 | -0.167 |
| s1_word_3000 | s_share | MT-TR-001 | -0.333 |
| s1_word_3000 | s_share | MT-TR-002 | 0.000 |
| s1_word_3000 | g_share | MT-FT-002-B | 0.500 |
| s1_word_3000 | g_share | MT-FT-003-B | -0.333 |
| s1_word_3000 | g_share | MT-FT-005-B | -0.833 |
| s1_word_3000 | g_share | MT-FT-006-B | -0.333 |
| s1_word_3000 | g_share | MT-NF-001 | -0.333 |
| s1_word_3000 | g_share | MT-NF-002 | 0.667 |
| s1_word_3000 | g_share | MT-TR-001 | 0.500 |
| s1_word_3000 | g_share | MT-TR-002 | 0.000 |
| s1_word_3000 | net | MT-FT-002-B | 0.167 |
| s1_word_3000 | net | MT-FT-003-B | 1.000 |
| s1_word_3000 | net | MT-FT-005-B | 0.500 |
| s1_word_3000 | net | MT-FT-006-B | 0.000 |
| s1_word_3000 | net | MT-NF-001 | 0.667 |
| s1_word_3000 | net | MT-NF-002 | 0.333 |
| s1_word_3000 | net | MT-TR-001 | -0.167 |
| s1_word_3000 | net | MT-TR-002 | 0.000 |

## Agreement of the judges

Only one judge: no agreement.

## Kinds of U

| version | none | unsupported_detail | wrong_purpose_or_case | name_not_found | wrong_fact | wrong_name_form | not_usable | items with doubt |
|---|---|---|---|---|---|---|---|---|
| s1_word_3000 | 0.00 | 0.00 | 2.00 | 0.00 | 3.00 | 0.00 | 0.00 | 10 |
| v0_old | 0.00 | 3.00 | 7.00 | 0.00 | 1.00 | 0.00 | 1.00 | 11 |

## Notes

- The judges are AI models. The numbers are exploratory.
- The standard error is over stories.
- No sentence in this file says that a version is better.
- Only one judge, so there is no agreement.
