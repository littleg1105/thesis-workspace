# Judging scores: round j1

Judges: judge1. Items: 1080. Stories scored: 10.

## Versions

| version | model | S | G | U | net (S - U) |
|---|---|---|---|---|---|
| v0_old | qwen3.8:27b | 48.3% | 15.0% | 36.7% | 11.7% |
| v0_old | gemma4:26b | 70.0% | 3.3% | 26.7% | 43.3% |
| v0_old | all_models | 59.2% | 9.2% | 31.7% | 27.5% |
| v1_format_rules | qwen3.8:27b | 51.7% | 11.7% | 36.7% | 15.0% |
| v1_format_rules | gemma4:26b | 66.7% | 1.7% | 31.7% | 35.0% |
| v1_format_rules | all_models | 59.2% | 6.7% | 34.2% | 25.0% |
| v1_grounding_rules | qwen3.8:27b | 55.0% | 11.7% | 33.3% | 21.7% |
| v1_grounding_rules | gemma4:26b | 68.3% | 1.7% | 30.0% | 38.3% |
| v1_grounding_rules | all_models | 61.7% | 6.7% | 31.7% | 30.0% |
| v1_minimal | qwen3.8:27b | 63.3% | 16.7% | 20.0% | 43.3% |
| v1_minimal | gemma4:26b | 71.7% | 15.0% | 13.3% | 58.3% |
| v1_minimal | all_models | 67.5% | 15.8% | 16.7% | 50.8% |
| v1_minimal_rules | qwen3.8:27b | 55.0% | 16.7% | 28.3% | 26.7% |
| v1_minimal_rules | gemma4:26b | 71.7% | 13.3% | 15.0% | 56.7% |
| v1_minimal_rules | all_models | 63.3% | 15.0% | 21.7% | 41.7% |
| v1_no_examples | qwen3.8:27b | 53.3% | 13.3% | 33.3% | 20.0% |
| v1_no_examples | gemma4:26b | 66.7% | 5.0% | 28.3% | 38.3% |
| v1_no_examples | all_models | 60.0% | 9.2% | 30.8% | 29.2% |
| v1_no_pressure | qwen3.8:27b | 51.7% | 13.3% | 35.0% | 16.7% |
| v1_no_pressure | gemma4:26b | 70.0% | 1.7% | 28.3% | 41.7% |
| v1_no_pressure | all_models | 60.8% | 7.5% | 31.7% | 29.2% |
| v1_no_token_rules | qwen3.8:27b | 45.0% | 6.7% | 48.3% | -3.3% |
| v1_no_token_rules | gemma4:26b | 63.3% | 5.0% | 31.7% | 31.7% |
| v1_no_token_rules | all_models | 54.2% | 5.8% | 40.0% | 14.2% |
| v1_quote_sources | qwen3.8:27b | 63.3% | 5.0% | 31.7% | 31.7% |
| v1_quote_sources | gemma4:26b | 56.7% | 13.3% | 30.0% | 26.7% |
| v1_quote_sources | all_models | 60.0% | 9.2% | 30.8% | 29.2% |

## Failed generations (final, not in S, G or U)

| version | qwen3.8:27b | gemma4:26b |
|---|---|---|
| v0_old | 0 | 0 |
| v1_format_rules | 0 | 0 |
| v1_grounding_rules | 0 | 0 |
| v1_minimal | 0 | 1 |
| v1_minimal_rules | 0 | 0 |
| v1_no_examples | 0 | 0 |
| v1_no_pressure | 0 | 0 |
| v1_no_token_rules | 0 | 0 |
| v1_quote_sources | 0 | 0 |

## Each version against the baseline

