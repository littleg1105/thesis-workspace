# Search methods compared with no AI text model (exploratory, 16 November 2026)

Count: needed names (answer-key identifiers) that stand in the selected documentation text. Match rule: exact, case-sensitive substring (the rule of the scout). 15 stories, 167 names (mastodon 30, keycloak 66, bitwarden 71). 5 names stand in no documentation file, so 162 is the upper limit.

| arm | mastodon | keycloak | bitwarden | all | whole-token count | mean tokens | mean passages | mean pages | text from other files (KC, BW) | stories better / equal / worse than A |
|---|---|---|---|---|---|---|---|---|---|---|
| A. present tool, stored passages (as it ran) | 26 | 29 | 22 | 77 | 77 | 1483 | 4.5 | 2.5 | 47% | 0 / 15 / 0 |
| B. present method made again (old query, cut 0.4, 30 candidates, reranker, best 5) | 26 | 35 | 24 | 85 | 85 | 1421 | 4.7 | 2.7 | 47% | 3 / 11 / 1 |
| C. clean query only (cut 0.4, 30 candidates, reranker, best 5) | 26 | 25 | 39 | 90 | 90 | 1415 | 4.9 | 2.5 | 31% | 4 / 8 / 3 |
| D. dense 50, reranker | best 5 sections | 26 | 25 | 36 | 87 | 87 | 1459 | 5.0 | 2.5 | 27% | 3 / 9 / 3 |
| D. dense 50, reranker | sections to 3000 tokens | 26 | 43 | 50 | 119 | 118 | 2977 | 12.5 | 4.7 | 43% | 8 / 6 / 1 |
| D. dense 50, reranker | page fill to 3000 tokens | 26 | 52 | 55 | 133 | 132 | 2985 | 14.8 | 2.5 | 38% | 10 / 5 / 0 |
| D. dense 50, reranker | sections to 4500 tokens | 26 | 49 | 52 | 127 | 126 | 4481 | 19.3 | 7.0 | 53% | 9 / 5 / 1 |
| D. dense 50, reranker | page fill to 4500 tokens | 26 | 56 | 55 | 137 | 136 | 4485 | 23.9 | 4.1 | 54% | 10 / 5 / 0 |
| D. dense 50, reranker | sections to 6000 tokens | 26 | 57 | 55 | 138 | 137 | 5976 | 25.5 | 8.4 | 62% | 10 / 5 / 0 |
| D. dense 50, reranker | page fill to 6000 tokens | 26 | 56 | 55 | 137 | 136 | 5979 | 32.1 | 5.0 | 65% | 10 / 5 / 0 |
| E. dense + word search merged, reranker | best 5 sections | 26 | 25 | 40 | 91 | 90 | 1451 | 5.0 | 2.6 | 26% | 3 / 9 / 3 |
| E. dense + word search merged, reranker | sections to 3000 tokens | 26 | 44 | 57 | 127 | 126 | 2976 | 12.3 | 4.8 | 40% | 8 / 6 / 1 |
| E. dense + word search merged, reranker | page fill to 3000 tokens | 26 | 52 | 64 | 142 | 141 | 2987 | 15.7 | 2.6 | 35% | 10 / 5 / 0 |
| E. dense + word search merged, reranker | sections to 4500 tokens | 26 | 51 | 59 | 136 | 135 | 4479 | 18.2 | 6.7 | 53% | 9 / 5 / 1 |
| E. dense + word search merged, reranker | page fill to 4500 tokens | 26 | 56 | 64 | 146 | 145 | 4481 | 23.5 | 3.7 | 52% | 10 / 5 / 0 |
| E. dense + word search merged, reranker | sections to 6000 tokens | 26 | 56 | 66 | 148 | 147 | 5976 | 24.5 | 8.5 | 60% | 10 / 5 / 0 |
| E. dense + word search merged, reranker | page fill to 6000 tokens | 26 | 56 | 64 | 146 | 145 | 5981 | 31.9 | 4.8 | 64% | 10 / 5 / 0 |
| F. reranker over every section of the folder | best 5 sections | 26 | 25 | 40 | 91 | 90 | 1398 | 5.0 | 2.7 | 26% | 3 / 9 / 3 |
| F. reranker over every section of the folder | sections to 3000 tokens | 26 | 42 | 57 | 125 | 124 | 2977 | 12.7 | 5.7 | 44% | 8 / 6 / 1 |
| F. reranker over every section of the folder | page fill to 3000 tokens | 26 | 52 | 63 | 141 | 140 | 2987 | 16.1 | 2.7 | 35% | 10 / 5 / 0 |
| F. reranker over every section of the folder | sections to 4500 tokens | 26 | 48 | 59 | 133 | 132 | 4482 | 19.2 | 7.3 | 54% | 9 / 5 / 1 |
| F. reranker over every section of the folder | page fill to 4500 tokens | 26 | 56 | 63 | 145 | 144 | 4483 | 24.5 | 3.7 | 52% | 10 / 5 / 0 |
| F. reranker over every section of the folder | sections to 6000 tokens | 26 | 55 | 66 | 147 | 146 | 5978 | 25.7 | 9.0 | 59% | 10 / 5 / 0 |
| F. reranker over every section of the folder | page fill to 6000 tokens | 26 | 56 | 63 | 145 | 144 | 5984 | 32.7 | 4.9 | 64% | 10 / 5 / 0 |
| G. dense + word search merged, NO reranker | best 5 sections | 26 | 38 | 40 | 104 | 104 | 1407 | 5.0 | 2.5 | 27% | 8 / 6 / 1 |
| G. dense + word search merged, NO reranker | sections to 3000 tokens | 26 | 45 | 51 | 122 | 121 | 2979 | 12.6 | 4.5 | 39% | 9 / 6 / 0 |
| G. dense + word search merged, NO reranker | page fill to 3000 tokens | 26 | 57 | 52 | 135 | 134 | 2983 | 14.6 | 2.5 | 32% | 10 / 5 / 0 |
| G. dense + word search merged, NO reranker | sections to 4500 tokens | 26 | 54 | 54 | 134 | 133 | 4488 | 17.7 | 5.9 | 47% | 10 / 5 / 0 |
| G. dense + word search merged, NO reranker | page fill to 4500 tokens | 26 | 57 | 52 | 135 | 134 | 4484 | 22.1 | 3.9 | 52% | 10 / 5 / 0 |
| G. dense + word search merged, NO reranker | sections to 6000 tokens | 26 | 57 | 55 | 138 | 137 | 5972 | 23.3 | 7.7 | 57% | 10 / 5 / 0 |
| G. dense + word search merged, NO reranker | page fill to 6000 tokens | 26 | 57 | 52 | 135 | 134 | 5982 | 30.2 | 4.9 | 64% | 10 / 5 / 0 |
| H. word search only, NO reranker | best 5 sections | 26 | 38 | 45 | 109 | 108 | 1252 | 5.0 | 2.3 | 10% | 8 / 6 / 1 |
| H. word search only, NO reranker | sections to 3000 tokens | 26 | 48 | 61 | 135 | 134 | 2975 | 12.3 | 4.5 | 35% | 10 / 5 / 0 |
| H. word search only, NO reranker | page fill to 3000 tokens | 26 | 58 | 63 | 147 | 146 | 2983 | 15.1 | 2.5 | 29% | 10 / 5 / 0 |
| H. word search only, NO reranker | sections to 4500 tokens | 26 | 53 | 62 | 141 | 140 | 4473 | 17.4 | 5.7 | 46% | 10 / 5 / 0 |
| H. word search only, NO reranker | page fill to 4500 tokens | 26 | 58 | 63 | 147 | 146 | 4480 | 22.8 | 3.8 | 50% | 10 / 5 / 0 |
| H. word search only, NO reranker | sections to 6000 tokens | 26 | 56 | 66 | 148 | 147 | 5975 | 22.9 | 7.1 | 55% | 10 / 5 / 0 |
| H. word search only, NO reranker | page fill to 6000 tokens | 26 | 58 | 63 | 147 | 146 | 5980 | 29.3 | 4.6 | 63% | 10 / 5 / 0 |
| I. dense only, clean query, NO reranker | best 5 sections | 26 | 39 | 33 | 98 | 98 | 1387 | 5.0 | 2.5 | 28% | 8 / 5 / 2 |
| I. dense only, clean query, NO reranker | sections to 3000 tokens | 26 | 44 | 49 | 119 | 118 | 2986 | 13.4 | 5.1 | 46% | 9 / 5 / 1 |
| I. dense only, clean query, NO reranker | page fill to 3000 tokens | 26 | 47 | 54 | 127 | 126 | 2984 | 14.8 | 2.4 | 39% | 10 / 5 / 0 |
| I. dense only, clean query, NO reranker | sections to 4500 tokens | 26 | 53 | 51 | 130 | 129 | 4481 | 19.9 | 7.4 | 56% | 9 / 6 / 0 |
| I. dense only, clean query, NO reranker | page fill to 4500 tokens | 26 | 50 | 54 | 130 | 129 | 4481 | 22.2 | 3.2 | 54% | 10 / 5 / 0 |
| I. dense only, clean query, NO reranker | sections to 6000 tokens | 26 | 54 | 52 | 132 | 131 | 5983 | 25.7 | 8.9 | 62% | 10 / 5 / 0 |
| I. dense only, clean query, NO reranker | page fill to 6000 tokens | 26 | 56 | 54 | 136 | 135 | 5977 | 30.7 | 4.5 | 63% | 10 / 5 / 0 |
| J. pages ranked by word search over whole pages | page fill to 3000 tokens | 10 | 56 | 62 | 128 | 127 | 2980 | 15.1 | 2.5 | 29% | 10 / 2 / 3 |
| K. pages ranked by word search, sections inside ordered by the reranker | page fill to 3000 tokens | 26 | 57 | 63 | 146 | 145 | 2990 | 15.7 | 2.5 | 29% | 10 / 5 / 0 |
| L. pages ranked by word search, whole pages with no page limit | page fill to 3000 tokens | 10 | 61 | 58 | 129 | 129 | 2978 | 14.2 | 2.1 | 23% | 10 / 2 / 3 |
| J. pages ranked by word search over whole pages | page fill to 4500 tokens | 10 | 57 | 62 | 129 | 128 | 4484 | 21.8 | 3.6 | 50% | 10 / 2 / 3 |
| K. pages ranked by word search, sections inside ordered by the reranker | page fill to 4500 tokens | 26 | 59 | 63 | 148 | 147 | 4479 | 22.3 | 3.6 | 50% | 10 / 5 / 0 |
| L. pages ranked by word search, whole pages with no page limit | page fill to 4500 tokens | 10 | 61 | 65 | 136 | 135 | 4483 | 19.4 | 2.5 | 35% | 10 / 2 / 3 |
| J. pages ranked by word search over whole pages | page fill to 6000 tokens | 10 | 57 | 62 | 129 | 128 | 5974 | 30.0 | 4.3 | 63% | 10 / 2 / 3 |
| K. pages ranked by word search, sections inside ordered by the reranker | page fill to 6000 tokens | 26 | 59 | 64 | 149 | 148 | 5976 | 30.9 | 4.3 | 63% | 10 / 5 / 0 |
| L. pages ranked by word search, whole pages with no page limit | page fill to 6000 tokens | 10 | 64 | 66 | 140 | 139 | 5981 | 24.9 | 2.8 | 46% | 10 / 2 / 3 |

