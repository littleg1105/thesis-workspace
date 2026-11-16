# Judging scores: round j1

Judges: judge1. Items: 1080. Stories scored: 10.

## Versions

| version | model | S | G | U | net (S - U) |
|---|---|---|---|---|---|
| t_drop_hits | qwen3.8:27b | 51.7% | 13.3% | 35.0% | 16.7% |
| t_drop_hits | gemma4:26b | 60.0% | 10.0% | 30.0% | 30.0% |
| t_drop_hits | all_models | 55.8% | 11.7% | 32.5% | 23.3% |
| v0_old | qwen3.8:27b | 48.3% | 16.7% | 35.0% | 13.3% |
| v0_old | gemma4:26b | 50.0% | 1.7% | 48.3% | 1.7% |
| v0_old | all_models | 49.2% | 9.2% | 41.7% | 7.5% |
| v2_by_criterion | qwen3.8:27b | 60.0% | 23.3% | 16.7% | 43.3% |
| v2_by_criterion | gemma4:26b | 38.3% | 58.3% | 3.3% | 35.0% |
| v2_by_criterion | all_models | 49.2% | 40.8% | 10.0% | 39.2% |
| v2_contrast_example | qwen3.8:27b | 56.7% | 28.3% | 15.0% | 41.7% |
| v2_contrast_example | gemma4:26b | 56.7% | 38.3% | 5.0% | 51.7% |
| v2_contrast_example | all_models | 56.7% | 33.3% | 10.0% | 46.7% |
| v2_core | qwen3.8:27b | 65.0% | 23.3% | 11.7% | 53.3% |
| v2_core | gemma4:26b | 50.0% | 40.0% | 10.0% | 40.0% |
| v2_core | all_models | 57.5% | 31.7% | 10.8% | 46.7% |
| v2_evidence_first | qwen3.8:27b | 53.3% | 30.0% | 16.7% | 36.7% |
| v2_evidence_first | gemma4:26b | 61.7% | 33.3% | 5.0% | 56.7% |
| v2_evidence_first | all_models | 57.5% | 31.7% | 10.8% | 46.7% |
| v2_names_first | qwen3.8:27b | 60.0% | 26.7% | 13.3% | 46.7% |
| v2_names_first | gemma4:26b | 56.7% | 35.0% | 8.3% | 48.3% |
| v2_names_first | all_models | 58.3% | 30.8% | 10.8% | 47.5% |
| v2_obligations | qwen3.8:27b | 51.7% | 45.0% | 3.3% | 48.3% |
| v2_obligations | gemma4:26b | 33.3% | 63.3% | 3.3% | 30.0% |
| v2_obligations | all_models | 42.5% | 54.2% | 3.3% | 39.2% |
| v2_passage_notes | qwen3.8:27b | 65.0% | 25.0% | 10.0% | 55.0% |
| v2_passage_notes | gemma4:26b | 61.7% | 35.0% | 3.3% | 58.3% |
| v2_passage_notes | all_models | 63.3% | 30.0% | 6.7% | 56.7% |

## Failed generations (final, not in S, G or U)

| version | qwen3.8:27b | gemma4:26b |
|---|---|---|
| t_drop_hits | 0 | 0 |
| v0_old | 0 | 0 |
| v2_by_criterion | 0 | 0 |
| v2_contrast_example | 0 | 0 |
| v2_core | 0 | 0 |
| v2_evidence_first | 0 | 0 |
| v2_names_first | 0 | 0 |
| v2_obligations | 0 | 0 |
| v2_passage_notes | 0 | 0 |

## Each version against the baseline

