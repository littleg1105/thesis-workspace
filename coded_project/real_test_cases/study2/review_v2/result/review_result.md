Date: 2026-11-16 (UTC, Coordinated Universal Time). SHA-256 (a file fingerprint) of the label files: labels_names_george.csv=a519e6cc74632ed4505ab1db4c3c1d23f2ccff1ea9b9e0f88020697c075fd9b7, labels_names_gemini_run1.csv=13b7c5f77a8660692bbede99ca573aa281402168aae828c9bae243a50da7da76, labels_names_gemini_run2.csv=241b7ff296e710b9d16bbe074efb2b67aa2cfac96beb85da04f36053d2ba3c84, labels_names_gpt_run1.csv=4e05aa83710d3b71b0f311a45dbf79e2bebc88898f6e275c5bdf89bb2adb243c, labels_names_gpt_run2.csv=b25d0d5f69f970dbf7df5df8da5ac97265112b010a427fc261b88f594a8ff7c5, labels_support_gemini_run1.csv=195be9e7d7e7de2997f5a233d3e35478b8220388af9309057d105be5a3ff4f2c, labels_support_gemini_run2.csv=17dfc3bdcfc7af26d2f80234c96aea57fd7a6ade9e5727ffd722c453a1e5c235, labels_support_gpt_run1.csv=207dd7966334341579dd945d0d03debda78680ab6e2809b05bae77762ae4f179, labels_support_gpt_run2.csv=77d3a7de2d72800b10118558e0203489a68a1adb001604b7aaa628c59aea3471. SHA-256 of the key: b4d2a23d07221e5f6a5eb796c60cdd5373c7174082044ae888d84859a1e0f988.

# Result of the blinded review of Study 2

The scoring tool score_study2_review.py wrote this file after it opened the key. It holds tables and verdicts only.
The review has two parts on the same 60 generated requirements (items). Part 1 (the names) has one human rater and two AI raters. Part 2 (the support) has two AI raters and no human rater.
The registered validation by two human reviewers is not delivered.
AI means artificial intelligence. The two AI raters are Gemini and GPT. For each AI rater, run 1 gives its labels of record. Run 2 gives only the agreement of that rater with itself (self-agreement).
A is the arm with no documents. B is retrieved passages. C is passages plus extracted tokens. D is the whole corpus. "With documents" means arms B, C and D together.
Part 1 labels (after the five steps of the names rules): P means that one or more names of the product are left, and the search found each of them. N means that the search did not find one or more of the names that are left. G means that no name of the product is left. A name is left when it is not in the story or the system description and step 2 of the rules did not remove it. "Not found" means that the local documentation folder and the local repository do not contain the name. It does not prove that the name is invented.
Part 2 labels: S means specific and supported. G means generic and correct. U means unsupported or wrong.
X means missing: an AI rater gave no valid label for the item. X is never a label. An item with X for a rater is left out of each statistic that uses that rater. "Left out" counts these items.
n is the number of items that a row uses. CI means confidence interval. Each interval of a rate is an exact Clopper-Pearson 95% interval.
Rounding (analysis lock, section 3, point 5): rates and interval limits in percent with one decimal, p-values with four decimals ("p < 0.0001" below that), kappa with two decimals. "not defined" means that the value does not exist. review_result.json keeps the full values, and each verdict uses the full values.
The 60 items were not sized for the tests, so the tests have low power. A verdict "not shown" is not proof that there is no difference.

## Part 1. The names (one human rater and two AI raters)

### 1.1 Primary result: human labels

Each row shows the count and the share of P, N and G in one group of items, under the labels of the human rater.

#### Human labels: all generators

| Group | n | P | P rate (95% CI) | N | N rate (95% CI) | G | G rate (95% CI) |
|---|---|---|---|---|---|---|---|
| A | 17 | 3 | 17.6% [3.8%, 43.4%] | 3 | 17.6% [3.8%, 43.4%] | 11 | 64.7% [38.3%, 85.8%] |
| B | 16 | 13 | 81.2% [54.4%, 96.0%] | 0 | 0.0% [0.0%, 20.6%] | 3 | 18.8% [4.0%, 45.6%] |
| C | 16 | 14 | 87.5% [61.7%, 98.4%] | 1 | 6.2% [0.2%, 30.2%] | 1 | 6.2% [0.2%, 30.2%] |
| D | 11 | 8 | 72.7% [39.0%, 94.0%] | 0 | 0.0% [0.0%, 28.5%] | 3 | 27.3% [6.0%, 61.0%] |
| With documents (B+C+D) | 43 | 35 | 81.4% [66.6%, 91.6%] | 1 | 2.3% [0.1%, 12.3%] | 7 | 16.3% [6.8%, 30.7%] |
| All arms | 60 | 38 | 63.3% [49.9%, 75.4%] | 4 | 6.7% [1.8%, 16.2%] | 18 | 30.0% [18.8%, 43.2%] |

#### Human labels: generator Gemma

| Group | n | P | P rate (95% CI) | N | N rate (95% CI) | G | G rate (95% CI) |
|---|---|---|---|---|---|---|---|
| A | 9 | 2 | 22.2% [2.8%, 60.0%] | 2 | 22.2% [2.8%, 60.0%] | 5 | 55.6% [21.2%, 86.3%] |
| B | 9 | 6 | 66.7% [29.9%, 92.5%] | 0 | 0.0% [0.0%, 33.6%] | 3 | 33.3% [7.5%, 70.1%] |
| C | 9 | 9 | 100.0% [66.4%, 100.0%] | 0 | 0.0% [0.0%, 33.6%] | 0 | 0.0% [0.0%, 33.6%] |
| D | 6 | 5 | 83.3% [35.9%, 99.6%] | 0 | 0.0% [0.0%, 45.9%] | 1 | 16.7% [0.4%, 64.1%] |
| With documents (B+C+D) | 24 | 20 | 83.3% [62.6%, 95.3%] | 0 | 0.0% [0.0%, 14.2%] | 4 | 16.7% [4.7%, 37.4%] |
| All arms | 33 | 22 | 66.7% [48.2%, 82.0%] | 2 | 6.1% [0.7%, 20.2%] | 9 | 27.3% [13.3%, 45.5%] |

#### Human labels: generator Qwen