## Needed names inside the candidate lists (before the selection)

| candidate list | mastodon | keycloak | bitwarden | all |
|---|---|---|---|---|
| dense, old query, 30 | 26 | 48 | 54 | 128 |
| dense, clean query, 30 | 26 | 56 | 57 | 139 |
| dense, clean query, 50 | 26 | 59 | 60 | 145 |
| word search, clean query, 30 | 26 | 56 | 69 | 151 |
| word search, clean query, 50 | 26 | 58 | 70 | 154 |
| dense 30 + word search 30 merged | 26 | 58 | 70 | 154 |
| whole folder (upper limit) | 26 | 65 | 71 | 162 |

## Each story, for the main arms (names found / names needed)

| story | needed | A | B | C | D sections | D page fill | E sections | E page fill | F sections | F page fill | G sections | G page fill | H sections | H page fill | I sections | I page fill | J page fill | K page fill | L page fill |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MT-ADV-001 | 13 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 0 | 12 | 0 |
| MT-ADV-002 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| MT-ADV-003 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 |
| MT-ADV-004 | 3 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0 | 2 | 0 |
| MT-ADV-005 | 4 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0 | 2 | 0 |
| KC-S2-001 | 9 | 3 | 3 | 3 | 7 | 8 | 8 | 8 | 7 | 8 | 7 | 7 | 7 | 8 | 7 | 7 | 6 | 8 | 6 |
| KC-S2-002 | 11 | 8 | 8 | 8 | 11 | 11 | 11 | 11 | 11 | 11 | 11 | 11 | 11 | 11 | 11 | 11 | 10 | 11 | 10 |
| KC-S2-003 | 11 | 6 | 6 | 3 | 3 | 10 | 3 | 10 | 3 | 10 | 7 | 10 | 8 | 10 | 7 | 10 | 10 | 10 | 10 |
| KC-S2-004 | 16 | 3 | 3 | 3 | 10 | 13 | 11 | 13 | 10 | 13 | 11 | 16 | 11 | 16 | 11 | 10 | 16 | 16 | 16 |
| KC-S2-005 | 19 | 9 | 15 | 8 | 18 | 14 | 18 | 14 | 17 | 14 | 18 | 13 | 16 | 13 | 17 | 12 | 15 | 14 | 19 |
| BW-S2-001 | 19 | 2 | 0 | 12 | 18 | 18 | 18 | 18 | 18 | 18 | 18 | 17 | 19 | 18 | 18 | 18 | 19 | 18 | 18 |
| BW-S2-002 | 14 | 9 | 9 | 12 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 |
| BW-S2-003 | 14 | 5 | 7 | 10 | 11 | 14 | 11 | 13 | 11 | 12 | 13 | 13 | 11 | 13 | 11 | 14 | 10 | 12 | 14 |
| BW-S2-004 | 10 | 4 | 4 | 1 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 4 | 5 | 5 | 5 | 5 |
| BW-S2-005 | 14 | 2 | 4 | 4 | 4 | 4 | 11 | 14 | 11 | 14 | 4 | 3 | 13 | 13 | 4 | 3 | 14 | 14 | 14 |