| version | metric | stories | mean difference | SE | up | equal | down | sign by model |
|---|---|---|---|---|---|---|---|---|
| t_drop_hits | u_share | 10 | -0.092 | 0.064 | 2 | 2 | 6 | qwen3.8:27b: 0, gemma4:26b: - |
| t_drop_hits | s_share | 10 | 0.067 | 0.059 | 6 | 1 | 3 | qwen3.8:27b: +, gemma4:26b: + |
| t_drop_hits | g_share | 10 | 0.025 | 0.035 | 3 | 4 | 3 | qwen3.8:27b: -, gemma4:26b: + |
| t_drop_hits | net | 10 | 0.158 | 0.118 | 7 | 0 | 3 | qwen3.8:27b: +, gemma4:26b: + |
| v2_by_criterion | u_share | 10 | -0.317 | 0.073 | 1 | 0 | 9 | qwen3.8:27b: -, gemma4:26b: - |
| v2_by_criterion | s_share | 10 | 0.000 | 0.130 | 5 | 0 | 5 | qwen3.8:27b: +, gemma4:26b: - |
| v2_by_criterion | g_share | 10 | 0.317 | 0.103 | 8 | 1 | 1 | qwen3.8:27b: +, gemma4:26b: + |
| v2_by_criterion | net | 10 | 0.317 | 0.185 | 7 | 0 | 3 | qwen3.8:27b: +, gemma4:26b: + |
| v2_contrast_example | u_share | 10 | -0.317 | 0.051 | 0 | 1 | 9 | qwen3.8:27b: -, gemma4:26b: - |
| v2_contrast_example | s_share | 10 | 0.075 | 0.107 | 6 | 0 | 4 | qwen3.8:27b: +, gemma4:26b: + |
| v2_contrast_example | g_share | 10 | 0.242 | 0.086 | 8 | 0 | 2 | qwen3.8:27b: +, gemma4:26b: + |
| v2_contrast_example | net | 10 | 0.392 | 0.144 | 8 | 0 | 2 | qwen3.8:27b: +, gemma4:26b: + |
| v2_core | u_share | 10 | -0.308 | 0.043 | 0 | 0 | 10 | qwen3.8:27b: -, gemma4:26b: - |
| v2_core | s_share | 10 | 0.083 | 0.087 | 6 | 0 | 4 | qwen3.8:27b: +, gemma4:26b: 0 |
| v2_core | g_share | 10 | 0.225 | 0.077 | 9 | 0 | 1 | qwen3.8:27b: +, gemma4:26b: + |
| v2_core | net | 10 | 0.392 | 0.114 | 7 | 2 | 1 | qwen3.8:27b: +, gemma4:26b: + |
| v2_evidence_first | u_share | 10 | -0.308 | 0.056 | 0 | 0 | 10 | qwen3.8:27b: -, gemma4:26b: - |
| v2_evidence_first | s_share | 10 | 0.083 | 0.105 | 6 | 0 | 4 | qwen3.8:27b: +, gemma4:26b: + |
| v2_evidence_first | g_share | 10 | 0.225 | 0.082 | 8 | 0 | 2 | qwen3.8:27b: +, gemma4:26b: + |
| v2_evidence_first | net | 10 | 0.392 | 0.146 | 7 | 0 | 3 | qwen3.8:27b: +, gemma4:26b: + |
| v2_names_first | u_share | 10 | -0.308 | 0.050 | 0 | 1 | 9 | qwen3.8:27b: -, gemma4:26b: - |
| v2_names_first | s_share | 10 | 0.092 | 0.105 | 7 | 0 | 3 | qwen3.8:27b: +, gemma4:26b: + |
| v2_names_first | g_share | 10 | 0.217 | 0.086 | 8 | 0 | 2 | qwen3.8:27b: +, gemma4:26b: + |
| v2_names_first | net | 10 | 0.400 | 0.140 | 7 | 1 | 2 | qwen3.8:27b: +, gemma4:26b: + |
| v2_obligations | u_share | 10 | -0.383 | 0.073 | 0 | 1 | 9 | qwen3.8:27b: -, gemma4:26b: - |
| v2_obligations | s_share | 10 | -0.067 | 0.094 | 3 | 1 | 6 | qwen3.8:27b: +, gemma4:26b: - |
| v2_obligations | g_share | 10 | 0.450 | 0.101 | 10 | 0 | 0 | qwen3.8:27b: +, gemma4:26b: + |
| v2_obligations | net | 10 | 0.317 | 0.135 | 7 | 1 | 2 | qwen3.8:27b: +, gemma4:26b: + |
| v2_passage_notes | u_share | 10 | -0.350 | 0.059 | 0 | 0 | 10 | qwen3.8:27b: -, gemma4:26b: - |
| v2_passage_notes | s_share | 10 | 0.142 | 0.088 | 7 | 1 | 2 | qwen3.8:27b: +, gemma4:26b: + |
| v2_passage_notes | g_share | 10 | 0.208 | 0.072 | 8 | 1 | 1 | qwen3.8:27b: +, gemma4:26b: + |
| v2_passage_notes | net | 10 | 0.492 | 0.132 | 8 | 0 | 2 | qwen3.8:27b: +, gemma4:26b: + |