| Group | n | P | P rate (95% CI) | N | N rate (95% CI) | G | G rate (95% CI) |
|---|---|---|---|---|---|---|---|
| A | 8 | 1 | 12.5% [0.3%, 52.7%] | 1 | 12.5% [0.3%, 52.7%] | 6 | 75.0% [34.9%, 96.8%] |
| B | 7 | 7 | 100.0% [59.0%, 100.0%] | 0 | 0.0% [0.0%, 41.0%] | 0 | 0.0% [0.0%, 41.0%] |
| C | 7 | 5 | 71.4% [29.0%, 96.3%] | 1 | 14.3% [0.4%, 57.9%] | 1 | 14.3% [0.4%, 57.9%] |
| D | 5 | 3 | 60.0% [14.7%, 94.7%] | 0 | 0.0% [0.0%, 52.2%] | 2 | 40.0% [5.3%, 85.3%] |
| With documents (B+C+D) | 19 | 15 | 78.9% [54.4%, 93.9%] | 1 | 5.3% [0.1%, 26.0%] | 3 | 15.8% [3.4%, 39.6%] |
| All arms | 27 | 16 | 59.3% [38.8%, 77.6%] | 2 | 7.4% [0.9%, 24.3%] | 9 | 33.3% [16.5%, 54.0%] |

#### Human labels: project bitwarden (description only)

| Group | n | P | P rate (95% CI) | N | N rate (95% CI) | G | G rate (95% CI) |
|---|---|---|---|---|---|---|---|
| A | 6 | 0 | 0.0% [0.0%, 45.9%] | 2 | 33.3% [4.3%, 77.7%] | 4 | 66.7% [22.3%, 95.7%] |
| B | 6 | 5 | 83.3% [35.9%, 99.6%] | 0 | 0.0% [0.0%, 45.9%] | 1 | 16.7% [0.4%, 64.1%] |
| C | 6 | 6 | 100.0% [54.1%, 100.0%] | 0 | 0.0% [0.0%, 45.9%] | 0 | 0.0% [0.0%, 45.9%] |
| D | 6 | 5 | 83.3% [35.9%, 99.6%] | 0 | 0.0% [0.0%, 45.9%] | 1 | 16.7% [0.4%, 64.1%] |
| With documents (B+C+D) | 18 | 16 | 88.9% [65.3%, 98.6%] | 0 | 0.0% [0.0%, 18.5%] | 2 | 11.1% [1.4%, 34.7%] |
| All arms | 24 | 16 | 66.7% [44.7%, 84.4%] | 2 | 8.3% [1.0%, 27.0%] | 6 | 25.0% [9.8%, 46.7%] |

#### Human labels: project keycloak (description only)

| Group | n | P | P rate (95% CI) | N | N rate (95% CI) | G | G rate (95% CI) |
|---|---|---|---|---|---|---|---|
| A | 6 | 3 | 50.0% [11.8%, 88.2%] | 0 | 0.0% [0.0%, 45.9%] | 3 | 50.0% [11.8%, 88.2%] |
| B | 5 | 4 | 80.0% [28.4%, 99.5%] | 0 | 0.0% [0.0%, 52.2%] | 1 | 20.0% [0.5%, 71.6%] |
| C | 5 | 4 | 80.0% [28.4%, 99.5%] | 1 | 20.0% [0.5%, 71.6%] | 0 | 0.0% [0.0%, 52.2%] |
| D | 0 | 0 | not defined | 0 | not defined | 0 | not defined |
| With documents (B+C+D) | 10 | 8 | 80.0% [44.4%, 97.5%] | 1 | 10.0% [0.3%, 44.5%] | 1 | 10.0% [0.3%, 44.5%] |
| All arms | 16 | 11 | 68.8% [41.3%, 89.0%] | 1 | 6.2% [0.2%, 30.2%] | 4 | 25.0% [7.3%, 52.4%] |

#### Human labels: project mastodon (description only)

| Group | n | P | P rate (95% CI) | N | N rate (95% CI) | G | G rate (95% CI) |
|---|---|---|---|---|---|---|---|
| A | 5 | 0 | 0.0% [0.0%, 52.2%] | 1 | 20.0% [0.5%, 71.6%] | 4 | 80.0% [28.4%, 99.5%] |
| B | 5 | 4 | 80.0% [28.4%, 99.5%] | 0 | 0.0% [0.0%, 52.2%] | 1 | 20.0% [0.5%, 71.6%] |
| C | 5 | 4 | 80.0% [28.4%, 99.5%] | 0 | 0.0% [0.0%, 52.2%] | 1 | 20.0% [0.5%, 71.6%] |
| D | 5 | 3 | 60.0% [14.7%, 94.7%] | 0 | 0.0% [0.0%, 52.2%] | 2 | 40.0% [5.3%, 85.3%] |
| With documents (B+C+D) | 15 | 11 | 73.3% [44.9%, 92.2%] | 0 | 0.0% [0.0%, 21.8%] | 4 | 26.7% [7.8%, 55.1%] |
| All arms | 20 | 11 | 55.0% [31.5%, 76.9%] | 1 | 5.0% [0.1%, 24.9%] | 8 | 40.0% [19.1%, 63.9%] |

### 1.2 Agreement between the raters

Missing labels (X) in each AI file of part 1: labels_names_gemini_run1.csv 0, labels_names_gemini_run2.csv 0, labels_names_gpt_run1.csv 0, labels_names_gpt_run2.csv 0.

Raters of record: the human, Gemini run 1 and GPT run 1. Kappa is Cohen's kappa without weights. The interval is a percentile bootstrap with 10000 resamples and seed 20261114. The band is the Landis and Koch band. "Resamples with no kappa" counts the resamples that the interval leaves out. Each pair uses the items where both raters have a valid label. "Left out (X)" counts the other items.

| Pair | n | Left out (X) | Same label | Raw agreement | Kappa | Kappa 95% CI | Resamples with no kappa | Band |
|---|---|---|---|---|---|---|---|---|
| Human and Gemini | 60 | 0 | 53 | 88.3% | 0.77 | [0.59, 0.91] | 0 | substantial |
| Human and GPT | 60 | 0 | 52 | 86.7% | 0.73 | [0.54, 0.89] | 0 | substantial |
| Gemini and GPT | 60 | 0 | 59 | 98.3% | 0.97 | [0.89, 1.00] | 0 | almost perfect |

#### Table of labels: rows Human, columns Gemini

| | P | N | G |
|---|---|---|---|
| P | 35 | 1 | 2 |
| N | 1 | 2 | 1 |
| G | 2 | 0 | 16 |

#### Table of labels: rows Human, columns GPT

| | P | N | G |
|---|---|---|---|
| P | 35 | 1 | 2 |
| N | 2 | 1 | 1 |
| G | 2 | 0 | 16 |

#### Table of labels: rows Gemini, columns GPT

| | P | N | G |
|---|---|---|---|
| P | 38 | 0 | 0 |
| N | 1 | 2 | 0 |
| G | 0 | 0 | 19 |

Fleiss' kappa for the three raters of record: 0.82 (almost perfect). It uses the 60 items with three valid labels. Left out (X): 0.

#### Self-agreement of each AI rater (run 1 against run 2)

Each row uses the items that have a valid label in both runs.