| version | metric | stories | mean difference | SE | up | equal | down | sign by model |
|---|---|---|---|---|---|---|---|---|
| v1_format_rules | u_share | 10 | 0.025 | 0.051 | 4 | 4 | 2 | qwen3.8:27b: 0, gemma4:26b: + |
| v1_format_rules | s_share | 10 | 0.000 | 0.060 | 4 | 2 | 4 | qwen3.8:27b: +, gemma4:26b: - |
| v1_format_rules | g_share | 10 | -0.025 | 0.022 | 1 | 6 | 3 | qwen3.8:27b: -, gemma4:26b: - |
| v1_format_rules | net | 10 | -0.025 | 0.109 | 3 | 3 | 4 | qwen3.8:27b: +, gemma4:26b: - |
| v1_grounding_rules | u_share | 10 | 0.000 | 0.061 | 5 | 1 | 4 | qwen3.8:27b: -, gemma4:26b: + |
| v1_grounding_rules | s_share | 10 | 0.025 | 0.050 | 4 | 2 | 4 | qwen3.8:27b: +, gemma4:26b: - |
| v1_grounding_rules | g_share | 10 | -0.025 | 0.028 | 1 | 5 | 4 | qwen3.8:27b: -, gemma4:26b: - |
| v1_grounding_rules | net | 10 | 0.025 | 0.108 | 4 | 1 | 5 | qwen3.8:27b: +, gemma4:26b: - |
| v1_minimal | u_share | 10 | -0.150 | 0.063 | 2 | 1 | 7 | qwen3.8:27b: -, gemma4:26b: - |
| v1_minimal | s_share | 10 | 0.083 | 0.065 | 6 | 1 | 3 | qwen3.8:27b: +, gemma4:26b: + |
| v1_minimal | g_share | 10 | 0.067 | 0.041 | 5 | 3 | 2 | qwen3.8:27b: +, gemma4:26b: + |
| v1_minimal | net | 10 | 0.233 | 0.121 | 7 | 1 | 2 | qwen3.8:27b: +, gemma4:26b: + |
| v1_minimal_rules | u_share | 10 | -0.100 | 0.052 | 2 | 0 | 8 | qwen3.8:27b: -, gemma4:26b: - |
| v1_minimal_rules | s_share | 10 | 0.042 | 0.036 | 5 | 3 | 2 | qwen3.8:27b: +, gemma4:26b: + |
| v1_minimal_rules | g_share | 10 | 0.058 | 0.031 | 6 | 2 | 2 | qwen3.8:27b: +, gemma4:26b: + |
| v1_minimal_rules | net | 10 | 0.142 | 0.084 | 8 | 0 | 2 | qwen3.8:27b: +, gemma4:26b: + |
| v1_no_examples | u_share | 10 | -0.008 | 0.049 | 5 | 1 | 4 | qwen3.8:27b: -, gemma4:26b: + |
| v1_no_examples | s_share | 10 | 0.008 | 0.046 | 3 | 1 | 6 | qwen3.8:27b: +, gemma4:26b: - |
| v1_no_examples | g_share | 10 | 0.000 | 0.035 | 3 | 3 | 4 | qwen3.8:27b: -, gemma4:26b: + |
| v1_no_examples | net | 10 | 0.017 | 0.088 | 2 | 4 | 4 | qwen3.8:27b: +, gemma4:26b: - |
| v1_no_pressure | u_share | 10 | -0.000 | 0.051 | 5 | 2 | 3 | qwen3.8:27b: -, gemma4:26b: + |
| v1_no_pressure | s_share | 10 | 0.017 | 0.062 | 3 | 3 | 4 | qwen3.8:27b: +, gemma4:26b: 0 |
| v1_no_pressure | g_share | 10 | -0.017 | 0.037 | 2 | 4 | 4 | qwen3.8:27b: -, gemma4:26b: - |
| v1_no_pressure | net | 10 | 0.017 | 0.107 | 3 | 2 | 5 | qwen3.8:27b: +, gemma4:26b: - |
| v1_no_token_rules | u_share | 10 | 0.083 | 0.053 | 5 | 3 | 2 | qwen3.8:27b: +, gemma4:26b: + |
| v1_no_token_rules | s_share | 10 | -0.050 | 0.048 | 4 | 1 | 5 | qwen3.8:27b: -, gemma4:26b: - |
| v1_no_token_rules | g_share | 10 | -0.033 | 0.014 | 0 | 6 | 4 | qwen3.8:27b: -, gemma4:26b: + |
| v1_no_token_rules | net | 10 | -0.133 | 0.100 | 4 | 1 | 5 | qwen3.8:27b: -, gemma4:26b: - |
| v1_quote_sources | u_share | 10 | -0.008 | 0.044 | 2 | 4 | 4 | qwen3.8:27b: -, gemma4:26b: + |
| v1_quote_sources | s_share | 10 | 0.008 | 0.040 | 4 | 3 | 3 | qwen3.8:27b: +, gemma4:26b: - |
| v1_quote_sources | g_share | 10 | 0.000 | 0.018 | 2 | 6 | 2 | qwen3.8:27b: -, gemma4:26b: + |
| v1_quote_sources | net | 10 | 0.017 | 0.082 | 5 | 2 | 3 | qwen3.8:27b: +, gemma4:26b: - |

