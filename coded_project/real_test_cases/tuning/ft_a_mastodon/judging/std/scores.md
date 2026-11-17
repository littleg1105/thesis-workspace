# Judging scores: round std

Judges: final. Items: 96. Stories scored: 4.

## Versions

| version | model | S | G | U | net (S - U) |
|---|---|---|---|---|---|
| s1_word_3000 | qwen3.8:27b | 87.5% | 4.2% | 8.3% | 79.2% |
| s1_word_3000 | gemma4:26b | 79.2% | 20.8% | 0.0% | 79.2% |
| s1_word_3000 | all_models | 83.3% | 12.5% | 4.2% | 79.2% |
| v0_old | qwen3.8:27b | 45.8% | 16.7% | 37.5% | 8.3% |
| v0_old | gemma4:26b | 41.7% | 12.5% | 45.8% | -4.2% |
| v0_old | all_models | 43.8% | 14.6% | 41.7% | 2.1% |

## Failed generations (final, not in S, G or U)

| version | qwen3.8:27b | gemma4:26b |
|---|---|---|
| s1_word_3000 | 0 | 0 |
| v0_old | 0 | 0 |

## Each version against the baseline

| version | metric | stories | mean difference | SE | up | equal | down | sign by model |
|---|---|---|---|---|---|---|---|---|
| s1_word_3000 | u_share | 4 | -0.375 | 0.099 | 0 | 0 | 4 | qwen3.8:27b: -, gemma4:26b: - |
| s1_word_3000 | s_share | 4 | 0.396 | 0.071 | 4 | 0 | 0 | qwen3.8:27b: +, gemma4:26b: + |
| s1_word_3000 | g_share | 4 | -0.021 | 0.071 | 1 | 1 | 2 | qwen3.8:27b: -, gemma4:26b: + |
| s1_word_3000 | net | 4 | 0.771 | 0.157 | 4 | 0 | 0 | qwen3.8:27b: +, gemma4:26b: + |

## Differences by story

| version | metric | story | difference |
|---|---|---|---|
| s1_word_3000 | u_share | MT-FT-002 | -0.500 |
| s1_word_3000 | u_share | MT-FT-003 | -0.417 |
| s1_word_3000 | u_share | MT-FT-005 | -0.500 |
| s1_word_3000 | u_share | MT-FT-006 | -0.083 |
| s1_word_3000 | s_share | MT-FT-002 | 0.583 |
| s1_word_3000 | s_share | MT-FT-003 | 0.417 |
| s1_word_3000 | s_share | MT-FT-005 | 0.333 |
| s1_word_3000 | s_share | MT-FT-006 | 0.250 |
| s1_word_3000 | g_share | MT-FT-002 | -0.083 |
| s1_word_3000 | g_share | MT-FT-003 | 0.000 |
| s1_word_3000 | g_share | MT-FT-005 | 0.167 |
| s1_word_3000 | g_share | MT-FT-006 | -0.167 |
| s1_word_3000 | net | MT-FT-002 | 1.083 |
| s1_word_3000 | net | MT-FT-003 | 0.833 |
| s1_word_3000 | net | MT-FT-005 | 0.833 |
| s1_word_3000 | net | MT-FT-006 | 0.333 |

## Agreement of the judges

Only one judge: no agreement.

## Kinds of U

| version | none | unsupported_detail | wrong_purpose_or_case | name_not_found | wrong_fact | wrong_name_form | not_usable | items with doubt |
|---|---|---|---|---|---|---|---|---|
| s1_word_3000 | 0.00 | 2.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 3 |
| v0_old | 0.00 | 1.00 | 16.00 | 0.00 | 0.00 | 1.00 | 2.00 | 9 |

## Notes

- The judges are AI models. The numbers are exploratory.
- The standard error is over stories.
- No sentence in this file says that a version is better.
- Only one judge, so there is no agreement.