| Rater | n | Left out (X) | Same label | Raw agreement | Kappa | Kappa 95% CI | Resamples with no kappa | Band |
|---|---|---|---|---|---|---|---|---|
| Gemini | 60 | 0 | 59 | 98.3% | 0.97 | [0.89, 1.00] | 0 | almost perfect |
| GPT | 60 | 0 | 60 | 100.0% | 1.00 | [1.00, 1.00] | 0 | almost perfect |

### 1.3 Majority label (a sensitivity row)

The majority label is the label that at least 2 of the three raters of record give. X is not a label. So an item has no majority when its three labels are all different, or when X leaves fewer than two equal valid labels.
Items with a majority: 60. Items with no majority: 0 (items with an X among them: 0). An item with no majority is left out of these rows. Items with no majority: none.

#### Majority label: all generators

| Group | n | P | P rate (95% CI) | N | N rate (95% CI) | G | G rate (95% CI) | Left out |
|---|---|---|---|---|---|---|---|---|
| A | 17 | 2 | 11.8% [1.5%, 36.4%] | 3 | 17.6% [3.8%, 43.4%] | 12 | 70.6% [44.0%, 89.7%] | 0 |
| B | 16 | 14 | 87.5% [61.7%, 98.4%] | 0 | 0.0% [0.0%, 20.6%] | 2 | 12.5% [1.6%, 38.3%] | 0 |
| C | 16 | 14 | 87.5% [61.7%, 98.4%] | 0 | 0.0% [0.0%, 20.6%] | 2 | 12.5% [1.6%, 38.3%] | 0 |
| D | 11 | 8 | 72.7% [39.0%, 94.0%] | 0 | 0.0% [0.0%, 28.5%] | 3 | 27.3% [6.0%, 61.0%] | 0 |
| With documents (B+C+D) | 43 | 36 | 83.7% [69.3%, 93.2%] | 0 | 0.0% [0.0%, 8.2%] | 7 | 16.3% [6.8%, 30.7%] | 0 |
| All arms | 60 | 38 | 63.3% [49.9%, 75.4%] | 3 | 5.0% [1.0%, 13.9%] | 19 | 31.7% [20.3%, 45.0%] | 0 |

#### Majority label: generator Gemma

| Group | n | P | P rate (95% CI) | N | N rate (95% CI) | G | G rate (95% CI) | Left out |
|---|---|---|---|---|---|---|---|---|
| A | 9 | 2 | 22.2% [2.8%, 60.0%] | 1 | 11.1% [0.3%, 48.2%] | 6 | 66.7% [29.9%, 92.5%] | 0 |
| B | 9 | 7 | 77.8% [40.0%, 97.2%] | 0 | 0.0% [0.0%, 33.6%] | 2 | 22.2% [2.8%, 60.0%] | 0 |
| C | 9 | 9 | 100.0% [66.4%, 100.0%] | 0 | 0.0% [0.0%, 33.6%] | 0 | 0.0% [0.0%, 33.6%] | 0 |
| D | 6 | 5 | 83.3% [35.9%, 99.6%] | 0 | 0.0% [0.0%, 45.9%] | 1 | 16.7% [0.4%, 64.1%] | 0 |
| With documents (B+C+D) | 24 | 21 | 87.5% [67.6%, 97.3%] | 0 | 0.0% [0.0%, 14.2%] | 3 | 12.5% [2.7%, 32.4%] | 0 |
| All arms | 33 | 23 | 69.7% [51.3%, 84.4%] | 1 | 3.0% [0.1%, 15.8%] | 9 | 27.3% [13.3%, 45.5%] | 0 |

#### Majority label: generator Qwen

| Group | n | P | P rate (95% CI) | N | N rate (95% CI) | G | G rate (95% CI) | Left out |
|---|---|---|---|---|---|---|---|---|
| A | 8 | 0 | 0.0% [0.0%, 36.9%] | 2 | 25.0% [3.2%, 65.1%] | 6 | 75.0% [34.9%, 96.8%] | 0 |
| B | 7 | 7 | 100.0% [59.0%, 100.0%] | 0 | 0.0% [0.0%, 41.0%] | 0 | 0.0% [0.0%, 41.0%] | 0 |
| C | 7 | 5 | 71.4% [29.0%, 96.3%] | 0 | 0.0% [0.0%, 41.0%] | 2 | 28.6% [3.7%, 71.0%] | 0 |
| D | 5 | 3 | 60.0% [14.7%, 94.7%] | 0 | 0.0% [0.0%, 52.2%] | 2 | 40.0% [5.3%, 85.3%] | 0 |
| With documents (B+C+D) | 19 | 15 | 78.9% [54.4%, 93.9%] | 0 | 0.0% [0.0%, 17.6%] | 4 | 21.1% [6.1%, 45.6%] | 0 |
| All arms | 27 | 15 | 55.6% [35.3%, 74.5%] | 2 | 7.4% [0.9%, 24.3%] | 10 | 37.0% [19.4%, 57.6%] | 0 |

### 1.4 Script label (a description)

The script label is the letter that the names rules give when step 2 of the rules removes no row. The tool computes it from the table of names of each item in sheet.json. It takes the rows with the kind "name of the product" that are not in the story or the system description. If there is no such row, the letter is G. If one or more of these rows was not found, the letter is N. In each other case it is P.
Items where the script label is the same as the human label: 53 of 60 (raw agreement 88.3%).

| Group | n | P | P rate (95% CI) | N | N rate (95% CI) | G | G rate (95% CI) |
|---|---|---|---|---|---|---|---|
| A | 17 | 2 | 11.8% [1.5%, 36.4%] | 4 | 23.5% [6.8%, 49.9%] | 11 | 64.7% [38.3%, 85.8%] |
| B | 16 | 14 | 87.5% [61.7%, 98.4%] | 0 | 0.0% [0.0%, 20.6%] | 2 | 12.5% [1.6%, 38.3%] |
| C | 16 | 13 | 81.2% [54.4%, 96.0%] | 1 | 6.2% [0.2%, 30.2%] | 2 | 12.5% [1.6%, 38.3%] |
| D | 11 | 8 | 72.7% [39.0%, 94.0%] | 0 | 0.0% [0.0%, 28.5%] | 3 | 27.3% [6.0%, 61.0%] |
| With documents (B+C+D) | 43 | 35 | 81.4% [66.6%, 91.6%] | 1 | 2.3% [0.1%, 12.3%] | 7 | 16.3% [6.8%, 30.7%] |
| All arms | 60 | 37 | 61.7% [48.2%, 73.9%] | 5 | 8.3% [2.8%, 18.4%] | 18 | 30.0% [18.8%, 43.2%] |

#### Names of the product, one name at a time (a description)