## Differences by story

| version | metric | story | difference |
|---|---|---|---|
| t_drop_hits | u_share | BW-S2-001 | -0.417 |
| t_drop_hits | u_share | BW-S2-002 | 0.000 |
| t_drop_hits | u_share | BW-S2-005 | -0.250 |
| t_drop_hits | u_share | KC-S2-001 | -0.167 |
| t_drop_hits | u_share | KC-S2-002 | -0.167 |
| t_drop_hits | u_share | KC-S2-003 | 0.167 |
| t_drop_hits | u_share | KC-S2-005 | -0.250 |
| t_drop_hits | u_share | MT-ADV-002 | -0.083 |
| t_drop_hits | u_share | MT-ADV-003 | 0.000 |
| t_drop_hits | u_share | MT-ADV-004 | 0.250 |
| t_drop_hits | s_share | BW-S2-001 | 0.167 |
| t_drop_hits | s_share | BW-S2-002 | 0.083 |
| t_drop_hits | s_share | BW-S2-005 | 0.333 |
| t_drop_hits | s_share | KC-S2-001 | 0.167 |
| t_drop_hits | s_share | KC-S2-002 | 0.167 |
| t_drop_hits | s_share | KC-S2-003 | -0.083 |
| t_drop_hits | s_share | KC-S2-005 | 0.250 |
| t_drop_hits | s_share | MT-ADV-002 | 0.000 |
| t_drop_hits | s_share | MT-ADV-003 | -0.167 |
| t_drop_hits | s_share | MT-ADV-004 | -0.250 |
| t_drop_hits | g_share | BW-S2-001 | 0.250 |
| t_drop_hits | g_share | BW-S2-002 | -0.083 |
| t_drop_hits | g_share | BW-S2-005 | -0.083 |
| t_drop_hits | g_share | KC-S2-001 | 0.000 |
| t_drop_hits | g_share | KC-S2-002 | 0.000 |
| t_drop_hits | g_share | KC-S2-003 | -0.083 |
| t_drop_hits | g_share | KC-S2-005 | 0.000 |
| t_drop_hits | g_share | MT-ADV-002 | 0.083 |
| t_drop_hits | g_share | MT-ADV-003 | 0.167 |
| t_drop_hits | g_share | MT-ADV-004 | 0.000 |
| t_drop_hits | net | BW-S2-001 | 0.583 |
| t_drop_hits | net | BW-S2-002 | 0.083 |
| t_drop_hits | net | BW-S2-005 | 0.583 |
| t_drop_hits | net | KC-S2-001 | 0.333 |
| t_drop_hits | net | KC-S2-002 | 0.333 |
| t_drop_hits | net | KC-S2-003 | -0.250 |
| t_drop_hits | net | KC-S2-005 | 0.500 |
| t_drop_hits | net | MT-ADV-002 | 0.083 |
| t_drop_hits | net | MT-ADV-003 | -0.167 |
| t_drop_hits | net | MT-ADV-004 | -0.500 |
| v2_by_criterion | u_share | BW-S2-001 | -0.500 |
| v2_by_criterion | u_share | BW-S2-002 | -0.083 |
| v2_by_criterion | u_share | BW-S2-005 | -0.500 |
| v2_by_criterion | u_share | KC-S2-001 | -0.500 |
| v2_by_criterion | u_share | KC-S2-002 | -0.583 |
| v2_by_criterion | u_share | KC-S2-003 | -0.333 |
| v2_by_criterion | u_share | KC-S2-005 | -0.333 |
| v2_by_criterion | u_share | MT-ADV-002 | -0.333 |
| v2_by_criterion | u_share | MT-ADV-003 | 0.167 |
| v2_by_criterion | u_share | MT-ADV-004 | -0.167 |
| v2_by_criterion | s_share | BW-S2-001 | -0.417 |
| v2_by_criterion | s_share | BW-S2-002 | -0.417 |
| v2_by_criterion | s_share | BW-S2-005 | 0.750 |
| v2_by_criterion | s_share | KC-S2-001 | 0.167 |
| v2_by_criterion | s_share | KC-S2-002 | 0.250 |
| v2_by_criterion | s_share | KC-S2-003 | 0.333 |
| v2_by_criterion | s_share | KC-S2-005 | -0.083 |
| v2_by_criterion | s_share | MT-ADV-002 | 0.250 |
| v2_by_criterion | s_share | MT-ADV-003 | -0.417 |
| v2_by_criterion | s_share | MT-ADV-004 | -0.417 |
| v2_by_criterion | g_share | BW-S2-001 | 0.917 |
| v2_by_criterion | g_share | BW-S2-002 | 0.500 |
| v2_by_criterion | g_share | BW-S2-005 | -0.250 |
| v2_by_criterion | g_share | KC-S2-001 | 0.333 |
| v2_by_criterion | g_share | KC-S2-002 | 0.333 |
| v2_by_criterion | g_share | KC-S2-003 | 0.000 |
| v2_by_criterion | g_share | KC-S2-005 | 0.417 |
| v2_by_criterion | g_share | MT-ADV-002 | 0.083 |
| v2_by_criterion | g_share | MT-ADV-003 | 0.250 |
| v2_by_criterion | g_share | MT-ADV-004 | 0.583 |
| v2_by_criterion | net | BW-S2-001 | 0.083 |
| v2_by_criterion | net | BW-S2-002 | -0.333 |
| v2_by_criterion | net | BW-S2-005 | 1.250 |
| v2_by_criterion | net | KC-S2-001 | 0.667 |
| v2_by_criterion | net | KC-S2-002 | 0.833 |
| v2_by_criterion | net | KC-S2-003 | 0.667 |
| v2_by_criterion | net | KC-S2-005 | 0.250 |
| v2_by_criterion | net | MT-ADV-002 | 0.583 |
| v2_by_criterion | net | MT-ADV-003 | -0.583 |
| v2_by_criterion | net | MT-ADV-004 | -0.250 |
| v2_contrast_example | u_share | BW-S2-001 | -0.417 |
| v2_contrast_example | u_share | BW-S2-002 | -0.250 |
| v2_contrast_example | u_share | BW-S2-005 | -0.583 |
| v2_contrast_example | u_share | KC-S2-001 | -0.333 |
| v2_contrast_example | u_share | KC-S2-002 | -0.333 |
| v2_contrast_example | u_share | KC-S2-003 | -0.417 |
| v2_contrast_example | u_share | KC-S2-005 | -0.417 |
| v2_contrast_example | u_share | MT-ADV-002 | -0.250 |
| v2_contrast_example | u_share | MT-ADV-003 | 0.000 |
| v2_contrast_example | u_share | MT-ADV-004 | -0.167 |
| v2_contrast_example | s_share | BW-S2-001 | -0.333 |
| v2_contrast_example | s_share | BW-S2-002 | -0.167 |
| v2_contrast_example | s_share | BW-S2-005 | 0.500 |
| v2_contrast_example | s_share | KC-S2-001 | 0.083 |
| v2_contrast_example | s_share | KC-S2-002 | 0.083 |
| v2_contrast_example | s_share | KC-S2-003 | 0.583 |
| v2_contrast_example | s_share | KC-S2-005 | 0.250 |
| v2_contrast_example | s_share | MT-ADV-002 | 0.333 |
| v2_contrast_example | s_share | MT-ADV-003 | -0.250 |
| v2_contrast_example | s_share | MT-ADV-004 | -0.333 |
| v2_contrast_example | g_share | BW-S2-001 | 0.750 |
| v2_contrast_example | g_share | BW-S2-002 | 0.417 |
| v2_contrast_example | g_share | BW-S2-005 | 0.083 |
| v2_contrast_example | g_share | KC-S2-001 | 0.250 |
| v2_contrast_example | g_share | KC-S2-002 | 0.250 |
| v2_contrast_example | g_share | KC-S2-003 | -0.167 |
| v2_contrast_example | g_share | KC-S2-005 | 0.167 |
| v2_contrast_example | g_share | MT-ADV-002 | -0.083 |
| v2_contrast_example | g_share | MT-ADV-003 | 0.250 |
| v2_contrast_example | g_share | MT-ADV-004 | 0.500 |
| v2_contrast_example | net | BW-S2-001 | 0.083 |
| v2_contrast_example | net | BW-S2-002 | 0.083 |
| v2_contrast_example | net | BW-S2-005 | 1.083 |
| v2_contrast_example | net | KC-S2-001 | 0.417 |
| v2_contrast_example | net | KC-S2-002 | 0.417 |
| v2_contrast_example | net | KC-S2-003 | 1.000 |
| v2_contrast_example | net | KC-S2-005 | 0.667 |
| v2_contrast_example | net | MT-ADV-002 | 0.583 |
| v2_contrast_example | net | MT-ADV-003 | -0.250 |
| v2_contrast_example | net | MT-ADV-004 | -0.167 |
| v2_core | u_share | BW-S2-001 | -0.417 |
| v2_core | u_share | BW-S2-002 | -0.167 |
| v2_core | u_share | BW-S2-005 | -0.500 |
| v2_core | u_share | KC-S2-001 | -0.417 |
| v2_core | u_share | KC-S2-002 | -0.333 |
| v2_core | u_share | KC-S2-003 | -0.250 |
| v2_core | u_share | KC-S2-005 | -0.417 |
| v2_core | u_share | MT-ADV-002 | -0.333 |
| v2_core | u_share | MT-ADV-003 | -0.083 |
| v2_core | u_share | MT-ADV-004 | -0.167 |
| v2_core | s_share | BW-S2-001 | -0.333 |
| v2_core | s_share | BW-S2-002 | -0.167 |
| v2_core | s_share | BW-S2-005 | 0.417 |
| v2_core | s_share | KC-S2-001 | 0.167 |
| v2_core | s_share | KC-S2-002 | 0.167 |
| v2_core | s_share | KC-S2-003 | 0.417 |
| v2_core | s_share | KC-S2-005 | 0.333 |
| v2_core | s_share | MT-ADV-002 | 0.167 |
| v2_core | s_share | MT-ADV-003 | -0.083 |
| v2_core | s_share | MT-ADV-004 | -0.250 |
| v2_core | g_share | BW-S2-001 | 0.750 |
| v2_core | g_share | BW-S2-002 | 0.333 |
| v2_core | g_share | BW-S2-005 | 0.083 |
| v2_core | g_share | KC-S2-001 | 0.250 |
| v2_core | g_share | KC-S2-002 | 0.167 |
| v2_core | g_share | KC-S2-003 | -0.167 |
| v2_core | g_share | KC-S2-005 | 0.083 |
| v2_core | g_share | MT-ADV-002 | 0.167 |
| v2_core | g_share | MT-ADV-003 | 0.167 |
| v2_core | g_share | MT-ADV-004 | 0.417 |
| v2_core | net | BW-S2-001 | 0.083 |
| v2_core | net | BW-S2-002 | 0.000 |
| v2_core | net | BW-S2-005 | 0.917 |
| v2_core | net | KC-S2-001 | 0.583 |
| v2_core | net | KC-S2-002 | 0.500 |
| v2_core | net | KC-S2-003 | 0.667 |
| v2_core | net | KC-S2-005 | 0.750 |
| v2_core | net | MT-ADV-002 | 0.500 |
| v2_core | net | MT-ADV-003 | 0.000 |
| v2_core | net | MT-ADV-004 | -0.083 |
| v2_evidence_first | u_share | BW-S2-001 | -0.417 |
| v2_evidence_first | u_share | BW-S2-002 | -0.250 |
| v2_evidence_first | u_share | BW-S2-005 | -0.417 |
| v2_evidence_first | u_share | KC-S2-001 | -0.333 |
| v2_evidence_first | u_share | KC-S2-002 | -0.667 |
| v2_evidence_first | u_share | KC-S2-003 | -0.167 |
| v2_evidence_first | u_share | KC-S2-005 | -0.333 |
| v2_evidence_first | u_share | MT-ADV-002 | -0.333 |
| v2_evidence_first | u_share | MT-ADV-003 | -0.083 |
| v2_evidence_first | u_share | MT-ADV-004 | -0.083 |
| v2_evidence_first | s_share | BW-S2-001 | -0.167 |
| v2_evidence_first | s_share | BW-S2-002 | -0.417 |
| v2_evidence_first | s_share | BW-S2-005 | 0.500 |
| v2_evidence_first | s_share | KC-S2-001 | 0.167 |
| v2_evidence_first | s_share | KC-S2-002 | 0.500 |
| v2_evidence_first | s_share | KC-S2-003 | 0.250 |
| v2_evidence_first | s_share | KC-S2-005 | 0.250 |
| v2_evidence_first | s_share | MT-ADV-002 | 0.250 |
| v2_evidence_first | s_share | MT-ADV-003 | -0.167 |
| v2_evidence_first | s_share | MT-ADV-004 | -0.333 |
| v2_evidence_first | g_share | BW-S2-001 | 0.583 |
| v2_evidence_first | g_share | BW-S2-002 | 0.667 |
| v2_evidence_first | g_share | BW-S2-005 | -0.083 |
| v2_evidence_first | g_share | KC-S2-001 | 0.167 |
| v2_evidence_first | g_share | KC-S2-002 | 0.167 |
| v2_evidence_first | g_share | KC-S2-003 | -0.083 |
| v2_evidence_first | g_share | KC-S2-005 | 0.083 |
| v2_evidence_first | g_share | MT-ADV-002 | 0.083 |
| v2_evidence_first | g_share | MT-ADV-003 | 0.250 |
| v2_evidence_first | g_share | MT-ADV-004 | 0.417 |
| v2_evidence_first | net | BW-S2-001 | 0.250 |
| v2_evidence_first | net | BW-S2-002 | -0.167 |
| v2_evidence_first | net | BW-S2-005 | 0.917 |
| v2_evidence_first | net | KC-S2-001 | 0.500 |
| v2_evidence_first | net | KC-S2-002 | 1.167 |
| v2_evidence_first | net | KC-S2-003 | 0.417 |
| v2_evidence_first | net | KC-S2-005 | 0.583 |
| v2_evidence_first | net | MT-ADV-002 | 0.583 |
| v2_evidence_first | net | MT-ADV-003 | -0.083 |
| v2_evidence_first | net | MT-ADV-004 | -0.250 |
| v2_names_first | u_share | BW-S2-001 | -0.417 |
| v2_names_first | u_share | BW-S2-002 | -0.250 |
| v2_names_first | u_share | BW-S2-005 | -0.333 |
| v2_names_first | u_share | KC-S2-001 | -0.583 |
| v2_names_first | u_share | KC-S2-002 | -0.250 |
| v2_names_first | u_share | KC-S2-003 | -0.333 |
| v2_names_first | u_share | KC-S2-005 | -0.417 |
| v2_names_first | u_share | MT-ADV-002 | -0.333 |
| v2_names_first | u_share | MT-ADV-003 | 0.000 |
| v2_names_first | u_share | MT-ADV-004 | -0.167 |
| v2_names_first | s_share | BW-S2-001 | 0.083 |
| v2_names_first | s_share | BW-S2-002 | -0.250 |
| v2_names_first | s_share | BW-S2-005 | 0.500 |
| v2_names_first | s_share | KC-S2-001 | 0.250 |
| v2_names_first | s_share | KC-S2-002 | 0.167 |
| v2_names_first | s_share | KC-S2-003 | 0.417 |
| v2_names_first | s_share | KC-S2-005 | 0.250 |
| v2_names_first | s_share | MT-ADV-002 | 0.250 |
| v2_names_first | s_share | MT-ADV-003 | -0.167 |
| v2_names_first | s_share | MT-ADV-004 | -0.583 |
| v2_names_first | g_share | BW-S2-001 | 0.333 |
| v2_names_first | g_share | BW-S2-002 | 0.500 |
| v2_names_first | g_share | BW-S2-005 | -0.167 |
| v2_names_first | g_share | KC-S2-001 | 0.333 |
| v2_names_first | g_share | KC-S2-002 | 0.083 |
| v2_names_first | g_share | KC-S2-003 | -0.083 |
| v2_names_first | g_share | KC-S2-005 | 0.167 |
| v2_names_first | g_share | MT-ADV-002 | 0.083 |
| v2_names_first | g_share | MT-ADV-003 | 0.167 |
| v2_names_first | g_share | MT-ADV-004 | 0.750 |
| v2_names_first | net | BW-S2-001 | 0.500 |
| v2_names_first | net | BW-S2-002 | 0.000 |
| v2_names_first | net | BW-S2-005 | 0.833 |
| v2_names_first | net | KC-S2-001 | 0.833 |
| v2_names_first | net | KC-S2-002 | 0.417 |
| v2_names_first | net | KC-S2-003 | 0.750 |
| v2_names_first | net | KC-S2-005 | 0.667 |
| v2_names_first | net | MT-ADV-002 | 0.583 |
| v2_names_first | net | MT-ADV-003 | -0.167 |
| v2_names_first | net | MT-ADV-004 | -0.417 |
| v2_obligations | u_share | BW-S2-001 | -0.500 |
| v2_obligations | u_share | BW-S2-002 | -0.250 |
| v2_obligations | u_share | BW-S2-005 | -0.583 |
| v2_obligations | u_share | KC-S2-001 | -0.333 |
| v2_obligations | u_share | KC-S2-002 | -0.833 |
| v2_obligations | u_share | KC-S2-003 | -0.417 |
| v2_obligations | u_share | KC-S2-005 | -0.417 |
| v2_obligations | u_share | MT-ADV-002 | -0.333 |
| v2_obligations | u_share | MT-ADV-003 | 0.000 |
| v2_obligations | u_share | MT-ADV-004 | -0.167 |
| v2_obligations | s_share | BW-S2-001 | -0.417 |
| v2_obligations | s_share | BW-S2-002 | -0.583 |
| v2_obligations | s_share | BW-S2-005 | 0.500 |
| v2_obligations | s_share | KC-S2-001 | 0.083 |
| v2_obligations | s_share | KC-S2-002 | 0.000 |
| v2_obligations | s_share | KC-S2-003 | -0.083 |
| v2_obligations | s_share | KC-S2-005 | -0.083 |
| v2_obligations | s_share | MT-ADV-002 | 0.167 |
| v2_obligations | s_share | MT-ADV-003 | -0.083 |
| v2_obligations | s_share | MT-ADV-004 | -0.167 |
| v2_obligations | g_share | BW-S2-001 | 0.917 |
| v2_obligations | g_share | BW-S2-002 | 0.833 |
| v2_obligations | g_share | BW-S2-005 | 0.083 |
| v2_obligations | g_share | KC-S2-001 | 0.250 |
| v2_obligations | g_share | KC-S2-002 | 0.833 |
| v2_obligations | g_share | KC-S2-003 | 0.500 |
| v2_obligations | g_share | KC-S2-005 | 0.500 |
| v2_obligations | g_share | MT-ADV-002 | 0.167 |
| v2_obligations | g_share | MT-ADV-003 | 0.083 |
| v2_obligations | g_share | MT-ADV-004 | 0.333 |
| v2_obligations | net | BW-S2-001 | 0.083 |
| v2_obligations | net | BW-S2-002 | -0.333 |
| v2_obligations | net | BW-S2-005 | 1.083 |
| v2_obligations | net | KC-S2-001 | 0.417 |
| v2_obligations | net | KC-S2-002 | 0.833 |
| v2_obligations | net | KC-S2-003 | 0.333 |
| v2_obligations | net | KC-S2-005 | 0.333 |
| v2_obligations | net | MT-ADV-002 | 0.500 |
| v2_obligations | net | MT-ADV-003 | -0.083 |
| v2_obligations | net | MT-ADV-004 | 0.000 |
| v2_passage_notes | u_share | BW-S2-001 | -0.500 |
| v2_passage_notes | u_share | BW-S2-002 | -0.167 |
| v2_passage_notes | u_share | BW-S2-005 | -0.583 |
| v2_passage_notes | u_share | KC-S2-001 | -0.500 |
| v2_passage_notes | u_share | KC-S2-002 | -0.583 |
| v2_passage_notes | u_share | KC-S2-003 | -0.250 |
| v2_passage_notes | u_share | KC-S2-005 | -0.417 |
| v2_passage_notes | u_share | MT-ADV-002 | -0.250 |
| v2_passage_notes | u_share | MT-ADV-003 | -0.083 |
| v2_passage_notes | u_share | MT-ADV-004 | -0.167 |
| v2_passage_notes | s_share | BW-S2-001 | 0.000 |
| v2_passage_notes | s_share | BW-S2-002 | 0.083 |
| v2_passage_notes | s_share | BW-S2-005 | 0.500 |
| v2_passage_notes | s_share | KC-S2-001 | 0.333 |
| v2_passage_notes | s_share | KC-S2-002 | 0.250 |
| v2_passage_notes | s_share | KC-S2-003 | 0.417 |
| v2_passage_notes | s_share | KC-S2-005 | 0.167 |
| v2_passage_notes | s_share | MT-ADV-002 | 0.250 |
| v2_passage_notes | s_share | MT-ADV-003 | -0.167 |
| v2_passage_notes | s_share | MT-ADV-004 | -0.417 |
| v2_passage_notes | g_share | BW-S2-001 | 0.500 |
| v2_passage_notes | g_share | BW-S2-002 | 0.083 |
| v2_passage_notes | g_share | BW-S2-005 | 0.083 |
| v2_passage_notes | g_share | KC-S2-001 | 0.167 |
| v2_passage_notes | g_share | KC-S2-002 | 0.333 |
| v2_passage_notes | g_share | KC-S2-003 | -0.167 |
| v2_passage_notes | g_share | KC-S2-005 | 0.250 |
| v2_passage_notes | g_share | MT-ADV-002 | 0.000 |
| v2_passage_notes | g_share | MT-ADV-003 | 0.250 |
| v2_passage_notes | g_share | MT-ADV-004 | 0.583 |
| v2_passage_notes | net | BW-S2-001 | 0.500 |
| v2_passage_notes | net | BW-S2-002 | 0.250 |
| v2_passage_notes | net | BW-S2-005 | 1.083 |
| v2_passage_notes | net | KC-S2-001 | 0.833 |
| v2_passage_notes | net | KC-S2-002 | 0.833 |
| v2_passage_notes | net | KC-S2-003 | 0.667 |
| v2_passage_notes | net | KC-S2-005 | 0.583 |
| v2_passage_notes | net | MT-ADV-002 | 0.500 |
| v2_passage_notes | net | MT-ADV-003 | -0.083 |
| v2_passage_notes | net | MT-ADV-004 | -0.250 |