Arm letters: A. present tool, stored passages (as it ran); B. present method made again (old query, cut 0.4, 30 candidates, reranker, best 5); C. clean query only (cut 0.4, 30 candidates, reranker, best 5); D. dense 50, reranker; E. dense + word search merged, reranker; F. reranker over every section of the folder; G. dense + word search merged, NO reranker; H. word search only, NO reranker; I. dense only, clean query, NO reranker; J. pages ranked by word search over whole pages; K. pages ranked by word search, sections inside ordered by the reranker; L. pages ranked by word search, whole pages with no page limit

## Candidates under the 0.4 cut (count in the dense list)

| story | old query, in best 30 | clean query, in best 30 | clean query, in best 50 |
|---|---|---|---|
| MT-ADV-001 | 0 | 26 | 46 |
| MT-ADV-002 | 28 | 24 | 44 |
| MT-ADV-003 | 0 | 6 | 26 |
| MT-ADV-004 | 26 | 17 | 37 |
| MT-ADV-005 | 21 | 2 | 22 |
| KC-S2-001 | 0 | 0 | 0 |
| KC-S2-002 | 18 | 13 | 33 |
| KC-S2-003 | 0 | 0 | 1 |
| KC-S2-004 | 11 | 0 | 0 |
| KC-S2-005 | 0 | 0 | 5 |
| BW-S2-001 | 0 | 0 | 15 |
| BW-S2-002 | 3 | 9 | 29 |
| BW-S2-003 | 0 | 16 | 36 |
| BW-S2-004 | 7 | 22 | 42 |
| BW-S2-005 | 8 | 22 | 42 |

Reranker time over every section of one folder: median 0.8 s, longest 2.4 s (15 runs).