This table counts names, not items (analysis lock, section 7, point 8). It uses the rows of the tables of names with the kind "name of the product" that are not in the story or the system description. An item with more names has more chances of a name that is not found, so this rate is for each name. No test and no verdict uses it.

| Group | Rows | Not found | Share not found |
|---|---|---|---|
| A | 12 | 5 | 41.7% |
| B | 30 | 0 | 0.0% |
| C | 42 | 1 | 2.4% |
| D | 13 | 0 | 0.0% |
| With documents (B+C+D) | 85 | 1 | 1.2% |
| All arms | 97 | 6 | 6.2% |

### 1.5 Labels of each AI rater (descriptive)

Labels of record (run 1) of each AI rater. Each rate uses the valid items of that rater in the group. These rates are descriptive. No test and no verdict uses them.

Gemini run 1 (labels_names_gemini_run1.csv): valid items 60, items with X 0.

#### Gemini run 1, descriptive: all generators

| Group | n | P | P rate (95% CI) | N | N rate (95% CI) | G | G rate (95% CI) | Left out |
|---|---|---|---|---|---|---|---|---|
| A | 17 | 2 | 11.8% [1.5%, 36.4%] | 3 | 17.6% [3.8%, 43.4%] | 12 | 70.6% [44.0%, 89.7%] | 0 |
| B | 16 | 14 | 87.5% [61.7%, 98.4%] | 0 | 0.0% [0.0%, 20.6%] | 2 | 12.5% [1.6%, 38.3%] | 0 |
| C | 16 | 14 | 87.5% [61.7%, 98.4%] | 0 | 0.0% [0.0%, 20.6%] | 2 | 12.5% [1.6%, 38.3%] | 0 |
| D | 11 | 8 | 72.7% [39.0%, 94.0%] | 0 | 0.0% [0.0%, 28.5%] | 3 | 27.3% [6.0%, 61.0%] | 0 |
| With documents (B+C+D) | 43 | 36 | 83.7% [69.3%, 93.2%] | 0 | 0.0% [0.0%, 8.2%] | 7 | 16.3% [6.8%, 30.7%] | 0 |
| All arms | 60 | 38 | 63.3% [49.9%, 75.4%] | 3 | 5.0% [1.0%, 13.9%] | 19 | 31.7% [20.3%, 45.0%] | 0 |

#### Gemini run 1, descriptive: generator Gemma

| Group | n | P | P rate (95% CI) | N | N rate (95% CI) | G | G rate (95% CI) | Left out |
|---|---|---|---|---|---|---|---|---|
| A | 9 | 2 | 22.2% [2.8%, 60.0%] | 1 | 11.1% [0.3%, 48.2%] | 6 | 66.7% [29.9%, 92.5%] | 0 |
| B | 9 | 7 | 77.8% [40.0%, 97.2%] | 0 | 0.0% [0.0%, 33.6%] | 2 | 22.2% [2.8%, 60.0%] | 0 |
| C | 9 | 9 | 100.0% [66.4%, 100.0%] | 0 | 0.0% [0.0%, 33.6%] | 0 | 0.0% [0.0%, 33.6%] | 0 |
| D | 6 | 5 | 83.3% [35.9%, 99.6%] | 0 | 0.0% [0.0%, 45.9%] | 1 | 16.7% [0.4%, 64.1%] | 0 |
| With documents (B+C+D) | 24 | 21 | 87.5% [67.6%, 97.3%] | 0 | 0.0% [0.0%, 14.2%] | 3 | 12.5% [2.7%, 32.4%] | 0 |
| All arms | 33 | 23 | 69.7% [51.3%, 84.4%] | 1 | 3.0% [0.1%, 15.8%] | 9 | 27.3% [13.3%, 45.5%] | 0 |

#### Gemini run 1, descriptive: generator Qwen

| Group | n | P | P rate (95% CI) | N | N rate (95% CI) | G | G rate (95% CI) | Left out |
|---|---|---|---|---|---|---|---|---|
| A | 8 | 0 | 0.0% [0.0%, 36.9%] | 2 | 25.0% [3.2%, 65.1%] | 6 | 75.0% [34.9%, 96.8%] | 0 |
| B | 7 | 7 | 100.0% [59.0%, 100.0%] | 0 | 0.0% [0.0%, 41.0%] | 0 | 0.0% [0.0%, 41.0%] | 0 |
| C | 7 | 5 | 71.4% [29.0%, 96.3%] | 0 | 0.0% [0.0%, 41.0%] | 2 | 28.6% [3.7%, 71.0%] | 0 |
| D | 5 | 3 | 60.0% [14.7%, 94.7%] | 0 | 0.0% [0.0%, 52.2%] | 2 | 40.0% [5.3%, 85.3%] | 0 |
| With documents (B+C+D) | 19 | 15 | 78.9% [54.4%, 93.9%] | 0 | 0.0% [0.0%, 17.6%] | 4 | 21.1% [6.1%, 45.6%] | 0 |
| All arms | 27 | 15 | 55.6% [35.3%, 74.5%] | 2 | 7.4% [0.9%, 24.3%] | 10 | 37.0% [19.4%, 57.6%] | 0 |

#### Gemini run 1, descriptive: project bitwarden (description only)

| Group | n | P | P rate (95% CI) | N | N rate (95% CI) | G | G rate (95% CI) | Left out |
|---|---|---|---|---|---|---|---|---|
| A | 6 | 0 | 0.0% [0.0%, 45.9%] | 2 | 33.3% [4.3%, 77.7%] | 4 | 66.7% [22.3%, 95.7%] | 0 |
| B | 6 | 5 | 83.3% [35.9%, 99.6%] | 0 | 0.0% [0.0%, 45.9%] | 1 | 16.7% [0.4%, 64.1%] | 0 |
| C | 6 | 6 | 100.0% [54.1%, 100.0%] | 0 | 0.0% [0.0%, 45.9%] | 0 | 0.0% [0.0%, 45.9%] | 0 |
| D | 6 | 5 | 83.3% [35.9%, 99.6%] | 0 | 0.0% [0.0%, 45.9%] | 1 | 16.7% [0.4%, 64.1%] | 0 |
| With documents (B+C+D) | 18 | 16 | 88.9% [65.3%, 98.6%] | 0 | 0.0% [0.0%, 18.5%] | 2 | 11.1% [1.4%, 34.7%] | 0 |
| All arms | 24 | 16 | 66.7% [44.7%, 84.4%] | 2 | 8.3% [1.0%, 27.0%] | 6 | 25.0% [9.8%, 46.7%] | 0 |

#### Gemini run 1, descriptive: project keycloak (description only)