## Differences by story

| version | metric | story | difference |
|---|---|---|---|
| v1_format_rules | u_share | BW-S2-001 | -0.333 |
| v1_format_rules | u_share | BW-S2-002 | 0.083 |
| v1_format_rules | u_share | BW-S2-005 | -0.083 |
| v1_format_rules | u_share | KC-S2-001 | 0.250 |
| v1_format_rules | u_share | KC-S2-002 | -0.000 |
| v1_format_rules | u_share | KC-S2-003 | 0.167 |
| v1_format_rules | u_share | KC-S2-005 | 0.167 |
| v1_format_rules | u_share | MT-ADV-002 | 0.000 |
| v1_format_rules | u_share | MT-ADV-003 | 0.000 |
| v1_format_rules | u_share | MT-ADV-004 | 0.000 |
| v1_format_rules | s_share | BW-S2-001 | 0.417 |
| v1_format_rules | s_share | BW-S2-002 | 0.083 |
| v1_format_rules | s_share | BW-S2-005 | 0.083 |
| v1_format_rules | s_share | KC-S2-001 | -0.250 |
| v1_format_rules | s_share | KC-S2-002 | 0.000 |
| v1_format_rules | s_share | KC-S2-003 | -0.167 |
| v1_format_rules | s_share | KC-S2-005 | -0.167 |
| v1_format_rules | s_share | MT-ADV-002 | -0.083 |
| v1_format_rules | s_share | MT-ADV-003 | -0.000 |
| v1_format_rules | s_share | MT-ADV-004 | 0.083 |
| v1_format_rules | g_share | BW-S2-001 | -0.083 |
| v1_format_rules | g_share | BW-S2-002 | -0.167 |
| v1_format_rules | g_share | BW-S2-005 | 0.000 |
| v1_format_rules | g_share | KC-S2-001 | 0.000 |
| v1_format_rules | g_share | KC-S2-002 | 0.000 |
| v1_format_rules | g_share | KC-S2-003 | 0.000 |
| v1_format_rules | g_share | KC-S2-005 | 0.000 |
| v1_format_rules | g_share | MT-ADV-002 | 0.083 |
| v1_format_rules | g_share | MT-ADV-003 | 0.000 |
| v1_format_rules | g_share | MT-ADV-004 | -0.083 |
| v1_format_rules | net | BW-S2-001 | 0.750 |
| v1_format_rules | net | BW-S2-002 | 0.000 |
| v1_format_rules | net | BW-S2-005 | 0.167 |
| v1_format_rules | net | KC-S2-001 | -0.500 |
| v1_format_rules | net | KC-S2-002 | 0.000 |
| v1_format_rules | net | KC-S2-003 | -0.333 |
| v1_format_rules | net | KC-S2-005 | -0.333 |
| v1_format_rules | net | MT-ADV-002 | -0.083 |
| v1_format_rules | net | MT-ADV-003 | 0.000 |
| v1_format_rules | net | MT-ADV-004 | 0.083 |
| v1_grounding_rules | u_share | BW-S2-001 | -0.250 |
| v1_grounding_rules | u_share | BW-S2-002 | 0.167 |
| v1_grounding_rules | u_share | BW-S2-005 | -0.250 |
| v1_grounding_rules | u_share | KC-S2-001 | 0.167 |
| v1_grounding_rules | u_share | KC-S2-002 | 0.167 |
| v1_grounding_rules | u_share | KC-S2-003 | 0.167 |
| v1_grounding_rules | u_share | KC-S2-005 | 0.167 |
| v1_grounding_rules | u_share | MT-ADV-002 | -0.250 |
| v1_grounding_rules | u_share | MT-ADV-003 | 0.000 |
| v1_grounding_rules | u_share | MT-ADV-004 | -0.083 |
| v1_grounding_rules | s_share | BW-S2-001 | 0.250 |
| v1_grounding_rules | s_share | BW-S2-002 | 0.000 |
| v1_grounding_rules | s_share | BW-S2-005 | 0.083 |
| v1_grounding_rules | s_share | KC-S2-001 | -0.167 |
| v1_grounding_rules | s_share | KC-S2-002 | -0.083 |
| v1_grounding_rules | s_share | KC-S2-003 | -0.167 |
| v1_grounding_rules | s_share | KC-S2-005 | -0.083 |
| v1_grounding_rules | s_share | MT-ADV-002 | 0.250 |
| v1_grounding_rules | s_share | MT-ADV-003 | -0.000 |
| v1_grounding_rules | s_share | MT-ADV-004 | 0.167 |
| v1_grounding_rules | g_share | BW-S2-001 | 0.000 |
| v1_grounding_rules | g_share | BW-S2-002 | -0.167 |
| v1_grounding_rules | g_share | BW-S2-005 | 0.167 |
| v1_grounding_rules | g_share | KC-S2-001 | 0.000 |
| v1_grounding_rules | g_share | KC-S2-002 | -0.083 |
| v1_grounding_rules | g_share | KC-S2-003 | 0.000 |
| v1_grounding_rules | g_share | KC-S2-005 | -0.083 |
| v1_grounding_rules | g_share | MT-ADV-002 | 0.000 |
| v1_grounding_rules | g_share | MT-ADV-003 | 0.000 |
| v1_grounding_rules | g_share | MT-ADV-004 | -0.083 |
| v1_grounding_rules | net | BW-S2-001 | 0.500 |
| v1_grounding_rules | net | BW-S2-002 | -0.167 |
| v1_grounding_rules | net | BW-S2-005 | 0.333 |
| v1_grounding_rules | net | KC-S2-001 | -0.333 |
| v1_grounding_rules | net | KC-S2-002 | -0.250 |
| v1_grounding_rules | net | KC-S2-003 | -0.333 |
| v1_grounding_rules | net | KC-S2-005 | -0.250 |
| v1_grounding_rules | net | MT-ADV-002 | 0.500 |
| v1_grounding_rules | net | MT-ADV-003 | 0.000 |
| v1_grounding_rules | net | MT-ADV-004 | 0.250 |
| v1_minimal | u_share | BW-S2-001 | -0.417 |
| v1_minimal | u_share | BW-S2-002 | 0.000 |
| v1_minimal | u_share | BW-S2-005 | -0.333 |
| v1_minimal | u_share | KC-S2-001 | -0.167 |
| v1_minimal | u_share | KC-S2-002 | 0.167 |
| v1_minimal | u_share | KC-S2-003 | -0.333 |
| v1_minimal | u_share | KC-S2-005 | 0.083 |
| v1_minimal | u_share | MT-ADV-002 | -0.333 |
| v1_minimal | u_share | MT-ADV-003 | -0.083 |
| v1_minimal | u_share | MT-ADV-004 | -0.083 |
| v1_minimal | s_share | BW-S2-001 | 0.083 |
| v1_minimal | s_share | BW-S2-002 | 0.083 |
| v1_minimal | s_share | BW-S2-005 | 0.417 |
| v1_minimal | s_share | KC-S2-001 | 0.000 |
| v1_minimal | s_share | KC-S2-002 | -0.250 |
| v1_minimal | s_share | KC-S2-003 | 0.250 |
| v1_minimal | s_share | KC-S2-005 | -0.083 |
| v1_minimal | s_share | MT-ADV-002 | 0.333 |
| v1_minimal | s_share | MT-ADV-003 | -0.083 |
| v1_minimal | s_share | MT-ADV-004 | 0.083 |
| v1_minimal | g_share | BW-S2-001 | 0.333 |
| v1_minimal | g_share | BW-S2-002 | -0.083 |
| v1_minimal | g_share | BW-S2-005 | -0.083 |
| v1_minimal | g_share | KC-S2-001 | 0.167 |
| v1_minimal | g_share | KC-S2-002 | 0.083 |
| v1_minimal | g_share | KC-S2-003 | 0.083 |
| v1_minimal | g_share | KC-S2-005 | 0.000 |
| v1_minimal | g_share | MT-ADV-002 | 0.000 |
| v1_minimal | g_share | MT-ADV-003 | 0.167 |
| v1_minimal | g_share | MT-ADV-004 | 0.000 |
| v1_minimal | net | BW-S2-001 | 0.500 |
| v1_minimal | net | BW-S2-002 | 0.083 |
| v1_minimal | net | BW-S2-005 | 0.750 |
| v1_minimal | net | KC-S2-001 | 0.167 |
| v1_minimal | net | KC-S2-002 | -0.417 |
| v1_minimal | net | KC-S2-003 | 0.583 |
| v1_minimal | net | KC-S2-005 | -0.167 |
| v1_minimal | net | MT-ADV-002 | 0.667 |
| v1_minimal | net | MT-ADV-003 | 0.000 |
| v1_minimal | net | MT-ADV-004 | 0.167 |
| v1_minimal_rules | u_share | BW-S2-001 | -0.333 |
| v1_minimal_rules | u_share | BW-S2-002 | 0.083 |
| v1_minimal_rules | u_share | BW-S2-005 | -0.250 |
| v1_minimal_rules | u_share | KC-S2-001 | -0.167 |
| v1_minimal_rules | u_share | KC-S2-002 | -0.083 |
| v1_minimal_rules | u_share | KC-S2-003 | -0.167 |
| v1_minimal_rules | u_share | KC-S2-005 | -0.083 |
| v1_minimal_rules | u_share | MT-ADV-002 | -0.083 |
| v1_minimal_rules | u_share | MT-ADV-003 | 0.250 |
| v1_minimal_rules | u_share | MT-ADV-004 | -0.167 |
| v1_minimal_rules | s_share | BW-S2-001 | 0.167 |
| v1_minimal_rules | s_share | BW-S2-002 | -0.083 |
| v1_minimal_rules | s_share | BW-S2-005 | 0.083 |
| v1_minimal_rules | s_share | KC-S2-001 | 0.000 |
| v1_minimal_rules | s_share | KC-S2-002 | 0.000 |
| v1_minimal_rules | s_share | KC-S2-003 | 0.167 |
| v1_minimal_rules | s_share | KC-S2-005 | 0.167 |
| v1_minimal_rules | s_share | MT-ADV-002 | 0.000 |
| v1_minimal_rules | s_share | MT-ADV-003 | -0.167 |
| v1_minimal_rules | s_share | MT-ADV-004 | 0.083 |
| v1_minimal_rules | g_share | BW-S2-001 | 0.167 |
| v1_minimal_rules | g_share | BW-S2-002 | 0.000 |
| v1_minimal_rules | g_share | BW-S2-005 | 0.167 |
| v1_minimal_rules | g_share | KC-S2-001 | 0.167 |
| v1_minimal_rules | g_share | KC-S2-002 | 0.083 |
| v1_minimal_rules | g_share | KC-S2-003 | 0.000 |
| v1_minimal_rules | g_share | KC-S2-005 | -0.083 |
| v1_minimal_rules | g_share | MT-ADV-002 | 0.083 |
| v1_minimal_rules | g_share | MT-ADV-003 | -0.083 |
| v1_minimal_rules | g_share | MT-ADV-004 | 0.083 |
| v1_minimal_rules | net | BW-S2-001 | 0.500 |
| v1_minimal_rules | net | BW-S2-002 | -0.167 |
| v1_minimal_rules | net | BW-S2-005 | 0.333 |
| v1_minimal_rules | net | KC-S2-001 | 0.167 |
| v1_minimal_rules | net | KC-S2-002 | 0.083 |
| v1_minimal_rules | net | KC-S2-003 | 0.333 |
| v1_minimal_rules | net | KC-S2-005 | 0.250 |
| v1_minimal_rules | net | MT-ADV-002 | 0.083 |
| v1_minimal_rules | net | MT-ADV-003 | -0.417 |
| v1_minimal_rules | net | MT-ADV-004 | 0.250 |
| v1_no_examples | u_share | BW-S2-001 | -0.250 |
| v1_no_examples | u_share | BW-S2-002 | 0.083 |
| v1_no_examples | u_share | BW-S2-005 | -0.250 |
| v1_no_examples | u_share | KC-S2-001 | 0.083 |
| v1_no_examples | u_share | KC-S2-002 | 0.167 |
| v1_no_examples | u_share | KC-S2-003 | -0.083 |
| v1_no_examples | u_share | KC-S2-005 | 0.167 |
| v1_no_examples | u_share | MT-ADV-002 | 0.000 |
| v1_no_examples | u_share | MT-ADV-003 | 0.083 |
| v1_no_examples | u_share | MT-ADV-004 | -0.083 |
| v1_no_examples | s_share | BW-S2-001 | 0.333 |
| v1_no_examples | s_share | BW-S2-002 | 0.083 |
| v1_no_examples | s_share | BW-S2-005 | 0.167 |
| v1_no_examples | s_share | KC-S2-001 | -0.083 |
| v1_no_examples | s_share | KC-S2-002 | -0.083 |
| v1_no_examples | s_share | KC-S2-003 | -0.083 |
| v1_no_examples | s_share | KC-S2-005 | -0.083 |
| v1_no_examples | s_share | MT-ADV-002 | 0.000 |
| v1_no_examples | s_share | MT-ADV-003 | -0.083 |
| v1_no_examples | s_share | MT-ADV-004 | -0.083 |
| v1_no_examples | g_share | BW-S2-001 | -0.083 |
| v1_no_examples | g_share | BW-S2-002 | -0.167 |
| v1_no_examples | g_share | BW-S2-005 | 0.083 |
| v1_no_examples | g_share | KC-S2-001 | 0.000 |
| v1_no_examples | g_share | KC-S2-002 | -0.083 |
| v1_no_examples | g_share | KC-S2-003 | 0.167 |
| v1_no_examples | g_share | KC-S2-005 | -0.083 |
| v1_no_examples | g_share | MT-ADV-002 | 0.000 |
| v1_no_examples | g_share | MT-ADV-003 | 0.000 |
| v1_no_examples | g_share | MT-ADV-004 | 0.167 |
| v1_no_examples | net | BW-S2-001 | 0.583 |
| v1_no_examples | net | BW-S2-002 | 0.000 |
| v1_no_examples | net | BW-S2-005 | 0.417 |
| v1_no_examples | net | KC-S2-001 | -0.167 |
| v1_no_examples | net | KC-S2-002 | -0.250 |
| v1_no_examples | net | KC-S2-003 | 0.000 |
| v1_no_examples | net | KC-S2-005 | -0.250 |
| v1_no_examples | net | MT-ADV-002 | 0.000 |
| v1_no_examples | net | MT-ADV-003 | -0.167 |
| v1_no_examples | net | MT-ADV-004 | 0.000 |
| v1_no_pressure | u_share | BW-S2-001 | -0.333 |
| v1_no_pressure | u_share | BW-S2-002 | 0.083 |
| v1_no_pressure | u_share | BW-S2-005 | 0.000 |
| v1_no_pressure | u_share | KC-S2-001 | 0.250 |
| v1_no_pressure | u_share | KC-S2-002 | 0.083 |
| v1_no_pressure | u_share | KC-S2-003 | 0.000 |
| v1_no_pressure | u_share | KC-S2-005 | 0.083 |
| v1_no_pressure | u_share | MT-ADV-002 | -0.167 |
| v1_no_pressure | u_share | MT-ADV-003 | 0.083 |
| v1_no_pressure | u_share | MT-ADV-004 | -0.083 |
| v1_no_pressure | s_share | BW-S2-001 | 0.417 |
| v1_no_pressure | s_share | BW-S2-002 | 0.083 |
| v1_no_pressure | s_share | BW-S2-005 | -0.167 |
| v1_no_pressure | s_share | KC-S2-001 | -0.250 |
| v1_no_pressure | s_share | KC-S2-002 | -0.083 |
| v1_no_pressure | s_share | KC-S2-003 | 0.000 |
| v1_no_pressure | s_share | KC-S2-005 | -0.000 |
| v1_no_pressure | s_share | MT-ADV-002 | 0.000 |
| v1_no_pressure | s_share | MT-ADV-003 | -0.083 |
| v1_no_pressure | s_share | MT-ADV-004 | 0.250 |
| v1_no_pressure | g_share | BW-S2-001 | -0.083 |
| v1_no_pressure | g_share | BW-S2-002 | -0.167 |
| v1_no_pressure | g_share | BW-S2-005 | 0.167 |
| v1_no_pressure | g_share | KC-S2-001 | 0.000 |
| v1_no_pressure | g_share | KC-S2-002 | 0.000 |
| v1_no_pressure | g_share | KC-S2-003 | 0.000 |
| v1_no_pressure | g_share | KC-S2-005 | -0.083 |
| v1_no_pressure | g_share | MT-ADV-002 | 0.167 |
| v1_no_pressure | g_share | MT-ADV-003 | 0.000 |
| v1_no_pressure | g_share | MT-ADV-004 | -0.167 |
| v1_no_pressure | net | BW-S2-001 | 0.750 |
| v1_no_pressure | net | BW-S2-002 | 0.000 |
| v1_no_pressure | net | BW-S2-005 | -0.167 |
| v1_no_pressure | net | KC-S2-001 | -0.500 |
| v1_no_pressure | net | KC-S2-002 | -0.167 |
| v1_no_pressure | net | KC-S2-003 | 0.000 |
| v1_no_pressure | net | KC-S2-005 | -0.083 |
| v1_no_pressure | net | MT-ADV-002 | 0.167 |
| v1_no_pressure | net | MT-ADV-003 | -0.167 |
| v1_no_pressure | net | MT-ADV-004 | 0.333 |
| v1_no_token_rules | u_share | BW-S2-001 | 0.000 |
| v1_no_token_rules | u_share | BW-S2-002 | 0.333 |
| v1_no_token_rules | u_share | BW-S2-005 | 0.000 |
| v1_no_token_rules | u_share | KC-S2-001 | -0.167 |
| v1_no_token_rules | u_share | KC-S2-002 | 0.167 |
| v1_no_token_rules | u_share | KC-S2-003 | 0.167 |
| v1_no_token_rules | u_share | KC-S2-005 | 0.333 |
| v1_no_token_rules | u_share | MT-ADV-002 | 0.083 |
| v1_no_token_rules | u_share | MT-ADV-003 | 0.000 |
| v1_no_token_rules | u_share | MT-ADV-004 | -0.083 |
| v1_no_token_rules | s_share | BW-S2-001 | 0.083 |
| v1_no_token_rules | s_share | BW-S2-002 | -0.250 |
| v1_no_token_rules | s_share | BW-S2-005 | 0.000 |
| v1_no_token_rules | s_share | KC-S2-001 | 0.167 |
| v1_no_token_rules | s_share | KC-S2-002 | -0.167 |
| v1_no_token_rules | s_share | KC-S2-003 | -0.167 |
| v1_no_token_rules | s_share | KC-S2-005 | -0.250 |
| v1_no_token_rules | s_share | MT-ADV-002 | -0.083 |
| v1_no_token_rules | s_share | MT-ADV-003 | 0.083 |
| v1_no_token_rules | s_share | MT-ADV-004 | 0.083 |
| v1_no_token_rules | g_share | BW-S2-001 | -0.083 |
| v1_no_token_rules | g_share | BW-S2-002 | -0.083 |
| v1_no_token_rules | g_share | BW-S2-005 | 0.000 |
| v1_no_token_rules | g_share | KC-S2-001 | 0.000 |
| v1_no_token_rules | g_share | KC-S2-002 | 0.000 |
| v1_no_token_rules | g_share | KC-S2-003 | 0.000 |
| v1_no_token_rules | g_share | KC-S2-005 | -0.083 |
| v1_no_token_rules | g_share | MT-ADV-002 | 0.000 |
| v1_no_token_rules | g_share | MT-ADV-003 | -0.083 |
| v1_no_token_rules | g_share | MT-ADV-004 | 0.000 |
| v1_no_token_rules | net | BW-S2-001 | 0.083 |
| v1_no_token_rules | net | BW-S2-002 | -0.583 |
| v1_no_token_rules | net | BW-S2-005 | 0.000 |
| v1_no_token_rules | net | KC-S2-001 | 0.333 |
| v1_no_token_rules | net | KC-S2-002 | -0.333 |
| v1_no_token_rules | net | KC-S2-003 | -0.333 |
| v1_no_token_rules | net | KC-S2-005 | -0.583 |
| v1_no_token_rules | net | MT-ADV-002 | -0.167 |
| v1_no_token_rules | net | MT-ADV-003 | 0.083 |
| v1_no_token_rules | net | MT-ADV-004 | 0.167 |
| v1_quote_sources | u_share | BW-S2-001 | -0.250 |
| v1_quote_sources | u_share | BW-S2-002 | 0.000 |
| v1_quote_sources | u_share | BW-S2-005 | -0.083 |
| v1_quote_sources | u_share | KC-S2-001 | 0.167 |
| v1_quote_sources | u_share | KC-S2-002 | -0.000 |
| v1_quote_sources | u_share | KC-S2-003 | 0.000 |
| v1_quote_sources | u_share | KC-S2-005 | 0.250 |
| v1_quote_sources | u_share | MT-ADV-002 | -0.083 |
| v1_quote_sources | u_share | MT-ADV-003 | -0.083 |
| v1_quote_sources | u_share | MT-ADV-004 | 0.000 |
| v1_quote_sources | s_share | BW-S2-001 | 0.250 |
| v1_quote_sources | s_share | BW-S2-002 | 0.000 |
| v1_quote_sources | s_share | BW-S2-005 | 0.000 |
| v1_quote_sources | s_share | KC-S2-001 | -0.167 |
| v1_quote_sources | s_share | KC-S2-002 | 0.083 |
| v1_quote_sources | s_share | KC-S2-003 | -0.083 |
| v1_quote_sources | s_share | KC-S2-005 | -0.167 |
| v1_quote_sources | s_share | MT-ADV-002 | 0.083 |
| v1_quote_sources | s_share | MT-ADV-003 | 0.083 |
| v1_quote_sources | s_share | MT-ADV-004 | 0.000 |
| v1_quote_sources | g_share | BW-S2-001 | 0.000 |
| v1_quote_sources | g_share | BW-S2-002 | 0.000 |
| v1_quote_sources | g_share | BW-S2-005 | 0.083 |
| v1_quote_sources | g_share | KC-S2-001 | 0.000 |
| v1_quote_sources | g_share | KC-S2-002 | -0.083 |
| v1_quote_sources | g_share | KC-S2-003 | 0.083 |
| v1_quote_sources | g_share | KC-S2-005 | -0.083 |
| v1_quote_sources | g_share | MT-ADV-002 | 0.000 |
| v1_quote_sources | g_share | MT-ADV-003 | 0.000 |
| v1_quote_sources | g_share | MT-ADV-004 | 0.000 |
| v1_quote_sources | net | BW-S2-001 | 0.500 |
| v1_quote_sources | net | BW-S2-002 | 0.000 |
| v1_quote_sources | net | BW-S2-005 | 0.083 |
| v1_quote_sources | net | KC-S2-001 | -0.333 |
| v1_quote_sources | net | KC-S2-002 | 0.083 |
| v1_quote_sources | net | KC-S2-003 | -0.083 |
| v1_quote_sources | net | KC-S2-005 | -0.417 |
| v1_quote_sources | net | MT-ADV-002 | 0.167 |
| v1_quote_sources | net | MT-ADV-003 | 0.167 |
| v1_quote_sources | net | MT-ADV-004 | 0.000 |

