# Replication: results of the planned analysis

Made by `scripts/repl_analysis.py`. S = specific to the product and supported by its sources. G = general. U = wrong, not supported or not usable.
A difference is NEW minus OLD in percentage points. The interval of a product comes from its 5 story differences (t, 95%); it is rough.

## Each product

| Product | Group | S, OLD | S, NEW | S difference (95% interval) | Stories up / equal / down | U, OLD | U, NEW | U difference | G, OLD | G, NEW | Word |
|---|---|---|---|---|---|---|---|---|---|---|---|
| mastodon | original | 9/30 (30%) | 15/30 (50%) | +20.0 (-41.0 to +81.0) | 3 / 0 / 2 | 12/30 (40%) | 1/30 (3%) | -36.7 | 9/30 (30%) | 14/30 (47%) | held |
| keycloak | original | 17/30 (57%) | 15/30 (50%) | -6.7 (-47.0 to +33.7) | 3 / 0 / 2 | 11/30 (37%) | 1/30 (3%) | -33.3 | 2/30 (7%) | 14/30 (47%) | reversed |
| bitwarden | original | 11/30 (37%) | 14/30 (47%) | +10.0 (-27.6 to +47.6) | 3 / 1 / 1 | 9/30 (30%) | 1/30 (3%) | -26.7 | 10/30 (33%) | 15/30 (50%) | weakened |
| gitlab | search_only | 14/30 (47%) | 21/30 (70%) | +23.3 (-17.0 to +63.7) | 3 / 1 / 1 | 13/30 (43%) | 0/30 (0%) | -43.3 | 3/30 (10%) | 9/30 (30%) | held |
| mattermost | search_only | 15/30 (50%) | 26/30 (87%) | +36.7 (-10.5 to +83.9) | 4 / 1 / 0 | 12/30 (40%) | 0/30 (0%) | -40.0 | 3/30 (10%) | 4/30 (13%) | held |
| grafana | new | 15/30 (50%) | 11/30 (37%) | -13.3 (-70.8 to +44.1) | 1 / 0 / 4 | 9/30 (30%) | 0/30 (0%) | -30.0 | 6/30 (20%) | 19/30 (63%) | reversed |
| discourse | new | 10/30 (33%) | 11/30 (37%) | +3.3 (-48.2 to +54.9) | 2 / 1 / 2 | 16/30 (53%) | 2/30 (7%) | -46.7 | 4/30 (13%) | 17/30 (57%) | weakened |
| joomla | new | 18/30 (60%) | 23/30 (77%) | +16.7 (-31.9 to +65.2) | 3 / 0 / 2 | 5/30 (17%) | 0/30 (0%) | -16.7 | 7/30 (23%) | 7/30 (23%) | held |
| nextcloud | new | 13/30 (43%) | 19/30 (63%) | +20.0 (-37.4 to +77.4) | 3 / 1 / 1 | 11/30 (37%) | 2/30 (7%) | -30.0 | 6/30 (20%) | 9/30 (30%) | held |
| strapi | new | 18/30 (60%) | 23/30 (77%) | +16.7 (-27.2 to +60.6) | 3 / 1 / 1 | 7/30 (23%) | 0/30 (0%) | -23.3 | 5/30 (17%) | 7/30 (23%) | held |

## Groups (each product has the same weight)

| Group | Products | Stories | S, OLD | S, NEW | S difference (bootstrap 95%) | p (sign flip) | Products up / down | U, OLD | U, NEW | U difference (bootstrap 95%) | p (sign flip) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| all products | 10 | 50 | 46.7% | 59.3% | +12.7 (+3.0 to +22.3) | 0.0285 | 8 / 2 | 35.0% | 2.3% | -32.7 (-39.7 to -26.0) | below 0.0001 |
| original three | 3 | 15 | 41.1% | 48.9% | +7.8 (-10.0 to +24.4) | 0.4934 | 2 / 1 | 35.6% | 3.3% | -32.2 (-44.4 to -20.0) | 0.0010 |
| other products | 7 | 35 | 49.0% | 63.8% | +14.8 (+2.9 to +27.1) | 0.0400 | 6 / 1 | 34.8% | 1.9% | -32.9 (-41.4 to -24.8) | below 0.0001 |
| GitLab and Mattermost | 2 | 10 | 48.3% | 78.3% | +30.0 (+11.7 to +50.0) | 0.0234 | 2 / 0 | 41.7% | 0.0% | -41.7 (-58.3 to -28.3) | 0.0020 |
| new products | 5 | 25 | 49.3% | 58.0% | +8.7 (-6.0 to +23.3) | 0.3276 | 4 / 1 | 32.0% | 2.7% | -29.3 (-38.7 to -20.0) | below 0.0001 |

Products as the sample (all products, S difference): standard error 4.7, 95% interval +2.1 to +23.3 (t over 10 products).
Reference: the final test gave S 53.0 against 84.5 of 100 (difference +31.5) and U 32.7 against 4.2 of 100.

## Each model (all analysed products together)

| Method and model | Items | S | G | U |
|---|---|---|---|---|
| NEW gemma4:26b | 150 | 62.0% | 38.0% | 0.0% |
| NEW qwen3.8:27b | 150 | 56.7% | 38.7% | 4.7% |
| OLD gemma4:26b | 150 | 54.7% | 10.7% | 34.7% |
| OLD qwen3.8:27b | 150 | 38.7% | 26.0% | 35.3% |

## One answer (mean of the two models)

| Method | Requirements | S | G | U |
|---|---|---|---|---|
| OLD | 4.76 | 2.18 | 0.91 | 1.67 |
| NEW | 3.02 | 1.77 | 1.16 | 0.09 |

## Kinds of U

| Method | name_not_found | unsupported_detail | wrong_fact | wrong_name_form | wrong_purpose_or_case | not_usable |
|---|---|---|---|---|---|---|
| NEW | 3 | 1 | 0 | 2 | 0 | 1 |
| OLD | 17 | 20 | 12 | 10 | 46 | 0 |

## Judges

- Items: 600. The two judges gave the same label for 92.7 of 100 (kappa 0.88).
- Source of the final label: {'two judges agree': 556, 'main session': 4, 'third judge (two of three)': 40}.
- With the label of the third judge in place of each decision of the main session: {"NEW": {"S": 59.3, "G": 38.3, "U": 2.3}, "OLD": {"S": 46.3, "G": 18.3, "U": 35.3}}.

## Runs and searches

| Product | Answers | Failed attempts | Answers after a new attempt | Answers with no requirement | Old search: story and model pairs with no documentation | Pairs with no code hit |
|---|---|---|---|---|---|---|
| mastodon | 60 | 0 | 0 | 0 | 2 of 10 | 2 of 10 |
| keycloak | 60 | 0 | 0 | 0 | 0 of 10 | 1 of 10 |
| bitwarden | 60 | 1 | 1 | 0 | 0 of 10 | 3 of 10 |
| gitlab | 60 | 0 | 0 | 0 | 2 of 10 | 2 of 10 |
| mattermost | 60 | 0 | 0 | 0 | 0 of 10 | 3 of 10 |
| grafana | 60 | 0 | 0 | 0 | 0 of 10 | 2 of 10 |
| discourse | 60 | 0 | 0 | 0 | 0 of 10 | 1 of 10 |
| joomla | 60 | 0 | 0 | 0 | 0 of 10 | 4 of 10 |
| nextcloud | 58 | 7 | 1 | 0 | 0 of 10 | 2 of 10 |
| strapi | 60 | 0 | 0 | 0 | 0 of 10 | 4 of 10 |
