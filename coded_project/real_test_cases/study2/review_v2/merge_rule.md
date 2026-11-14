# Merge rule and scoring steps for the blinded review

This page is for the author. It has no results. The rules are fixed before any label exists.

Words used here:
- S means "specific and supported". G means "generic and correct". U means "unsupported or wrong".
- X means "missing". An artificial intelligence (AI) rater gave no valid label (S, G or U) for the item. X is never a label (analysis lock 7.4).
- A, B, C and D are the four study arms. A has no documents. B has retrieved passages. C has the passages and a list of extracted tokens. D has the whole documentation corpus.
- CI means confidence interval. SHA-256 is a hash of a file. If one byte of the file changes, the hash changes.
- CSV means comma-separated values. UTF-8 is a standard text encoding. UTC is Coordinated Universal Time. JSON (JavaScript Object Notation) is a text format for data.

## 1. The rule in plain words

a. There are three raters: you (the human) and two AI raters, Gemini and GPT. Each AI rater runs two times. You have one file. The files are:
   - labels_george.csv
   - labels_gemini_run1.csv and labels_gemini_run2.csv
   - labels_gpt_run1.csv and labels_gpt_run2.csv

   Each file has the columns item,label,note. It has 60 rows, R01 to R60. Each label is one capital letter, with no space before or after it. Your file holds only S, G or U. An AI file holds S, G, U or X. The tool refuses X in your file.

b. Missing AI labels (X). When an AI answer gives no valid label for an item, write X for that item in the AI file. Do not run the AI rater again to get a label. The tool counts the X labels of each AI file and writes the counts into the result. An item with X for a rater is left out of each statistic that uses that rater:
   - A pair of raters uses only the items where both raters have a valid label.
   - Self-agreement (run 1 against run 2) uses only the items that are valid in both runs.
   - Fleiss' kappa uses only the items with three valid labels of record.
   - The AI rater tables (point h) use only the valid items of that rater.

   Your labels have no X. So the primary result and the two tests always use all 60 items.

c. Locking. A lock saves the SHA-256 of a file and the time. After a lock, the file must not change. You lock your file before any AI rater runs. You also commit the locked file and locks.json to git (analysis lock 7.3: "commit plus SHA-256"). You lock all five files before the key is opened. The key is opened one time.

d. For each AI rater, run 1 is the label of record. Run 2 is used only to measure how much that rater agrees with itself.

e. Primary result. The tool counts S, G and U for each arm, using your labels only. Each proportion has an exact Clopper-Pearson 95% CI. It does the same for arms B, C and D together ("with documents") against arm A. It repeats this for the items of each generator model, and for each project (as a description).

f. Agreement. Kappa is agreement with the agreement by chance removed. The tool compares the labels of record of each pair of raters: you and Gemini, you and GPT, Gemini and GPT. For each pair it gives the number of items used, the number left out for X, the raw agreement, Cohen's kappa (no weights), a bootstrap 95% CI for kappa (10,000 resamples, seed 20261114) with the number of resamples that have no kappa, the Landis and Koch band, and a 3 by 3 table of labels. It gives Fleiss' kappa for the three raters. For each AI rater it gives the same values for run 1 against run 2 (analysis lock 7.6). Point b says which items each value uses.

g. Majority label. For each item, take the three labels of record. Leave out each X. If at least 2 raters give the same valid label, that label is the majority label. In each other case the item has "no majority": it is counted, and left out of the majority rows. Examples:
   - You S, Gemini X, GPT S: the majority label is S.
   - You S, Gemini X, GPT G: no majority.
   - You S, Gemini X, GPT X: no majority.
   - You S, Gemini G, GPT U: no majority.

   These rows are a sensitivity check. No label changes after the lock.

h. AI rater tables (descriptive). For each AI rater, the tool counts S, G and U in its labels of record (run 1), with the same groups as the primary result: each arm, "with documents" and all arms. Each rate uses the valid items of that rater, and has an exact Clopper-Pearson 95% CI. A column shows the items with X in each group. These tables are descriptive. No test and no verdict uses them.

i. Two descriptive tests. Fisher's exact test (two-sided) compares arm A with arms B, C and D together, using your labels. One test is for the U rate. One test is for the S rate. The p-value is the probability of a difference this large or larger when the arms do not differ. The p-values are descriptive.

j. Verdict for research question EE2 (hallucination). The verdict is "shown" only when all three conditions are true:
   1. The U rate (your labels) is lower with documents than without.
   2. The p-value of the U test (point i) is below 0.05.
   3. The U rate under the majority labels is also lower with documents.

   In each other case, the verdict is "not shown".

k. Verdict for research question EE3, level 2 (correct project-specific requirements, analysis lock 11.5). It is the rule of point j with the S rate: the S rate (your labels) is higher with documents, the p-value of the S test is below 0.05, and the S rate under the majority labels is also higher with documents. In each other case, the verdict is "not shown for correctness".

All statistics come from thesis/numbers/stats.py. The tool does not use another library for a reported value.

## 2. Order of the steps on the day

1. Label the sheet in labels_george.csv. Read labelling_rules.md first. Save the file as CSV (UTF-8) with the columns item,label,note. Put a note that has a comma inside double quotes.
2. Lock your file (command 2 below). Check with `status`. Then commit your file and locks.json (command 6 below). Do this before any AI rater runs.
3. Run the AI raters. Gemini: two runs. GPT: two runs. Save the four files in the same folder, with the exact names above. Write X for each item with no valid label (point 1 b). Do not change any other label.
4. Lock the four AI files (command 3 below). The tool refuses an AI file if your file is not locked. If the tool refuses an AI file for a fault in the file, do not edit the file. Stop and ask for help. Then commit the four AI files and locks.json (command 7 below).
5. Run `status`. All five files must show "locked (hash check ok)".
6. Run `score` (command 5 below). This opens the key. It does this one time.

