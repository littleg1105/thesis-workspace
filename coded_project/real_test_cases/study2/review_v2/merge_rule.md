# How the review is scored (two parts)

This page is for the author. It has no results. The rules are fixed before the first label (analysis lock, sections 7 and 11).

**Words.** AI is artificial intelligence. CSV is comma-separated values. UTF-8 is a standard text encoding. UTC is Coordinated Universal Time. SHA-256 is a hash of a file: if one byte of the file changes, the hash changes. JSON is JavaScript Object Notation, a text format for data. CI is confidence interval. Fisher's exact test checks if two shares of counts (in a table of 2 rows and 2 columns) differ more than chance can explain. Its result is a p-value. The Landis and Koch band is a word for the size of a kappa value: poor, slight, fair, moderate, substantial or almost perfect. A seed is the start value of the random numbers, so that a second run gives the same values. EE2 and EE3 are research questions 2 and 3 of the thesis. Arm A has no documents. Arms B, C and D have documents. "With documents" is B, C and D together.

## 1. The two parts

The two parts use the same 60 items (R01 to R60).

| | Part 1: the names | Part 2: the support |
|---|---|---|
| Question | Did the search find each name of the product that is left after the five steps of the rules? | Is each project-specific claim supported by the evidence? |
| Labels | P (one or more names are left, and the search found each of them), N (the search did not find one or more of the names that are left), G (no name is left) | S (specific and supported), G (generic and correct), U (unsupported or wrong) |
| Rules | `names_rules.md` | `labelling_rules.md` |
| Raters | You, Gemini and GPT | Gemini and GPT only. No human rater. |
| Files | `labels_names_george.csv`, `labels_names_gemini_run1.csv`, `labels_names_gemini_run2.csv`, `labels_names_gpt_run1.csv`, `labels_names_gpt_run2.csv` | `labels_support_gemini_run1.csv`, `labels_support_gemini_run2.csv`, `labels_support_gpt_run1.csv`, `labels_support_gpt_run2.csv` |

"Not found" means that the local documentation folder and the local repository do not contain the name. It does not prove that the name is invented.

Each file is in this folder. It has the columns `item,label,note` and 60 rows in the order of the sheet. A label is one capital letter with no space. Your file holds only P, N or G. An AI file can also hold X (missing): the AI answer gave no valid label for that item. X is never a label. An item with X is left out of each value that uses that rater. Run 1 of each AI rater is its label of record. Run 2 gives only its agreement with itself. The old names (`labels_george.csv`, `labels_gemini_run1.csv` and so on) are not valid. The tool refuses them.

## 2. The steps on the day

1. Practice. Read `names_rules.md`. Label the six items of `names_practice.md` in `practice_labels.txt`. Then compare with `names_practice_answers.md`.
2. Your 60 letters. Use `names_sheet.md`. Write P, N or G for each item in `labels_names_george.csv`. Save it as CSV (UTF-8). Write each note without commas, as `names_rules.md` says. (The tool also accepts a note with a comma when the note is inside double quotes.)
3. Lock your file (command 2), check it (command 4), and commit it (command 6). Do this before any AI rater runs.
4. Run the AI raters (command 8). The script sends each story to each rater: each part two times, eight files. It writes X for an item with no valid label. It never sends a story again to get a different label. `ai_rater_procedure.md` gives the exact steps.
5. Lock the eight AI files (command 3) and commit them (command 7). If the tool refuses a file, do not edit it. Stop and ask for help.
6. Run `status` (command 4). All nine files must show "locked (hash check ok)".
7. Score (command 5). This opens the key, one time.

## 3. The commands

Run them from the workspace folder. First go there and set four short names:

```
cd "/Users/georgeg/Documents/Uni Docs/Thesis"
PY="coded_project/secreqgen/.venv/bin/python"
S="coded_project/secreqgen/scripts/score_study2_review.py"
A="coded_project/secreqgen/scripts/run_study2_ai_raters.py"
R="coded_project/real_test_cases/study2/review_v2"
```