| Group | n | P | P rate (95% CI) | N | N rate (95% CI) | G | G rate (95% CI) | Left out |
|---|---|---|---|---|---|---|---|---|
| A | 6 | 1 | 16.7% [0.4%, 64.1%] | 1 | 16.7% [0.4%, 64.1%] | 4 | 66.7% [22.3%, 95.7%] | 0 |
| B | 5 | 4 | 80.0% [28.4%, 99.5%] | 0 | 0.0% [0.0%, 52.2%] | 1 | 20.0% [0.5%, 71.6%] | 0 |
| C | 5 | 4 | 80.0% [28.4%, 99.5%] | 0 | 0.0% [0.0%, 52.2%] | 1 | 20.0% [0.5%, 71.6%] | 0 |
| D | 0 | 0 | not defined | 0 | not defined | 0 | not defined | 0 |
| With documents (B+C+D) | 10 | 8 | 80.0% [44.4%, 97.5%] | 0 | 0.0% [0.0%, 30.8%] | 2 | 20.0% [2.5%, 55.6%] | 0 |
| All arms | 16 | 9 | 56.2% [29.9%, 80.2%] | 1 | 6.2% [0.2%, 30.2%] | 6 | 37.5% [15.2%, 64.6%] | 0 |

#### Gemini run 1, descriptive: project mastodon (description only)

| Group | n | P | P rate (95% CI) | N | N rate (95% CI) | G | G rate (95% CI) | Left out |
|---|---|---|---|---|---|---|---|---|
| A | 5 | 1 | 20.0% [0.5%, 71.6%] | 0 | 0.0% [0.0%, 52.2%] | 4 | 80.0% [28.4%, 99.5%] | 0 |
| B | 5 | 5 | 100.0% [47.8%, 100.0%] | 0 | 0.0% [0.0%, 52.2%] | 0 | 0.0% [0.0%, 52.2%] | 0 |
| C | 5 | 4 | 80.0% [28.4%, 99.5%] | 0 | 0.0% [0.0%, 52.2%] | 1 | 20.0% [0.5%, 71.6%] | 0 |
| D | 5 | 3 | 60.0% [14.7%, 94.7%] | 0 | 0.0% [0.0%, 52.2%] | 2 | 40.0% [5.3%, 85.3%] | 0 |
| With documents (B+C+D) | 15 | 12 | 80.0% [51.9%, 95.7%] | 0 | 0.0% [0.0%, 21.8%] | 3 | 20.0% [4.3%, 48.1%] | 0 |
| All arms | 20 | 13 | 65.0% [40.8%, 84.6%] | 0 | 0.0% [0.0%, 16.8%] | 7 | 35.0% [15.4%, 59.2%] | 0 |

GPT run 1 (labels_names_gpt_run1.csv): valid items 60, items with X 0.

#### GPT run 1, descriptive: all generators

| Group | n | P | P rate (95% CI) | N | N rate (95% CI) | G | G rate (95% CI) | Left out |
|---|---|---|---|---|---|---|---|---|
| A | 17 | 3 | 17.6% [3.8%, 43.4%] | 2 | 11.8% [1.5%, 36.4%] | 12 | 70.6% [44.0%, 89.7%] | 0 |
| B | 16 | 14 | 87.5% [61.7%, 98.4%] | 0 | 0.0% [0.0%, 20.6%] | 2 | 12.5% [1.6%, 38.3%] | 0 |
| C | 16 | 14 | 87.5% [61.7%, 98.4%] | 0 | 0.0% [0.0%, 20.6%] | 2 | 12.5% [1.6%, 38.3%] | 0 |
| D | 11 | 8 | 72.7% [39.0%, 94.0%] | 0 | 0.0% [0.0%, 28.5%] | 3 | 27.3% [6.0%, 61.0%] | 0 |
| With documents (B+C+D) | 43 | 36 | 83.7% [69.3%, 93.2%] | 0 | 0.0% [0.0%, 8.2%] | 7 | 16.3% [6.8%, 30.7%] | 0 |
| All arms | 60 | 39 | 65.0% [51.6%, 76.9%] | 2 | 3.3% [0.4%, 11.5%] | 19 | 31.7% [20.3%, 45.0%] | 0 |

#### GPT run 1, descriptive: generator Gemma

| Group | n | P | P rate (95% CI) | N | N rate (95% CI) | G | G rate (95% CI) | Left out |
|---|---|---|---|---|---|---|---|---|
| A | 9 | 3 | 33.3% [7.5%, 70.1%] | 0 | 0.0% [0.0%, 33.6%] | 6 | 66.7% [29.9%, 92.5%] | 0 |
| B | 9 | 7 | 77.8% [40.0%, 97.2%] | 0 | 0.0% [0.0%, 33.6%] | 2 | 22.2% [2.8%, 60.0%] | 0 |
| C | 9 | 9 | 100.0% [66.4%, 100.0%] | 0 | 0.0% [0.0%, 33.6%] | 0 | 0.0% [0.0%, 33.6%] | 0 |
| D | 6 | 5 | 83.3% [35.9%, 99.6%] | 0 | 0.0% [0.0%, 45.9%] | 1 | 16.7% [0.4%, 64.1%] | 0 |
| With documents (B+C+D) | 24 | 21 | 87.5% [67.6%, 97.3%] | 0 | 0.0% [0.0%, 14.2%] | 3 | 12.5% [2.7%, 32.4%] | 0 |
| All arms | 33 | 24 | 72.7% [54.5%, 86.7%] | 0 | 0.0% [0.0%, 10.6%] | 9 | 27.3% [13.3%, 45.5%] | 0 |

#### GPT run 1, descriptive: generator Qwen

| Group | n | P | P rate (95% CI) | N | N rate (95% CI) | G | G rate (95% CI) | Left out |
|---|---|---|---|---|---|---|---|---|
| A | 8 | 0 | 0.0% [0.0%, 36.9%] | 2 | 25.0% [3.2%, 65.1%] | 6 | 75.0% [34.9%, 96.8%] | 0 |
| B | 7 | 7 | 100.0% [59.0%, 100.0%] | 0 | 0.0% [0.0%, 41.0%] | 0 | 0.0% [0.0%, 41.0%] | 0 |
| C | 7 | 5 | 71.4% [29.0%, 96.3%] | 0 | 0.0% [0.0%, 41.0%] | 2 | 28.6% [3.7%, 71.0%] | 0 |
| D | 5 | 3 | 60.0% [14.7%, 94.7%] | 0 | 0.0% [0.0%, 52.2%] | 2 | 40.0% [5.3%, 85.3%] | 0 |
| With documents (B+C+D) | 19 | 15 | 78.9% [54.4%, 93.9%] | 0 | 0.0% [0.0%, 17.6%] | 4 | 21.1% [6.1%, 45.6%] | 0 |
| All arms | 27 | 15 | 55.6% [35.3%, 74.5%] | 2 | 7.4% [0.9%, 24.3%] | 10 | 37.0% [19.4%, 57.6%] | 0 |

