# Round 4 (screening): the 2 by 2 design and the render step

## S, G, U of 100 for each version

| version | model | S | G | U | score (S - U) |
|---|---|---|---|---|---|
| v2_passage_notes | gemma4:26b | 60.0 | 36.7 | 3.3 | 56.7 |
| v2_passage_notes | qwen3.8:27b | 58.3 | 28.3 | 13.3 | 45.0 |
| v2_passage_notes | both | 59.2 | 32.5 | 8.3 | 50.8 |
| v3_pn_render | gemma4:26b | 65.3 | 31.3 | 3.3 | 62.0 |
| v3_pn_render | qwen3.8:27b | 56.7 | 33.3 | 10.0 | 46.7 |
| v3_pn_render | both | 61.0 | 32.3 | 6.7 | 54.3 |
| v3_pn_render_fact | gemma4:26b | 70.0 | 30.0 | 0.0 | 70.0 |
| v3_pn_render_fact | qwen3.8:27b | 86.7 | 5.0 | 8.3 | 78.3 |
| v3_pn_render_fact | both | 78.3 | 17.5 | 4.2 | 74.2 |
| v3_pn_render_hits | gemma4:26b | 76.3 | 23.7 | 0.0 | 76.3 |
| v3_pn_render_hits | qwen3.8:27b | 68.3 | 28.3 | 3.3 | 65.0 |
| v3_pn_render_hits | both | 72.3 | 26.0 | 1.7 | 70.7 |
| v3_pn_render_fact_hits | gemma4:26b | 76.7 | 21.7 | 1.7 | 75.0 |
| v3_pn_render_fact_hits | qwen3.8:27b | 88.3 | 5.0 | 6.7 | 81.7 |
| v3_pn_render_fact_hits | both | 82.5 | 13.3 | 4.2 | 78.3 |

## Effects over the 10 stories

| effect | measure | stories | mean difference (points) | standard error | ratio | stories up | stories down |
|---|---|---|---|---|---|---|---|
| render: B minus A | net | 10 | +3.5 | 8.3 | +0.42 | 5 | 4 |
| render: B minus A | s | 10 | +1.8 | 5.4 | +0.34 | 5 | 4 |
| render: B minus A | g | 10 | -0.2 | 3.4 | -0.05 | 4 | 4 |
| render: B minus A | u | 10 | -1.7 | 3.2 | -0.51 | 1 | 2 |
| fact: (C + F) minus (B + D), halved | net | 10 | +13.8 | 6.6 | +2.08 | 7 | 3 |
| fact: (C + F) minus (B + D), halved | s | 10 | +13.8 | 5.6 | +2.44 | 7 | 2 |
| fact: (C + F) minus (B + D), halved | g | 10 | -13.8 | 5.2 | -2.66 | 2 | 7 |
| fact: (C + F) minus (B + D), halved | u | 10 | +0.0 | 1.9 | +0.00 | 4 | 3 |
| hits: (D + F) minus (B + C), halved | net | 10 | +10.3 | 6.8 | +1.51 | 8 | 2 |
| hits: (D + F) minus (B + C), halved | s | 10 | +7.8 | 4.6 | +1.67 | 8 | 2 |
| hits: (D + F) minus (B + C), halved | g | 10 | -5.3 | 3.6 | -1.45 | 2 | 6 |
| hits: (D + F) minus (B + C), halved | u | 10 | -2.5 | 2.9 | -0.87 | 2 | 5 |
| fact and hits together change more than the sum (interaction) | net | 10 | -12.2 | 7.8 | -1.55 | 3 | 7 |
| fact and hits together change more than the sum (interaction) | s | 10 | -7.2 | 5.5 | -1.30 | 3 | 6 |
| fact and hits together change more than the sum (interaction) | g | 10 | +2.2 | 4.7 | +0.47 | 4 | 5 |
| fact and hits together change more than the sum (interaction) | u | 10 | +5.0 | 3.3 | +1.50 | 5 | 2 |
| all three changes: F minus A | net | 10 | +27.5 | 14.2 | +1.93 | 6 | 3 |
| all three changes: F minus A | s | 10 | +23.3 | 11.2 | +2.08 | 6 | 3 |
| all three changes: F minus A | g | 10 | -19.2 | 9.7 | -1.97 | 2 | 7 |
| all three changes: F minus A | u | 10 | -4.2 | 4.7 | -0.89 | 2 | 3 |

