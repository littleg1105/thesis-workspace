# Round 2 of the prompt loop: summary of the labels of the one Sonnet judge

S = specific and supported. G = generic. U = wrong or not supported. 120 requirements for each version (6 for each story and model).

| version | model | S | G | U |
|---|---|---|---|---|
| v0_old | qwen3.8:27b | 29 | 10 | 21 |
| v0_old | gemma4:26b | 30 | 1 | 29 |
| v0_old | both | 59 | 11 | 50 |
| t_drop_hits | qwen3.8:27b | 31 | 8 | 21 |
| t_drop_hits | gemma4:26b | 36 | 6 | 18 |
| t_drop_hits | both | 67 | 14 | 39 |
| v2_passage_notes | qwen3.8:27b | 39 | 15 | 6 |
| v2_passage_notes | gemma4:26b | 37 | 21 | 2 |
| v2_passage_notes | both | 76 | 36 | 8 |
| v2_core | qwen3.8:27b | 39 | 14 | 7 |
| v2_core | gemma4:26b | 30 | 24 | 6 |
| v2_core | both | 69 | 38 | 13 |
| v2_names_first | qwen3.8:27b | 36 | 16 | 8 |
| v2_names_first | gemma4:26b | 34 | 21 | 5 |
| v2_names_first | both | 70 | 37 | 13 |
| v2_evidence_first | qwen3.8:27b | 32 | 18 | 10 |
| v2_evidence_first | gemma4:26b | 37 | 20 | 3 |
| v2_evidence_first | both | 69 | 38 | 13 |
| v2_contrast_example | qwen3.8:27b | 34 | 17 | 9 |
| v2_contrast_example | gemma4:26b | 34 | 23 | 3 |
| v2_contrast_example | both | 68 | 40 | 12 |
| v2_by_criterion | qwen3.8:27b | 36 | 14 | 10 |
| v2_by_criterion | gemma4:26b | 23 | 35 | 2 |
| v2_by_criterion | both | 59 | 49 | 12 |
| v2_obligations | qwen3.8:27b | 31 | 27 | 2 |
| v2_obligations | gemma4:26b | 20 | 38 | 2 |
| v2_obligations | both | 51 | 65 | 4 |

## Kinds of U for each version

| version | unsupported_detail | wrong_purpose_or_case | name_not_found | wrong_fact | wrong_name_form | not_usable |
|---|---|---|---|---|---|---|
| v0_old | 10 | 17 | 6 | 1 | 15 | 1 |
| t_drop_hits | 10 | 13 | 3 | 4 | 9 | 0 |
| v2_passage_notes | 3 | 1 | 1 | 1 | 2 | 0 |
| v2_core | 5 | 0 | 1 | 0 | 7 | 0 |
| v2_names_first | 4 | 0 | 0 | 1 | 8 | 0 |
| v2_evidence_first | 5 | 1 | 0 | 4 | 3 | 0 |
| v2_contrast_example | 2 | 4 | 0 | 3 | 3 | 0 |
| v2_by_criterion | 2 | 0 | 3 | 4 | 3 | 0 |
| v2_obligations | 0 | 3 | 1 | 0 | 0 | 0 |

## S, G, U for each story (both models together, 12 requirements for each cell)

| story | v0_old | t_drop_hits | v2_passage_notes | v2_core | v2_names_first | v2_evidence_first | v2_contrast_example | v2_by_criterion | v2_obligations |
|---|---|---|---|---|---|---|---|---|---|
| BW-S2-001 | 6/0/6 | 8/3/1 | 6/6/0 | 2/9/1 | 7/4/1 | 4/7/1 | 2/9/1 | 1/11/0 | 1/11/0 |
| BW-S2-002 | 8/1/3 | 9/0/3 | 9/2/1 | 6/5/1 | 5/7/0 | 3/9/0 | 6/6/0 | 3/7/2 | 1/11/0 |
| BW-S2-005 | 0/5/7 | 4/4/4 | 6/6/0 | 5/6/1 | 6/3/3 | 6/4/2 | 6/6/0 | 9/2/1 | 6/6/0 |
| KC-S2-001 | 5/0/7 | 7/0/5 | 9/2/1 | 7/3/2 | 8/4/0 | 7/2/3 | 6/3/3 | 7/4/1 | 6/3/3 |
| KC-S2-002 | 2/0/10 | 4/0/8 | 5/4/3 | 4/2/6 | 4/1/7 | 8/2/2 | 3/3/6 | 5/4/3 | 2/10/0 |
| KC-S2-003 | 5/2/5 | 4/1/7 | 10/0/2 | 10/0/2 | 10/1/1 | 8/1/3 | 12/0/0 | 9/2/1 | 4/8/0 |
| KC-S2-005 | 7/0/5 | 10/0/2 | 9/3/0 | 11/1/0 | 10/2/0 | 10/1/1 | 10/2/0 | 6/5/1 | 6/6/0 |
| MT-ADV-002 | 7/1/4 | 7/2/3 | 10/1/1 | 9/3/0 | 10/2/0 | 10/2/0 | 11/0/1 | 10/2/0 | 9/3/0 |
| MT-ADV-003 | 11/0/1 | 9/2/1 | 9/3/0 | 10/2/0 | 9/2/1 | 9/3/0 | 8/3/1 | 6/3/3 | 10/1/1 |
| MT-ADV-004 | 8/2/2 | 5/2/5 | 3/9/0 | 5/7/0 | 1/11/0 | 4/7/1 | 4/8/0 | 3/9/0 | 6/6/0 |