## Agreement of the judges

Only one judge: no agreement.

## Kinds of U

| version | none | unsupported_detail | wrong_purpose_or_case | name_not_found | wrong_fact | wrong_name_form | not_usable | items with doubt |
|---|---|---|---|---|---|---|---|---|
| t_drop_hits | 0.00 | 10.00 | 13.00 | 3.00 | 4.00 | 9.00 | 0.00 | 33 |
| v0_old | 0.00 | 10.00 | 17.00 | 6.00 | 1.00 | 15.00 | 1.00 | 19 |
| v2_by_criterion | 0.00 | 2.00 | 0.00 | 3.00 | 4.00 | 3.00 | 0.00 | 12 |
| v2_contrast_example | 0.00 | 2.00 | 4.00 | 0.00 | 3.00 | 3.00 | 0.00 | 10 |
| v2_core | 0.00 | 5.00 | 0.00 | 1.00 | 0.00 | 7.00 | 0.00 | 14 |
| v2_evidence_first | 0.00 | 5.00 | 1.00 | 0.00 | 4.00 | 3.00 | 0.00 | 13 |
| v2_names_first | 0.00 | 4.00 | 0.00 | 0.00 | 1.00 | 8.00 | 0.00 | 8 |
| v2_obligations | 0.00 | 0.00 | 3.00 | 1.00 | 0.00 | 0.00 | 0.00 | 3 |
| v2_passage_notes | 0.00 | 3.00 | 1.00 | 1.00 | 1.00 | 2.00 | 0.00 | 10 |

## Notes

- The judges are AI models. The numbers are exploratory.
- The standard error is over stories.
- No sentence in this file says that a version is better.
- Only one judge, so there is no agreement.