## The render step on the Keycloak stories only

| effect | measure | stories | mean difference (points) | standard error | ratio | stories up | stories down |
|---|---|---|---|---|---|---|---|
| render: B minus A | net | 4 | +10.4 | 20.5 | +0.51 | 3 | 1 |
| render: B minus A | s | 4 | +6.3 | 12.0 | +0.52 | 3 | 1 |
| render: B minus A | g | 4 | -2.1 | 4.0 | -0.52 | 1 | 2 |
| render: B minus A | u | 4 | -4.2 | 8.7 | -0.48 | 1 | 2 |

## The hits change on the Mastodon stories only (the only stories where a hit can stay)

| effect | measure | stories | mean difference (points) | standard error | ratio | stories up | stories down |
|---|---|---|---|---|---|---|---|
| hits | net | 3 | +11.9 | 12.9 | +0.93 | 2 | 1 |
| hits | s | 3 | +11.9 | 12.2 | +0.98 | 2 | 1 |
| hits | g | 3 | -11.9 | 11.9 | -1.00 | 0 | 1 |
| hits | u | 3 | +0.0 | 2.4 | +0.00 | 1 | 1 |

## Effects for each model (score only)

| effect | model | mean difference (points) | standard error | ratio |
|---|---|---|---|---|
| render: B minus A | gemma4:26b | +5.3 | 10.5 | +0.51 |
| render: B minus A | qwen3.8:27b | +1.7 | 9.1 | +0.18 |
| fact | gemma4:26b | +3.3 | 5.6 | +0.60 |
| fact | qwen3.8:27b | +24.2 | 9.7 | +2.48 |
| hits | gemma4:26b | +9.7 | 6.1 | +1.59 |
| hits | qwen3.8:27b | +10.8 | 11.0 | +0.98 |

## S / G / U counts for each story (both models; one judge)

| story | v2_passage_notes | v3_pn_render | v3_pn_render_fact | v3_pn_render_hits | v3_pn_render_fact_hits |
|---|---|---|---|---|---|
| BW-S2-001 | 3/9/0 | 4/8/0 | 6/6/0 | 4/8/0 | 8/4/0 |
| BW-S2-002 | 6/6/0 | 5/7/0 | 8/4/0 | 6/6/0 | 8/4/0 |
| BW-S2-005 | 5/6/1 | 3/8/1 | 10/2/0 | 6/6/0 | 9/3/0 |
| KC-S2-001 | 10/1/1 | 7/2/3 | 7/3/2 | 9/2/1 | 9/2/1 |
| KC-S2-002 | 5/3/4 | 9/2/1 | 9/1/2 | 10/2/0 | 12/0/0 |
| KC-S2-003 | 8/1/3 | 9/0/3 | 12/0/0 | 11/1/0 | 12/0/0 |
| KC-S2-005 | 10/1/1 | 11/1/0 | 12/0/0 | 9/2/1 | 9/0/3 |
| MT-ADV-002 | 12/0/0 | 12/0/0 | 11/0/1 | 12/0/0 | 12/0/0 |
| MT-ADV-003 | 11/1/0 | 10/2/0 | 10/2/0 | 11/1/0 | 8/3/1 |
| MT-ADV-004 | 1/11/0 | 3/8/0 | 9/3/0 | 8/3/0 | 11/0/0 |

## Kinds of U for each version (mean over the judges)

| version | unsupported_detail | wrong_purpose_or_case | name_not_found | wrong_fact | wrong_name_form | not_usable |
|---|---|---|---|---|---|---|
| v2_passage_notes | 3.0 | 2.0 | 0.0 | 0.0 | 5.0 | 0.0 |
| v3_pn_render | 3.0 | 1.0 | 0.0 | 4.0 | 0.0 | 0.0 |
| v3_pn_render_fact | 3.0 | 0.0 | 2.0 | 0.0 | 0.0 | 0.0 |
| v3_pn_render_hits | 0.0 | 1.0 | 0.0 | 1.0 | 0.0 | 0.0 |
| v3_pn_render_fact_hits | 2.0 | 1.0 | 2.0 | 0.0 | 0.0 | 0.0 |