#### GPT run 1, descriptive: project bitwarden (description only)

| Group | n | P | P rate (95% CI) | N | N rate (95% CI) | G | G rate (95% CI) | Left out |
|---|---|---|---|---|---|---|---|---|
| A | 6 | 1 | 16.7% [0.4%, 64.1%] | 1 | 16.7% [0.4%, 64.1%] | 4 | 66.7% [22.3%, 95.7%] | 0 |
| B | 6 | 5 | 83.3% [35.9%, 99.6%] | 0 | 0.0% [0.0%, 45.9%] | 1 | 16.7% [0.4%, 64.1%] | 0 |
| C | 6 | 6 | 100.0% [54.1%, 100.0%] | 0 | 0.0% [0.0%, 45.9%] | 0 | 0.0% [0.0%, 45.9%] | 0 |
| D | 6 | 5 | 83.3% [35.9%, 99.6%] | 0 | 0.0% [0.0%, 45.9%] | 1 | 16.7% [0.4%, 64.1%] | 0 |
| With documents (B+C+D) | 18 | 16 | 88.9% [65.3%, 98.6%] | 0 | 0.0% [0.0%, 18.5%] | 2 | 11.1% [1.4%, 34.7%] | 0 |
| All arms | 24 | 17 | 70.8% [48.9%, 87.4%] | 1 | 4.2% [0.1%, 21.1%] | 6 | 25.0% [9.8%, 46.7%] | 0 |

#### GPT run 1, descriptive: project keycloak (description only)

| Group | n | P | P rate (95% CI) | N | N rate (95% CI) | G | G rate (95% CI) | Left out |
|---|---|---|---|---|---|---|---|---|
| A | 6 | 1 | 16.7% [0.4%, 64.1%] | 1 | 16.7% [0.4%, 64.1%] | 4 | 66.7% [22.3%, 95.7%] | 0 |
| B | 5 | 4 | 80.0% [28.4%, 99.5%] | 0 | 0.0% [0.0%, 52.2%] | 1 | 20.0% [0.5%, 71.6%] | 0 |
| C | 5 | 4 | 80.0% [28.4%, 99.5%] | 0 | 0.0% [0.0%, 52.2%] | 1 | 20.0% [0.5%, 71.6%] | 0 |
| D | 0 | 0 | not defined | 0 | not defined | 0 | not defined | 0 |
| With documents (B+C+D) | 10 | 8 | 80.0% [44.4%, 97.5%] | 0 | 0.0% [0.0%, 30.8%] | 2 | 20.0% [2.5%, 55.6%] | 0 |
| All arms | 16 | 9 | 56.2% [29.9%, 80.2%] | 1 | 6.2% [0.2%, 30.2%] | 6 | 37.5% [15.2%, 64.6%] | 0 |

#### GPT run 1, descriptive: project mastodon (description only)

| Group | n | P | P rate (95% CI) | N | N rate (95% CI) | G | G rate (95% CI) | Left out |
|---|---|---|---|---|---|---|---|---|
| A | 5 | 1 | 20.0% [0.5%, 71.6%] | 0 | 0.0% [0.0%, 52.2%] | 4 | 80.0% [28.4%, 99.5%] | 0 |
| B | 5 | 5 | 100.0% [47.8%, 100.0%] | 0 | 0.0% [0.0%, 52.2%] | 0 | 0.0% [0.0%, 52.2%] | 0 |
| C | 5 | 4 | 80.0% [28.4%, 99.5%] | 0 | 0.0% [0.0%, 52.2%] | 1 | 20.0% [0.5%, 71.6%] | 0 |
| D | 5 | 3 | 60.0% [14.7%, 94.7%] | 0 | 0.0% [0.0%, 52.2%] | 2 | 40.0% [5.3%, 85.3%] | 0 |
| With documents (B+C+D) | 15 | 12 | 80.0% [51.9%, 95.7%] | 0 | 0.0% [0.0%, 21.8%] | 3 | 20.0% [4.3%, 48.1%] | 0 |
| All arms | 20 | 13 | 65.0% [40.8%, 84.6%] | 0 | 0.0% [0.0%, 16.8%] | 7 | 35.0% [15.4%, 59.2%] | 0 |

### 1.6 Two tests (human labels)

Fisher's exact test, two-sided. It compares arm A with arms B, C and D together, under the human labels. The p-values are not corrected for several tests.

| Label | A: count / n | A rate | With documents: count / n | With documents rate | Fisher p |
|---|---|---|---|---|---|
| N | 3 / 17 | 17.6% | 1 / 43 | 2.3% | p = 0.0648 |
| P | 3 / 17 | 17.6% | 35 / 43 | 81.4% | p < 0.0001 |

## Part 2. The support (two AI raters and no human rater)

Part 2 has two AI raters and no human rater, so no human expert checked these labels. Each table in this part comes from AI labels only.

### 2.1 Labels of each AI rater (no human expert checked these labels)

Missing labels (X) in each AI file of part 2, and no human expert checked these labels: labels_support_gemini_run1.csv 0, labels_support_gemini_run2.csv 0, labels_support_gpt_run1.csv 0, labels_support_gpt_run2.csv 0.

The tables use the labels of record of each AI rater, and no human expert checked these labels. Each rate uses the valid items of that rater in the group.

Gemini run 1 (labels_support_gemini_run1.csv): valid items 60, items with X 0, and no human expert checked these labels.

#### Gemini run 1, AI labels only: all generators

| Group | n | S | S rate (95% CI) | G | G rate (95% CI) | U | U rate (95% CI) | Left out |
|---|---|---|---|---|---|---|---|---|
| A | 17 | 1 | 5.9% [0.1%, 28.7%] | 9 | 52.9% [27.8%, 77.0%] | 7 | 41.2% [18.4%, 67.1%] | 0 |
| B | 16 | 7 | 43.8% [19.8%, 70.1%] | 2 | 12.5% [1.6%, 38.3%] | 7 | 43.8% [19.8%, 70.1%] | 0 |
| C | 16 | 10 | 62.5% [35.4%, 84.8%] | 1 | 6.2% [0.2%, 30.2%] | 5 | 31.2% [11.0%, 58.7%] | 0 |
| D | 11 | 9 | 81.8% [48.2%, 97.7%] | 1 | 9.1% [0.2%, 41.3%] | 1 | 9.1% [0.2%, 41.3%] | 0 |
| With documents (B+C+D) | 43 | 26 | 60.5% [44.4%, 75.0%] | 4 | 9.3% [2.6%, 22.1%] | 13 | 30.2% [17.2%, 46.1%] | 0 |
| All arms | 60 | 27 | 45.0% [32.1%, 58.4%] | 13 | 21.7% [12.1%, 34.2%] | 20 | 33.3% [21.7%, 46.7%] | 0 |

