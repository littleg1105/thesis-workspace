# Replication of the final test on ten products, with stories from real feature requests

18 November 2026. All ten products are complete. The protocol was saved before the first search: `PROTOCOL.md` (with six dated addenda).

## 1. The answer

**What held on each of the ten products: the new tool writes almost no wrong requirement.** Of 300 judged requirements of each tool, 105 of the old tool and 7 of the new tool are wrong or unsupported (35.0 against 2.3 of 100). The final test gave 32.7 against 4.2 of 100. Counted the other way: 65.0 of 100 requirements of the old tool are correct (specific and supported, or general), and 97.7 of 100 of the new tool.

**What held in part: the share of requirements that are specific to the product and supported (S).** It went from 46.7 to 59.3 of 100. The difference is +12.7 points, with a 95% interval of +3.0 to +22.3; chance gives a difference of this size in 3 of 100 cases. It is less than half of the +31.5 points of the final test (53.0 against 84.5). It rose in eight products and fell in two.

**What rose in place of S: the general requirement (G),** from 18.3 to 38.3 of 100. Where the manual does not cover a request, the new tool writes a general requirement. That is what its prompt asks for, and a general requirement is a correct answer.

What was compared: the old tool (search by meaning plus code search, prompt of May) and the new tool (word search by page, prompt with the passage rule). Both got the documentation of the product, the same two models, and the same story, criteria and system description. What was counted: for each story, method and model, 3 requirements were drawn at random (30 for each method and product, 600 in all). Two AI judges checked each stated fact against the documentation and the source code.

| Product | S, old tool | S, new tool | S difference, points (95% interval) | Wrong (U), old | Wrong (U), new | General (G), old | General (G), new | Result for S |
|---|---|---|---|---|---|---|---|---|
| Mattermost | 15 of 30 (50%) | 26 of 30 (87%) | +36.7 (-10.5 to +83.9) | 12 of 30 | 0 of 30 | 3 of 30 | 4 of 30 | held |
| GitLab | 14 of 30 (47%) | 21 of 30 (70%) | +23.3 (-17.0 to +63.7) | 13 of 30 | 0 of 30 | 3 of 30 | 9 of 30 | held |
| Mastodon | 9 of 30 (30%) | 15 of 30 (50%) | +20.0 (-41.0 to +81.0) | 12 of 30 | 1 of 30 | 9 of 30 | 14 of 30 | held |
| Nextcloud | 13 of 30 (43%) | 19 of 30 (63%) | +20.0 (-37.4 to +77.4) | 11 of 30 | 2 of 30 | 6 of 30 | 9 of 30 | held |
| Joomla | 18 of 30 (60%) | 23 of 30 (77%) | +16.7 (-31.9 to +65.2) | 5 of 30 | 0 of 30 | 7 of 30 | 7 of 30 | held |
| Strapi | 18 of 30 (60%) | 23 of 30 (77%) | +16.7 (-27.2 to +60.6) | 7 of 30 | 0 of 30 | 5 of 30 | 7 of 30 | held |
| Bitwarden | 11 of 30 (37%) | 14 of 30 (47%) | +10.0 (-27.6 to +47.6) | 9 of 30 | 1 of 30 | 10 of 30 | 15 of 30 | weakened |
| Discourse | 10 of 30 (33%) | 11 of 30 (37%) | +3.3 (-48.2 to +54.9) | 16 of 30 | 2 of 30 | 4 of 30 | 17 of 30 | weakened |
| Keycloak | 17 of 30 (57%) | 15 of 30 (50%) | -6.7 (-47.0 to +33.7) | 11 of 30 | 1 of 30 | 2 of 30 | 14 of 30 | reversed |
| Grafana | 15 of 30 (50%) | 11 of 30 (37%) | -13.3 (-70.8 to +44.1) | 9 of 30 | 0 of 30 | 6 of 30 | 19 of 30 | reversed |

"Held", "weakened" and "reversed" follow the rule of the protocol (section 9) and describe the point value of S. Each product has 5 stories, so its interval is wide: no product alone shows an S difference that is safe against chance. The wrong share is lower for the new tool in each product.