## Agreement of the judges

Only one judge: no agreement.

## Kinds of U

| version | none | unsupported_detail | wrong_purpose_or_case | name_not_found | wrong_fact | wrong_name_form | not_usable | items with doubt |
|---|---|---|---|---|---|---|---|---|
| v0_old | 0.00 | 7.00 | 10.00 | 2.00 | 7.00 | 12.00 | 0.00 | 25 |
| v1_format_rules | 0.00 | 9.00 | 8.00 | 3.00 | 7.00 | 14.00 | 0.00 | 29 |
| v1_grounding_rules | 0.00 | 2.00 | 6.00 | 3.00 | 6.00 | 21.00 | 0.00 | 25 |
| v1_minimal | 0.00 | 2.00 | 1.00 | 1.00 | 4.00 | 12.00 | 0.00 | 8 |
| v1_minimal_rules | 0.00 | 4.00 | 1.00 | 3.00 | 6.00 | 10.00 | 2.00 | 17 |
| v1_no_examples | 0.00 | 8.00 | 5.00 | 3.00 | 5.00 | 16.00 | 0.00 | 26 |
| v1_no_pressure | 0.00 | 6.00 | 9.00 | 2.00 | 6.00 | 15.00 | 0.00 | 24 |
| v1_no_token_rules | 0.00 | 4.00 | 5.00 | 13.00 | 8.00 | 18.00 | 0.00 | 17 |
| v1_quote_sources | 0.00 | 10.00 | 4.00 | 2.00 | 4.00 | 17.00 | 0.00 | 25 |

## Notes

- The judges are AI models. The numbers are exploratory.
- The standard error is over stories.
- No sentence in this file says that a version is better.
- Only one judge, so there is no agreement.
- v1_minimal has 1 failed generation(s) with no requirement to judge: gemma4:26b 1