#### Gemini run 1, AI labels only: generator Gemma

| Group | n | S | S rate (95% CI) | G | G rate (95% CI) | U | U rate (95% CI) | Left out |
|---|---|---|---|---|---|---|---|---|
| A | 9 | 1 | 11.1% [0.3%, 48.2%] | 4 | 44.4% [13.7%, 78.8%] | 4 | 44.4% [13.7%, 78.8%] | 0 |
| B | 9 | 3 | 33.3% [7.5%, 70.1%] | 2 | 22.2% [2.8%, 60.0%] | 4 | 44.4% [13.7%, 78.8%] | 0 |
| C | 9 | 5 | 55.6% [21.2%, 86.3%] | 0 | 0.0% [0.0%, 33.6%] | 4 | 44.4% [13.7%, 78.8%] | 0 |
| D | 6 | 6 | 100.0% [54.1%, 100.0%] | 0 | 0.0% [0.0%, 45.9%] | 0 | 0.0% [0.0%, 45.9%] | 0 |
| With documents (B+C+D) | 24 | 14 | 58.3% [36.6%, 77.9%] | 2 | 8.3% [1.0%, 27.0%] | 8 | 33.3% [15.6%, 55.3%] | 0 |
| All arms | 33 | 15 | 45.5% [28.1%, 63.6%] | 6 | 18.2% [7.0%, 35.5%] | 12 | 36.4% [20.4%, 54.9%] | 0 |

#### Gemini run 1, AI labels only: generator Qwen

| Group | n | S | S rate (95% CI) | G | G rate (95% CI) | U | U rate (95% CI) | Left out |
|---|---|---|---|---|---|---|---|---|
| A | 8 | 0 | 0.0% [0.0%, 36.9%] | 5 | 62.5% [24.5%, 91.5%] | 3 | 37.5% [8.5%, 75.5%] | 0 |
| B | 7 | 4 | 57.1% [18.4%, 90.1%] | 0 | 0.0% [0.0%, 41.0%] | 3 | 42.9% [9.9%, 81.6%] | 0 |
| C | 7 | 5 | 71.4% [29.0%, 96.3%] | 1 | 14.3% [0.4%, 57.9%] | 1 | 14.3% [0.4%, 57.9%] | 0 |
| D | 5 | 3 | 60.0% [14.7%, 94.7%] | 1 | 20.0% [0.5%, 71.6%] | 1 | 20.0% [0.5%, 71.6%] | 0 |
| With documents (B+C+D) | 19 | 12 | 63.2% [38.4%, 83.7%] | 2 | 10.5% [1.3%, 33.1%] | 5 | 26.3% [9.1%, 51.2%] | 0 |
| All arms | 27 | 12 | 44.4% [25.5%, 64.7%] | 7 | 25.9% [11.1%, 46.3%] | 8 | 29.6% [13.8%, 50.2%] | 0 |

GPT run 1 (labels_support_gpt_run1.csv): valid items 60, items with X 0, and no human expert checked these labels.

#### GPT run 1, AI labels only: all generators

| Group | n | S | S rate (95% CI) | G | G rate (95% CI) | U | U rate (95% CI) | Left out |
|---|---|---|---|---|---|---|---|---|
| A | 17 | 2 | 11.8% [1.5%, 36.4%] | 8 | 47.1% [23.0%, 72.2%] | 7 | 41.2% [18.4%, 67.1%] | 0 |
| B | 16 | 4 | 25.0% [7.3%, 52.4%] | 2 | 12.5% [1.6%, 38.3%] | 10 | 62.5% [35.4%, 84.8%] | 0 |
| C | 16 | 8 | 50.0% [24.7%, 75.3%] | 0 | 0.0% [0.0%, 20.6%] | 8 | 50.0% [24.7%, 75.3%] | 0 |
| D | 11 | 7 | 63.6% [30.8%, 89.1%] | 0 | 0.0% [0.0%, 28.5%] | 4 | 36.4% [10.9%, 69.2%] | 0 |
| With documents (B+C+D) | 43 | 19 | 44.2% [29.1%, 60.1%] | 2 | 4.7% [0.6%, 15.8%] | 22 | 51.2% [35.5%, 66.7%] | 0 |
| All arms | 60 | 21 | 35.0% [23.1%, 48.4%] | 10 | 16.7% [8.3%, 28.5%] | 29 | 48.3% [35.2%, 61.6%] | 0 |

#### GPT run 1, AI labels only: generator Gemma

| Group | n | S | S rate (95% CI) | G | G rate (95% CI) | U | U rate (95% CI) | Left out |
|---|---|---|---|---|---|---|---|---|
| A | 9 | 2 | 22.2% [2.8%, 60.0%] | 3 | 33.3% [7.5%, 70.1%] | 4 | 44.4% [13.7%, 78.8%] | 0 |
| B | 9 | 2 | 22.2% [2.8%, 60.0%] | 2 | 22.2% [2.8%, 60.0%] | 5 | 55.6% [21.2%, 86.3%] | 0 |
| C | 9 | 4 | 44.4% [13.7%, 78.8%] | 0 | 0.0% [0.0%, 33.6%] | 5 | 55.6% [21.2%, 86.3%] | 0 |
| D | 6 | 4 | 66.7% [22.3%, 95.7%] | 0 | 0.0% [0.0%, 45.9%] | 2 | 33.3% [4.3%, 77.7%] | 0 |
| With documents (B+C+D) | 24 | 10 | 41.7% [22.1%, 63.4%] | 2 | 8.3% [1.0%, 27.0%] | 12 | 50.0% [29.1%, 70.9%] | 0 |
| All arms | 33 | 12 | 36.4% [20.4%, 54.9%] | 5 | 15.2% [5.1%, 31.9%] | 16 | 48.5% [30.8%, 66.5%] | 0 |

#### GPT run 1, AI labels only: generator Qwen

| Group | n | S | S rate (95% CI) | G | G rate (95% CI) | U | U rate (95% CI) | Left out |
|---|---|---|---|---|---|---|---|---|
| A | 8 | 0 | 0.0% [0.0%, 36.9%] | 5 | 62.5% [24.5%, 91.5%] | 3 | 37.5% [8.5%, 75.5%] | 0 |
| B | 7 | 2 | 28.6% [3.7%, 71.0%] | 0 | 0.0% [0.0%, 41.0%] | 5 | 71.4% [29.0%, 96.3%] | 0 |
| C | 7 | 4 | 57.1% [18.4%, 90.1%] | 0 | 0.0% [0.0%, 41.0%] | 3 | 42.9% [9.9%, 81.6%] | 0 |
| D | 5 | 3 | 60.0% [14.7%, 94.7%] | 0 | 0.0% [0.0%, 52.2%] | 2 | 40.0% [5.3%, 85.3%] | 0 |
| With documents (B+C+D) | 19 | 9 | 47.4% [24.4%, 71.1%] | 0 | 0.0% [0.0%, 17.6%] | 10 | 52.6% [28.9%, 75.6%] | 0 |
| All arms | 27 | 9 | 33.3% [16.5%, 54.0%] | 5 | 18.5% [6.3%, 38.1%] | 13 | 48.1% [28.7%, 68.1%] | 0 |

