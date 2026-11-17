# Judging scores: round oth

Judges: final. Items: 84. Stories scored: 7.

## Versions

| version | model | S | G | U | net (S - U) |
|---|---|---|---|---|---|
| s1_word_3000 | qwen3.8:27b | 85.7% | 14.3% | 0.0% | 85.7% |
| s1_word_3000 | gemma4:26b | 100.0% | 0.0% | 0.0% | 100.0% |
| s1_word_3000 | all_models | 92.9% | 7.1% | 0.0% | 92.9% |
| v0_old | qwen3.8:27b | 23.8% | 9.5% | 66.7% | -42.9% |
| v0_old | gemma4:26b | 42.9% | 14.3% | 42.9% | 0.0% |
| v0_old | all_models | 33.3% | 11.9% | 54.8% | -21.4% |

## Failed generations (final, not in S, G or U)

| version | qwen3.8:27b | gemma4:26b |
|---|---|---|
| s1_word_3000 | 0 | 0 |
| v0_old | 0 | 0 |

## Each version against the baseline

| version | metric | stories | mean difference | SE | up | equal | down | sign by model |
|---|---|---|---|---|---|---|---|---|
| s1_word_3000 | u_share | 7 | -0.548 | 0.107 | 0 | 0 | 7 | qwen3.8:27b: -, gemma4:26b: - |
| s1_word_3000 | s_share | 7 | 0.595 | 0.149 | 7 | 0 | 0 | qwen3.8:27b: +, gemma4:26b: + |
| s1_word_3000 | g_share | 7 | -0.048 | 0.094 | 1 | 4 | 2 | qwen3.8:27b: +, gemma4:26b: - |
| s1_word_3000 | net | 7 | 1.143 | 0.242 | 7 | 0 | 0 | qwen3.8:27b: +, gemma4:26b: + |

## Differences by story

| version | metric | story | difference |
|---|---|---|---|
| s1_word_3000 | u_share | KC-FT-001-B | -0.500 |
| s1_word_3000 | u_share | KC-FT-002-B | -0.500 |
| s1_word_3000 | u_share | KC-FT-003-B | -0.333 |
| s1_word_3000 | u_share | KC-FT-005-B | -0.500 |
| s1_word_3000 | u_share | KC-FT-006-B | -0.833 |
| s1_word_3000 | u_share | KC-TR-001 | -0.167 |
| s1_word_3000 | u_share | KC-TR-002 | -1.000 |
| s1_word_3000 | s_share | KC-FT-001-B | 1.000 |
| s1_word_3000 | s_share | KC-FT-002-B | 0.167 |
| s1_word_3000 | s_share | KC-FT-003-B | 0.333 |
| s1_word_3000 | s_share | KC-FT-005-B | 0.500 |
| s1_word_3000 | s_share | KC-FT-006-B | 1.000 |
| s1_word_3000 | s_share | KC-TR-001 | 0.167 |
| s1_word_3000 | s_share | KC-TR-002 | 1.000 |
| s1_word_3000 | g_share | KC-FT-001-B | -0.500 |
| s1_word_3000 | g_share | KC-FT-002-B | 0.333 |
| s1_word_3000 | g_share | KC-FT-003-B | 0.000 |
| s1_word_3000 | g_share | KC-FT-005-B | 0.000 |
| s1_word_3000 | g_share | KC-FT-006-B | -0.167 |
| s1_word_3000 | g_share | KC-TR-001 | 0.000 |
| s1_word_3000 | g_share | KC-TR-002 | 0.000 |
| s1_word_3000 | net | KC-FT-001-B | 1.500 |
| s1_word_3000 | net | KC-FT-002-B | 0.667 |
| s1_word_3000 | net | KC-FT-003-B | 0.667 |
| s1_word_3000 | net | KC-FT-005-B | 1.000 |
| s1_word_3000 | net | KC-FT-006-B | 1.833 |
| s1_word_3000 | net | KC-TR-001 | 0.333 |
| s1_word_3000 | net | KC-TR-002 | 2.000 |

## Agreement of the judges

Only one judge: no agreement.

## Kinds of U

| version | none | unsupported_detail | wrong_purpose_or_case | name_not_found | wrong_fact | wrong_name_form | not_usable | items with doubt |
|---|---|---|---|---|---|---|---|---|
| s1_word_3000 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 2 |
| v0_old | 0.00 | 7.00 | 5.00 | 1.00 | 2.00 | 7.00 | 1.00 | 17 |

## Notes

- The judges are AI models. The numbers are exploratory.
- The standard error is over stories.
- No sentence in this file says that a version is better.
- Only one judge, so there is no agreement.