## 3. The commands

Run all commands from the folder "/Users/georgeg/Documents/Uni Docs/Thesis". Short name for the Python program: PY.

```
PY="coded_project/secreqgen/.venv/bin/python"
S="coded_project/secreqgen/scripts/score_study2_review.py"
```

1. Test the tools on invented data (no real file is touched):
   `"$PY" "$S" self-test`
2. Lock your file:
   `"$PY" "$S" lock labels_george.csv`
3. Lock each AI file (one command for each file):
   `"$PY" "$S" lock labels_gemini_run1.csv`
   `"$PY" "$S" lock labels_gemini_run2.csv`
   `"$PY" "$S" lock labels_gpt_run1.csv`
   `"$PY" "$S" lock labels_gpt_run2.csv`
4. Check the state of the five files at any time:
   `"$PY" "$S" status`
5. Score (opens the key one time):
   `"$PY" "$S" score`
6. Commit your locked file (only these two files; never add the folder key_do_not_open):
   `git add coded_project/real_test_cases/study2/review_v2/labels_george.csv coded_project/real_test_cases/study2/review_v2/locks.json`
   `git commit -m "Study 2 review: lock human labels"`
7. Commit the four locked AI files (only these five files):
   `git add coded_project/real_test_cases/study2/review_v2/labels_gemini_run1.csv coded_project/real_test_cases/study2/review_v2/labels_gemini_run2.csv coded_project/real_test_cases/study2/review_v2/labels_gpt_run1.csv coded_project/real_test_cases/study2/review_v2/labels_gpt_run2.csv coded_project/real_test_cases/study2/review_v2/locks.json`
   `git commit -m "Study 2 review: lock AI labels"`

What the commands print:
- `lock` prints the file name, the SHA-256 and the time. It never prints a count of labels. If the file has a fault, it says which item or line is wrong, and it locks nothing. A file that is locked cannot be locked again. If you try, the tool says "already locked" and changes nothing.
- `status` prints one line for each of the five files: missing, present and not locked, locked (hash check ok), or CHANGED AFTER LOCK.
- `score` prints only "written:" and two file paths. It refuses to run when a file is missing, not locked, or changed, when locks.json shows an AI file locked before your file, when sheet.json is not the file that manifest.json records, or when manifest.json still holds a hash of the key (the old layout). In these cases the key stays closed.
- Where the hash of the key is. The visible manifest.json has no hash of the key. The builder writes the SHA-256 of the key into key_do_not_open/manifest_private.json (field review_key_sha256). `score` reads that file only after all other checks pass and after it records the opening in locks.json. Then it checks the key against that hash and stops if they differ. If manifest_private.json is missing, `score` stops with an error. The opening stays on record, and nothing is scored.

If a result file already exists, or locks.json already shows an opening of the key, `score` stops. The option `--again` is a recorded escape: the tool writes each opening of the key into locks.json, so the thesis can report every opening. Use `score --again` only if you must.

If a file changed after its lock, do not lock it again. Put back the locked version, or ask for help. The hash must match.

## 4. What the output files are

The tool writes two files in the folder "result":
- review_result.json: all values with their counts, for machines.
- review_result.md: the same tables for people. The first line has the date, the SHA-256 of the five label files and the SHA-256 of the key.

Rounding in review_result.md (analysis lock 3.5): rates and CI limits are in percent with one decimal (for example 20.0%). A p-value has four decimals (for example p = 0.0074). Below 0.0001 it shows as "p < 0.0001". Kappa and its CI have two decimals. "not defined" means that the value does not exist. review_result.json keeps the full values, and each verdict uses the full values.

The file locks.json (in the review folder) holds the lock records and the time when the key was opened. Do not edit it.

Tables in review_result.md:

| Table | What it shows |
|---|---|
| Primary result (human labels) | For each group of items: the count, the proportion and the 95% CI of S, G and U. Groups: A, B, C, D, "with documents (B+C+D)" and all arms. One table for all items, one for each generator model, one for each project (description only). |
| Missing labels | The number of X labels in each of the four AI files. |
| Agreement between raters | For each pair of raters of record: number of items used, items left out for X, items with the same label, raw agreement, kappa, bootstrap CI, resamples with no kappa, Landis and Koch band. Then one 3 by 3 table for each pair (rows are the first rater, columns are the second rater). |
| Fleiss' kappa | One value for the three raters, with its band, and the number of items with three valid labels. |
| Self-agreement | For each AI rater, run 1 against run 2: items used, items left out for X, raw agreement, kappa, bootstrap CI, resamples with no kappa, band. |
| Majority label | How many items have a majority and how many have none (and how many of these have an X). The same group tables as the primary result, for the majority label. |
| AI rater tables (descriptive) | For Gemini run 1 and GPT run 1: the count, the rate and the 95% CI of S, G and U for each group, with the X count of each group. No test and no verdict uses them. |
| Descriptive tests | For U and for S: the count and the rate in arm A and with documents, and the Fisher p-value. |
| Verdict for EE2 | The three conditions (yes or no) and the verdict: shown or not shown. |
| Verdict for EE3, level 2 | The three conditions (yes or no) and the verdict: shown or not shown for correctness. |

Landis and Koch bands for kappa: below 0 poor, 0 up to 0.20 slight, above 0.20 up to 0.40 fair, above 0.40 up to 0.60 moderate, above 0.60 up to 0.80 substantial, above 0.80 almost perfect. "Not defined" means kappa cannot be computed (for example, one rater gives the same label to every item).
