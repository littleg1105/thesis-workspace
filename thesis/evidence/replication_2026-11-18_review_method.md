# Source review of the 100-requirement sample

This retrospective note accompanies the ten-project comparison. The first assessment covered 600 requirements. A follow-up used the sample already drawn for a human review, one requirement per drafting method for each of the 50 stories. Language models performed the follow-up. The human rating sheet was still unscored.

## What the reviewers saw

Four AI reviewers divided the sample by project. One covered Bitwarden, Keycloak and Mastodon, one covered GitLab, Grafana and Mattermost, one covered Discourse, Joomla and Nextcloud, and one covered Strapi. Each requirement received one new rating. The masked decisions and reasons were saved before they were joined to the original identifiers, methods and ratings. All 100 items have written reasons. Nineteen items, all rated as general advice, have no entry in the source-location field. The reviewers knew the aggregate result. Some had seen individual records during earlier checks. The assignments did not establish independence from all prior exposure. The retained rating files do not identify a model release for each reviewer.

## How the two reviews were combined

The new rating agreed with the original on 78 of 100 items. Two further AI reviewers divided the 22 disagreements by project and read both rationales alongside the source material. Their decisions upheld four original ratings, upheld 17 follow-up ratings and left one item open. For the full-sample calculation, keep 582 original ratings, replace 17 and count the unresolved item once under each of its two possible interpretations. This recalculation uses the original 300 requirements from each method. Confidence intervals for the initial analysis describe the original ratings.

## Reading the records

- The primary project totals are in `replication_2026-11-18_results.json`. The replication inputs and scripts are in the thesis workspace at revision `455fc8b`.
- `replication_2026-11-18_model_review.csv` joins the two ratings for all 100 items. The `source_checked` column mixes paths starting at `coded_project/real_test_cases` with paths starting at its `replication_2026-11-18` subdirectory. In particular, resolve `review_sheet/`, `docs_snapshots/` and `inputs/` from the replication subdirectory.
- `replication_2026-11-18_adjudication.csv` gives the decision, source location, reason and qualification for each disagreement. Its `source_locations` paths start at `coded_project/real_test_cases`.
- A fresh human reviewer should receive the masked requirements and source materials separately. Both CSVs identify the drafting methods and disclose earlier ratings.