| Group (each product has the same weight) | Products | Stories | S, old | S, new | S difference (95% interval) | Chance | U, old | U, new | U difference (95% interval) |
|---|---|---|---|---|---|---|---|---|---|
| All ten | 10 | 50 | 46.7% | 59.3% | +12.7 (+3.0 to +22.3) | 3 of 100 | 35.0% | 2.3% | -32.7 (-39.7 to -26.0) |
| The original three (Mastodon, Keycloak, Bitwarden) | 3 | 15 | 41.1% | 48.9% | +7.8 (-10.0 to +24.4) | 49 of 100 | 35.6% | 3.3% | -32.2 (-44.4 to -20.0) |
| The other seven | 7 | 35 | 49.0% | 63.8% | +14.8 (+2.9 to +27.1) | 4 of 100 | 34.8% | 1.9% | -32.9 (-41.4 to -24.8) |
| GitLab and Mattermost (used before in the search-only comparison of 16 November) | 2 | 10 | 48.3% | 78.3% | +30.0 (+11.7 to +50.0) | 2 of 100 | 41.7% | 0.0% | -41.7 (-58.3 to -28.3) |
| The other five (Grafana, Discourse, Joomla, Nextcloud, Strapi) | 5 | 25 | 49.3% | 58.0% | +8.7 (-6.0 to +23.3) | 33 of 100 | 32.0% | 2.7% | -29.3 (-38.7 to -20.0) |

The S share of the new tool was higher in 28 stories, equal in 6 and lower in 16. The U share was lower in 40 stories, equal in 9 and higher in 1. With the ten products as the sample, the 95% interval of the S difference is +2.1 to +23.3. Chance gives the U difference in fewer than 1 of 10,000 cases.

![Difference for each product](figure_s_difference.png)

## 2. Why the S share rose less than in the final test

The final test wrote its stories from the documentation, so each story had a page that covers it. A real feature request often asks for something that the manual does not describe.

- In such a case the new tool writes general requirements. In 7 of 50 stories it wrote no specific and supported requirement in the sample (MT-RP-005, KC-RP-004, BW-RP-006, GR-RP-001, GR-RP-003, DC-RP-004, DC-RP-005); 40 of these 42 requirements are general and 2 are wrong.
- The old tool states a fact about the product in most requirements, also where it has no base for it. 245 of its 300 judged requirements state a fact about the product, and 140 of these are supported (57 of 100). For the new tool it is 185 of 300, and 178 are supported (96 of 100). This number was computed after the result.
- The most frequent error of the old tool is the same as in the final test: a real name, often from a code-search hit, used for a different feature or case (46 of its 105 wrong requirements).
- One answer of the old tool has 4.76 requirements: 2.18 specific and supported, 0.91 general, 1.67 wrong. One answer of the new tool has 3.02 requirements: 1.77 specific and supported, 1.16 general, 0.09 wrong. So the new tool does not give more supported specific requirements for each answer. It gives fewer requirements, and almost none is wrong.
- Both models show the same direction. Gemma: S 55 to 62 of 100, U 35 to 0. Qwen: S 39 to 57 of 100, U 35 to 5. All 7 wrong requirements of the new tool are from Qwen.

## 3. What the evidence supports in the thesis

The wording is the author's decision. This is the advice.

The evidence supports:

- "On 50 stories from real feature requests of ten products, 98 of 100 judged requirements of the new tool were correct (specific and supported, or general), against 65 of 100 for the old tool. The new tool wrote 7 wrong or unsupported requirements of 300; the old tool wrote 105 (AI judges). The wrong share was lower in each of the ten products."
- "The share of requirements that are specific to the product and supported rose from 47 to 59 of 100 (+12.7 points, 95% interval +3 to +22). It rose in eight products and fell in two."
- "Where the documentation does not cover a request, the new tool writes a general requirement. This is the intended behaviour: a general requirement is correct, and a wrong statement about the product costs the reader time."
- "The value of 53 against 84.5 of 100 of the final test holds for stories that the documentation covers."

The evidence does not support:

- that the rise of 31.5 points in the S share holds on other applications (measured: +12.7, and the interval ends below 31.5);
- that the new tool gives more product-specific requirements for each answer (1.77 against 2.18);
- "proved".