1. Test the tool on invented data: `"$PY" "$S" self-test`
2. Lock your file: `"$PY" "$S" lock labels_names_george.csv`
3. Lock each AI file, one command for each: `"$PY" "$S" lock labels_names_gemini_run1.csv` and the same for the other seven AI files.
4. Show the state of the nine files: `"$PY" "$S" status`
5. Score: `"$PY" "$S" score`
6. Commit your file: `git add "$R/labels_names_george.csv" "$R/locks.json"` then `git commit -m "Study 2 review: lock human labels"`
7. Commit the AI files and the record of the calls: `git add "$R"/labels_names_g*_run*.csv "$R"/labels_support_*.csv "$R/locks.json" "$R/ai_runs" "$R/ai_runs_smoke"` then `git commit -m "Study 2 review: lock AI labels"`. Never add the folder `key_do_not_open`. After this commit, do not start the rater script again: each start adds a line to `ai_runs/settings.json`.
8. Test the two rater commands with invented items: `"$PY" "$A" smoke` (it must print "smoke test: PASS"). Then run the AI raters: `caffeinate -i "$PY" "$A" run` (`caffeinate -i` keeps the computer awake). It refuses to start until your file is locked and committed. Show how far it is: `"$PY" "$A" status` (counts only). It writes the eight AI label files and the folder `ai_runs` (the record of each call). Both folders, `ai_runs` and `ai_runs_smoke`, go into the commit of command 7. To stop the run, press Ctrl-C one time: no new call starts, and a later start continues. If the script says that a rater stopped, wait until the service works and start the same command again. If it says that a call of an earlier start still runs, wait: it uses the answer of that call. If one rater fails the short test call at the start, you can run the other one with `--rater gpt` (or `--rater gemini`) at the end of the command, and run the first one later.

`lock` prints the file name, its SHA-256 and the time. It never prints a count of labels. If a file has a fault, it names the item or the line and locks nothing. A locked file cannot be locked again ("already locked"). The tool refuses an AI file until your file is locked. `status` prints one line for each file: missing, present and not locked, locked (hash check ok), or CHANGED AFTER LOCK. `score` prints only "written:" and two paths. It keeps the key closed when a file is missing, not locked or changed, when an AI file was locked before your file, when a file with an old name is in the folder or in `locks.json`, when `manifest.json` still holds a hash of the key (the old layout), or when `sheet.json` is not the file that `manifest.json` records. It does all these checks before it opens the key. It records each opening of the key in `locks.json`. A second `score` is refused. `score --again` is a recorded escape: use it only if you must.

## 4. The result

`score` writes `result/review_result.json` (all values at full precision) and `result/review_result.md` (rates and CI limits in percent with one decimal, p with four decimals, kappa with two decimals). "not defined" means that the value does not exist.

| Table | What it is |
|---|---|
| 1.1 Primary result | Your labels. For each arm, for "with documents" and for all arms: the count and the share of P, N and G, each with an exact (Clopper-Pearson) 95% CI. Rows for the Gemma items and the Qwen items. Rows for each project (a description). |
| 1.2 Agreement | For each pair of raters of record: items used, items left out for X, raw agreement, Cohen's kappa, its 95% CI, the number of resamples with no kappa, the Landis and Koch band, and a 3 by 3 table. Kappa is the agreement with the agreement by chance removed. The CI comes from 10,000 resamples of the items (seed 20261114). The same for run 1 against run 2 of each AI rater. Fleiss' kappa is the kappa of the three raters together, on items with three valid labels. |
| 1.3 Majority label | The label that 2 or 3 raters give. The number of items with no majority. These items are left out of these rows. |
| 1.4 Script label | The letter that the tool computes from the table of names of each item, with no row removed. Its shares for each arm, and the number of items where it is the same as your letter. Also a table of names, not items: for each arm, the number of names of the product that are not in the story or the system description, and the share of these names that the search did not find. A description only. |
| 1.5 AI raters | The tables of 1.1 under the labels of each AI rater. A description only. |
| 1.6 Two tests | Fisher's exact test (two-sided) for N and for P: with documents against arm A, your labels. |
| 2.1 AI raters | For each AI rater: the shares of S, G and U for each arm, with CIs, and rows for Gemma and Qwen items. |
| 2.2 Agreement | Gemini against GPT, and run 1 against run 2 of each, with the measures of 1.2. |
| 2.3 Both agree | The shares of S, G and U on the items where the two labels of record are equal and valid. |
| 2.4 Four tests | For each AI rater, Fisher's test for U and for S: with documents against arm A. |

Each sentence about part 2 says that no human expert checked these labels.

## 5. The three verdicts

| Verdict | It is "shown" only when all these are true | Else |
|---|---|---|
| EE2 (a), invented names | Your N rate is lower with documents than in arm A. The Fisher p for N is below 0.05. The N rate is also lower with documents under the majority labels. | "not shown" |
| EE2 (b), unsupported or wrong statements | For Gemini AND for GPT: the U rate is lower with documents than in arm A, and the p of its Fisher test for U is below 0.05. The verdict is "shown by two AI raters". | "not shown" |
| EE3 level 2, correct requirements | For Gemini AND for GPT: the S rate is higher with documents than in arm A, and the p of its Fisher test for S is below 0.05. The verdict is "shown by two AI raters". | "not shown for correctness" |

Each verdict shows each condition with yes or no, and uses the full values. The 60 items were not sized for these tests, so the tests have low power. A verdict "not shown" is not proof that there is no difference. In the thesis, part 1 has "one human rater and two AI raters", part 2 has "two AI raters and no human rater", and the registered validation by two human reviewers is "not delivered".