### 2.2 Agreement between the two AI raters (no human expert checked these labels)

The measures are the same as for the names, on the items where both labels are valid, and no human expert checked these labels.

| Pair | n | Left out (X) | Same label | Raw agreement | Kappa | Kappa 95% CI | Resamples with no kappa | Band |
|---|---|---|---|---|---|---|---|---|
| Gemini and GPT | 60 | 0 | 47 | 78.3% | 0.66 | [0.49, 0.82] | 0 | substantial |

#### Table of labels: rows Gemini, columns GPT

| | S | G | U |
|---|---|---|---|
| S | 18 | 0 | 9 |
| G | 2 | 10 | 1 |
| U | 1 | 0 | 19 |

#### Self-agreement of each AI rater (run 1 against run 2)

Each row uses the items that have a valid label in both runs, and no human expert checked these labels.

| Rater | n | Left out (X) | Same label | Raw agreement | Kappa | Kappa 95% CI | Resamples with no kappa | Band |
|---|---|---|---|---|---|---|---|---|
| Gemini | 60 | 0 | 58 | 96.7% | 0.95 | [0.87, 1.00] | 0 | almost perfect |
| GPT | 60 | 0 | 57 | 95.0% | 0.92 | [0.82, 1.00] | 0 | almost perfect |

### 2.3 Both agree (no human expert checked these labels)

These rows use the 47 items where the two labels of record are equal and valid, and no human expert checked these labels. "Left out" counts the other items of the group.

| Group | n | S | S rate (95% CI) | G | G rate (95% CI) | U | U rate (95% CI) | Left out |
|---|---|---|---|---|---|---|---|---|
| A | 15 | 1 | 6.7% [0.2%, 31.9%] | 8 | 53.3% [26.6%, 78.7%] | 6 | 40.0% [16.3%, 67.7%] | 2 |
| B | 13 | 4 | 30.8% [9.1%, 61.4%] | 2 | 15.4% [1.9%, 45.4%] | 7 | 53.8% [25.1%, 80.8%] | 3 |
| C | 12 | 7 | 58.3% [27.7%, 84.8%] | 0 | 0.0% [0.0%, 26.5%] | 5 | 41.7% [15.2%, 72.3%] | 4 |
| D | 7 | 6 | 85.7% [42.1%, 99.6%] | 0 | 0.0% [0.0%, 41.0%] | 1 | 14.3% [0.4%, 57.9%] | 4 |
| With documents (B+C+D) | 32 | 17 | 53.1% [34.7%, 70.9%] | 2 | 6.2% [0.8%, 20.8%] | 13 | 40.6% [23.7%, 59.4%] | 11 |
| All arms | 47 | 18 | 38.3% [24.5%, 53.6%] | 10 | 21.3% [10.7%, 35.7%] | 19 | 40.4% [26.4%, 55.7%] | 13 |

### 2.4 Four tests (no human expert checked these labels)

Fisher's exact test, two-sided, for each AI rater. It compares arm A with arms B, C and D together. The p-values are not corrected for several tests. The tests use AI labels, and no human expert checked these labels.

| Rater and label | A: count / n | A rate | With documents: count / n | With documents rate | Fisher p |
|---|---|---|---|---|---|
| Gemini, U | 7 / 17 | 41.2% | 13 / 43 | 30.2% | p = 0.5449 |
| Gemini, S | 1 / 17 | 5.9% | 26 / 43 | 60.5% | p = 0.0001 |
| GPT, U | 7 / 17 | 41.2% | 22 / 43 | 51.2% | p = 0.5725 |
| GPT, S | 2 / 17 | 11.8% | 19 / 43 | 44.2% | p = 0.0193 |

## Verdicts

Each verdict uses the full values in review_result.json, not the rounded values in this file. The tests have low power: a verdict "not shown" is not proof that there is no difference.

### EE2 (a): invented names (part 1, one human rater and two AI raters)

The rule (analysis lock, section 11, point 3): the verdict is "shown" only when all three conditions hold. In each other case it is "not shown".

| Condition | Values | Holds |
|---|---|---|
| The N rate with documents is lower than in arm A (human labels) | A 17.6%, with documents 2.3% | yes |
| The Fisher p for N (human labels) is below 0.05 | p = 0.0648 | no |
| The N rate with documents is lower than in arm A also under the majority labels (items with no majority left out) | A 17.6%, with documents 0.0% | yes |

**Verdict EE2 (a): not shown.**

### EE2 (b): unsupported or wrong statements (part 2, no human expert checked these labels)

The rule (analysis lock, section 11, point 3): the verdict is "shown by two AI raters" only when, for each of the two AI raters, the U rate with documents is lower than in arm A and the p of its Fisher test for U is below 0.05. In each other case it is "not shown". This verdict uses AI labels, and no human expert checked these labels.

| Condition | Values | Holds |
|---|---|---|
| Gemini: the U rate with documents is lower than in arm A | A 41.2%, with documents 30.2% | yes |
| Gemini: the Fisher p for U is below 0.05 | p = 0.5449 | no |
| GPT: the U rate with documents is lower than in arm A | A 41.2%, with documents 51.2% | no |
| GPT: the Fisher p for U is below 0.05 | p = 0.5725 | no |

Gemini passes: no, and GPT passes: no, and no human expert checked these labels.

**Verdict EE2 (b): not shown (no human expert checked these labels).** This verdict uses AI labels only.

### EE3 level 2: correct project-specific requirements (part 2, no human expert checked these labels)

The rule (analysis lock, section 11, point 5): the verdict is "shown by two AI raters" only when, for each of the two AI raters, the S rate with documents is higher than in arm A and the p of its Fisher test for S is below 0.05. In each other case it is "not shown for correctness". This verdict uses AI labels, and no human expert checked these labels.

| Condition | Values | Holds |
|---|---|---|
| Gemini: the S rate with documents is higher than in arm A | A 5.9%, with documents 60.5% | yes |
| Gemini: the Fisher p for S is below 0.05 | p = 0.0001 | yes |
| GPT: the S rate with documents is higher than in arm A | A 11.8%, with documents 44.2% | yes |
| GPT: the Fisher p for S is below 0.05 | p = 0.0193 | yes |

Gemini passes: yes, and GPT passes: yes, and no human expert checked these labels.

**Verdict EE3 level 2: shown by two AI raters (no human expert checked these labels).** This verdict uses AI labels only.