## 4. What was done

- **Stories.** A script built a list of feature requests from the public tracker of each project (label or category for feature requests, a security term in the title, created from 2023 to the date of the source commit) and put it in a random order with a fixed seed. One Sonnet agent for each product took the first five that passed five fixed points. It saw the first post only: no comment, no fix, no documentation, no source code. 50 stories exist, each with its source URL (`stories/stories_index.json`). One Bitwarden story was removed by the overlap check and replaced by the next candidate. Strapi needed the fallback rule of the protocol (requests from 2019 on).
- **Documentation.** Six products had a manual in the workspace or in the source tree. For Discourse, Joomla, Nextcloud and Strapi the text pages of the official documentation repository were fetched at the last commit before the date of the source commit (addendum 5 of the protocol).
- **Runs.** 10 products x 5 stories x 2 models x 2 methods x 3 answers = 600 planned answers. 598 exist; 2 failed after three attempts (old tool, Gemma, one Nextcloud story: the answer was not valid JSON). Cost: 1.63 US dollars. The old search found no documentation passage for 2 stories and no code hit for 24 of 100 story and model pairs; the code-search agent gave an unreadable answer 8 times. These stories stayed in the run.
- **Labels.** 600 requirements, two Sonnet judges each (100 agents), blind to the method. They agreed on 556 (93 of 100, kappa 0.88). Four Opus judges decided 40 of the other 44. The main session decided 4 where three labels differed, without the key.
- **Checks.** Ten checks of the records pass (`analysis/verification.txt`): each stored prompt is equal to the prompt that the lab code builds from the stored passages; the lab code has the hashes of the final test; both methods got the same story and system description. The overall numbers were computed a second time with other code. The thesis Word and PDF files have the hashes of the start.

## 5. Limits

1. Five stories and 30 judged requirements for each method and product. A product result can change with one or two stories.
2. The judges are AI models. A requirement of the new tool often names a passage, so a judge can guess the method. The human sheet is not rated.
3. An audit by the main session of 30 items with two equal labels confirmed 26. Four labels U are open to another reading, and each one is a requirement of the old tool. If all four were S, the old tool has 144 in place of 140 supported requirements (48.0 of 100), and the S difference is +11.3 points.
4. Three of the 4 decisions of the main session are on requirements of the old tool, one on the new tool. With the label of the Opus judge in place of them, the old tool has S 46.3 and U 35.3 of 100; the new tool does not change.
5. The S share depends on what the manual covers. The snapshot of Discourse holds the developer documentation only (the guides for administrators are forum pages). The manual of Joomla is the developer manual. The GitLab source tree is the public mirror and has no code of the paid edition.
6. The largest S difference is on GitLab and Mattermost. Their documentation sets were used in the search work of 16 November, with other stories. The prompt of the new tool was tuned on Mastodon, Keycloak and Bitwarden.
7. The documentation of four products was fetched after the result of the first six was known. Its rule, the stories and each setting were fixed before.
8. The story writers are AI agents. The Mattermost tracker holds mainly tickets written by staff.
9. The hosted models have no seed. A second run gives other answers.
10. The session that built the tools ran this replication.

## 6. Open points

- **Human review.** `review_sheet/` has 100 items (10 for each product, 5 for each method), with the method and the AI label hidden. The labels are empty.
- **The thesis folder on the computer.** The records are in `main` on GitHub since 18 November 2026, 22:05 (first committed on the branch `claude/secreqgen-replication-ten-repos-9b33c0` at 21:57). The thesis folder on the computer is behind GitHub and does not have them.

## 7. Records and commands

- Folder: `coded_project/real_test_cases/replication_2026-11-18/`. Start with `README.md`. This page is a copy of `report/REPORT.md` of that folder.
- Run command: `scripts/run_all.sh <python> <products>`. Analysis: `scripts/repl_analysis.py`. Numbers: `analysis/results.md` and `analysis/results.json`. Figure: `analysis/figure_s_difference.png` and `.pdf`.
- Saved for each answer: the prompt with its passages, the raw answer, the parsed requirements, attempts and cost (`runs/rp_<product>/`).
