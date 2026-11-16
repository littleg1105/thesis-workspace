# Day 1, Sunday 15 November: your page

**The goal of today.** Your 60 letters are locked before you see any result. Then you can tell the story of the thesis and of the audit in 3 minutes, without notes.

**Two rules for today.**

1. Until I tell you that your letters are locked, open only the files that this page names in Block 1. Do not open `key_do_not_open`, `story_check`, the `results` folders, `review_sheet.md`, `sheet.json`, the folder `evidence`, `thesis/numbers`, `thesis/wording`, the sealed reports, or the top of `HANDOFF.md`.
2. Stop work at 19:30.

## Block 1: the review, part 1 (about 3 hours)

All files of this block are in `coded_project/real_test_cases/study2/review_v2/`.

| Step | What you do | File | Time |
|---|---|---|---|
| 1 | Read the rules. One page. | `names_rules.md` | 10 min |
| 2 | Label the six practice items. Write one letter (P, N or G) and one line of reason for each. | `names_practice.md`, answers go in `practice_labels.txt` | 20 min |
| 3 | Compare your letters with the answers. Tell me how many are the same, and which rule was not clear. | `names_practice_answers.md` | 10 min |
| 4 | Label the 60 real items, in two sittings (R01 to R30, a break, R31 to R60). | `names_sheet.md` (open the Markdown preview), answers go in `labels_names_george.csv` | 2.5 h |
| 5 | Save the file and close it. Then tell me: **"lock my labels"**. | | 2 min |

How to write a letter in `labels_names_george.csv`: each line starts as `R01,,`. Put one capital letter between the two commas: `R01,P,`. For the letter N, write the name that was not found after the second comma, with no comma in it: `R07,N,session-strict-mode`.

If fewer than 4 of your 6 practice letters are the same as the answers, stop and tell me before you start the 60 items.

What "lock" means: I check that the file has 60 valid letters. I record its hash (a fingerprint of the file) and the time. I commit the file. After that, nobody can change it without a trace. Only then do the AI raters run.

## Block 2: the machine works, and you study

| Step | What happens | Your part | Time |
|---|---|---|---|
| 6 | The two AI raters (Gemini and GPT) label the same 60 items. They do part 1 and part 2, two times each. | Nothing. Say **"start the AI raters"**. | about 1 h, in the background |
| 7 | Module 1: the story and the audit. See the box below. | Read, do one exercise, tell the story aloud. | 2.5 h |
| 8 | The tests T1 to T8. I run each test and explain what it proves. | Watch, ask, and say in your own words what each test shows. | 1 h |
| 9 | The note for Study 2b (the one extra run of this week). | Read `final_week/study2b_note_draft.md` and `final_week/study2b_prompt_differences.md`. Then say **"note approved"**, or tell me what to change. | 30 min |
| 10 | The key is opened, one time. We read the review result together. | Say **"open the key"**. | 15 min |
| 11 | Drill and backup. | Tell the story one more time. Then say **"push"** (I send the commits of today to your private repository), or copy the folder as you did on Day 0. | 30 min |

If steps 6 to 9 all pass, the Study 2b run starts this evening (the plan says 22:30) and takes about 3.7 hours. You do not need to be awake. Before you stop for the day, I tell you if each of its seven conditions passed.

## Module 1: the story and the audit (step 7)

**Listen** (in breaks, not at the desk): podcast episodes 1 and 2 today. Episodes 5, 6 and 7 this evening or tomorrow morning. All results in episodes 3, 5 and 6 are not valid: the audit removed them.

**Read**, in this order:

1. `coded_project/secreqgen/docs/RAG_RETRIEVAL_AUDIT_2026-05-19.md`: lines 12 to 33 (what the audit found), 76 to 90 (the evidence for one story), 136 to 157 (why nobody saw it earlier), 184 to 200 (the cause).
2. `podcast-so-far/corrections.md`: lines 9 to 23 and 36 to 40.
3. `coded_project/secreqgen/docs/HANDOFF.md`: the section "CURRENT STATE, 2026-05-25", from line 57 to line 121. Do this reading only after you said "note approved" (step 9): a block above these lines holds Study 2 results.
4. `presentation/chair_rulings.md`: item R8 (the two thresholds).

**Do** one exercise. Run these two commands from the workspace root. The first is a run from before the audit. The second is a run from after it.

```bash
C='import json,sys; d=json.load(open(sys.argv[1])); print([len(s["rag_result"]["retrieval_context"]) for s in d["per_story_results"]])'
python3 -c "$C" coded_project/real_test_cases/mastodon/results_compare_runs_gemma4_n10/run_comparison_2026-05-17_23-11-47/raw_runs/run_001.json
python3 -c "$C" coded_project/real_test_cases/mastodon/results_compare_runs_winning_gemma4_26b_n10/run_comparison_20260521_121009/raw_runs/run_001.json
```

Each number is the length of the documentation text that one story received. Write down what you see, and what the number 41 means. Then open `coded_project/secreqgen/src/secreqgen/config.py` and find the two thresholds: line 101 (the retrieval threshold) and line 109 (the match threshold for the F1 score). Say what each one does, and which one caused the fault.

**Prove it.** Tell the story aloud for 3 minutes, with no notes: from the first meeting to the audit. Use the words "threshold 0.7", "41 characters", "1,278" and "manipulation check". Then answer in 60 seconds: "Why did 1,278 empty retrievals still give significant p-values?"

## Three questions that I will ask you today (each needs a yes or a no)

Ask them after your letters are locked. None of them needs you to read code.

1. **The code repository.** The folder `coded_project/secreqgen` holds the scripts and notes of 14 November that are not committed there yet (the review tools, the two code fixes, the test for the analysis). Say "commit the code repository" for one local commit. I do not push it. The Study 2b run needs this commit: its script checks that the lab notebook has no change that is not committed.
2. **The names that a search did not find.** A screen of all Study 2 requirements made a long list of names that are not in the documentation or the source code. The analysis lock says that you mark each one as invented, generic or real. That is too many, and it needs knowledge of the three products. My proposal: two AI classifiers and an arbiter mark them, and you approve the list as a whole. This is the same method as for the fact sheets.
3. **The plan and the week folder.** `MASTER_PLAN_2026-11-14.md` and the folder `final_week` are not committed. Say "commit the plan" if you want them in the history.

## Words that you say to me today

| You say | I do |
|---|---|
| "lock my labels" | Check, lock and commit your file. |
| "start the AI raters" | Run the two raters and lock their eight files. |
| "note approved" | Put the note into the lab notebook as section 16 and commit it. |
| "open the key" | Score the review, one time. |
| "commit the code repository" | Make one local commit in `coded_project/secreqgen` with the scripts and notes of 14 and 15 November. I do not push it. |
| "push" | Send the commits to your private repository. |
