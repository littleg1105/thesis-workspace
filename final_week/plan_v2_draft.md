# Plan v2 (draft of 15 November 2026, repaired in the evening after a check by three critics)

*Draft. You have not approved it yet. The old plan `MASTER_PLAN_2026-11-14.md` stays in force until you do. Read Part A and the eight questions (section "Decisions for the author"). Parts B and C are for agents. Part B holds one box with results of Study 2. Agents check Part C again when Study 2b ends.*

## PART A. The new plan in one page

**Goal:** better use of the project documents, a checkable source in each requirement, and a small threat model.

1. **Finish the planned work.** Study 2b ends tonight. Two AI raters label the 60 review items. Then we open the list that shows which method wrote each item. The small threat step runs once.
2. **Lock new test stories.** An AI session writes 18 stories with correct answers. We lock them with a fingerprint (a hash) before tuning, and we never tune on them.
3. **Tune with short runs.** Each run changes one thing: better document passages, an exact source quote, or no fixed number of requirements. Most runs take 13 to 20 minutes. Results are ideas, not proof. A paid cloud account adds one cloud run.
4. **Run one final test.** The old and new tool run once on the locked stories, not before Friday 20 November, and only after you can explain the test. We report the result, even if it is bad.
5. **Write and practise.** Two new thesis sections, the open chapters, the slides, three rehearsals.

**Hand-in day.**

- Saturday 5 December is the plan, with one spare day and a draft threat model for Mastodon.
- Saturday 28 November is possible only if week 1 ends on time. It has neither.

You choose on Saturday 21 November. The date is final only after the secretariat (the university office) answers about an extension (more time).

**Monday 16 November.**

1. Do not run `brew`, restart Ollama or reboot until an agent says that Study 2b has ended. An update can break the run.
2. Tell the agent your hours for each day this week.
3. Answer the eight yes or no questions. After a yes to question 1, send the e-mail.
4. Do Module 1 of the study plan.

## PART B. The details

*For agents. George does not need to read Part B. It holds one box with results of Study 2.*

### B0. The first two days, hour by hour

A star marks a step that George must do on that day.

**Monday 16, night** (agents; or at his first message).

- N1. Study 2b ends when its plan is done. If a start stops with "hard stop" (start 1 at about 02:43), start again: the steps are in `final_week/study2b_starts.md` (George wrote "No automatic stop," on 16 November at 00:19). Do not run the analysis and do not start N2 before a start ends with "Stop: the plan is done". Then write the end into `final_week/study2b_starts.md`, run the analysis, commit `thesis/evidence/study2b_hashes_2026-11-16.sha256`.
- N2. After N1: the AI raters (1 to 5 hours), then the lock of their eight files, then T1, T2, T8 and both hash lists.
- N3. No model: count of eligible sections (B3); drafts of specification 2.2, the lock line (B2) and the permissions page (B8).

**Monday, day.**

- 09:00* Four facts: did he run `brew`; other jobs on this Mac; his hours for each day; a paid cloud API key.
- 09:10* Question 1, then the e-mail.
- 09:30* After N1: the Study 2 main result in five lines, and the Study 2b sentence.
- 09:50* Questions 2 to 8 and the permissions page. Question 2 before 12:00. Agents then commit plan v2, specification 2.2 and the lock line.
- 11:30 With his yes: one Ollama restart, versions recorded. He runs `brew pin ollama python@3.13`.
- 11:30 to 15:00 Module 1. 16:15* Backup and gate line.
- 11:30 to 19:30 Agents: threat build (specification 14, steps 1 to 9); tuning drivers; in a separate session, the 18 stories and the seal commit (after N3 and the lock line).
- 19:30 After the build, the restart and N2, with no other model job: threat small runs 1 and 2, then Tune-0. Tune-1 only after the seal commit.

**Tuesday 17.**

- 08:00 Tune-1, if open.
- 09:00* After both small runs: Module 10, the threat page, "threat note approved".
- 10:45 After the approval, with Study 2b complete or its dated line (Part C) and no other model job: the registered threat run.
- 10:45* After N2: "open the key". Agents score one time.
- 11:00 to 15:00 Results block: Study 2, Study 2b, the review.
- 12:15 After the threat run: its checks, Tune-2, Tune-3, the cloud run (B6).
- 15:45* Backup and gate line.

With only 3 hours on a day, the starred steps stay. The rest moves, and the final test moves with it.

### B1. Base of this plan

One test, sealed stories. No measure reads the source field.

### B2. The tuning series

- **Setting.** The 15 Study 2 stories, never used in the final test. `gemma4:26b`, one run for each story, candidate and control in one session: 30 generations, 13 to 20 minutes.
- **Measures**, by script. *Coverage*: share of a story's answer-key names in its passages. *Name use*: share of requirements with an answer-key name that only the documents gave; the source field is not read. *Confirmed quotes*: share of requirements whose quote passes the checker (B4). *General share*: share of requirements with no product name. Guards: requirements with a documented name for each story, parse failures.
- **Noise (Tune-0, no generation).** For `gemma4:26b`: runs 1 and 2 of registered arm B, or of Study 2b arm N1 if drift is above lock 8.5. Noise is the standard deviation of the 15 story differences, divided by the square root of 15.
- **Keep rule.** The mean gain over the control is above two times the noise, and no guard is worse by more than the noise. The script decides. Only the freeze of the new tool needs George's yes.
- **Around each run.** Hash lists: Study 2 (33), Study 2b, registered vector store (764). Leak check, counts only. No other model job, render, `brew` or `pip`. Ollama versions recorded. The 41-character check.
- **Code.** `run_tuning.py` imports the helpers of `run_study2b.py`. It has its own arm list, prompt check and lock file, and a limit of 12,000 prompt tokens. `tune_retrieval.py` (Tune-1) calls no generator. New code is in `scripts/tuning_lib/`. No old file changes, also not in `src/`. A new driver refuses a start while another experiment driver runs.
- **Paths** under `real_test_cases/`: `tuning/<run>/`, `tuning/vectordb/<product>/`, `final_test/sealed/`, `final_test/runs/`. A driver refuses a path in `study2`, `study2b` or `secreqgen/data`. Nothing opens `secreqgen/data/vectordb` or calls `run_study2.py`, `run_cell` or its `main`.
- **Lock line:** the done studies never run again; the threat dates (B5); no tuning run before the seal commit or after the freeze; one final test, after his approval; no tuning number in `numbers.json`; no model call for a thesis number after Wednesday 25 November.

> **RESULT OF STUDY 2:** The arm B passages held 87% of the answer-key names for Mastodon, 46% for Keycloak and 31% for Bitwarden. One AI reader (arm visible, claims not checked) found these faults most often in 110 requirements: general advice (31), a wrong or unsupported project claim (20), drift from the story (14). The token list of arm C had the most wrong claims (8 of 24).

- **Tune-1.** Passages: documentation first, neighbour sections, one search for each acceptance criterion, code search without test folders. Keep if coverage (one rule for old and new passages) gains 10 points for Keycloak and Bitwarden and loses 5 at most for Mastodon, with 6,000 tokens at most.
- **Tune-2.** New passages, name use.
- **Tune-3.** Source `[P3] "quote"`, 36 generations. Keep if confirmed quotes are 0.70 or more, with 1 parse failure at most.
- **Tune-4.** No "4-6", no topic list, no "supplement with ASVS". Keep if the general share falls and the guards hold.
- **Tune-5.** `qwen3.8:27b`, 33 to 45 minutes. No rule.

Total: 126 generations, 1.2 to 1.8 Mac hours. The new tool keeps code search unless Tune-1 is dropped.

### B3. The one final test

- **Stories.** Monday, before Tune-1: a new Claude session that sees the documentation only writes 18 stories with answer keys (6 for each product). Unit: one section (heading) with 5 or more code-like names and no key name of a tuning story. The lock line fixes the number for each product before a story exists. A script picks sections with a public seed and checks each key name against the documentation, the story and the prompts. The seal commit holds their SHA-256.
- **Separation.** Before the freeze of the new tool (Wednesday 18, 20:00), no session that writes a prompt, an example, a retrieval rule or tuning code opens `final_test/sealed/`. On Thursday, Astra and Argon check each key in sessions with no other job. Disputes stay in the sealed folder, and the dated line gives counts only. A story with more than 20% disputed names is removed. The test uses the first 5 stories of each product (minimum 4).
- **Arms.** OLD: the arm B configuration of Study 2 with its registered prompts, settings and formatter. The thesis calls it "the old configuration, run again", never "the registered arm B". NEW: the frozen new tool. NEW-0: NEW with one fixed line for the passages. 15 stories, 2 models, 3 arms, 3 runs: 270 generations.
- **Driver.** `run_final_test.py` writes only under `final_test/`, with its own stores. Retrieval runs first and is stored. Generation runs story by story, arm order rotated, models in blocks. 4 to 6.5 hours. Start by 22:30. Hard stop 8 hours. After a stop, an incomplete story runs again in all three arms. A test first builds one registered arm B prompt again and compares its hash.
- **Primary.** Name use, NEW minus OLD. Story value: mean of both models and 3 runs. One exact Wilcoxon test (lock 3), p below 0.05. The pool of the models is a new rule of section 19, not lock 5.4, and the thesis says so. A record with no requirement counts 0. A story with no successful run of OLD or NEW for one model leaves the test. All other measures are described with no test.
- **Guard 1.** The mean number of requirements with a documented name for each story, NEW minus OLD, is 0 or more.
- **Guard 2.** Astra and Argon label 30 requirements of each arm blind (S, G, U rules; the sheet hides the source field and each reference to an acceptance criterion). For each rater, the U share of NEW is at most 10 points (3 of 30) above OLD. Not a test: 30 items give low power.
- **Note and gate.** Notebook section 19 and its lock line come before any retrieval on the new stories. George approves the note before 19:30 on the run day, after the results block, Module 3 part A and Module 11, when he can explain the measure, the arms and the guards. Earliest night: Friday 20 November.

The fixed sentences:

1. Mean above 0, p below 0.05, guards hold: "On the new stories, a larger share of the new tool's requirements used documented project names. In a sample of 30 requirements for each tool, two AI raters did not find a larger share of wrong or unsupported claims."
2. The same, but a guard fails or has no value: "The new tool used more documented project names, but [guard and reason]. The thesis does not call it better."
3. p 0.05 or more: "The gain of the tuning runs was not shown on new stories."
4. Mean below 0, p below 0.05: "On the new stories the old tool used more documented project names. The thesis recommends the old tool."
5. Fewer than 4 stories for a product, or no approval: "The final test did not run."

### B4. Feature 1: sources that a script checks

- Each entry of `source_references` is `[P3] "exact quote of 5 to 25 words"`, or `[S]` with a quote from the system description, or "none".
- The new formatter (`scripts/tuning_lib/`) writes each passage header as `### [P3] <path relative to the docs folder> > <section>`, and the script reads path and section from it. OLD keeps the registered formatter.
- Checker: the number exists in the stored passages of the story, and the quote is in that passage after spaces and letter case are made equal. A failed quote is marked "not confirmed", and the requirement stays. A true quote does not prove support.

### B5. Feature 2: threat modelling

- **The registered threat agent mapping step stays** and is the measured threat result.
- **Specification 2.2** (question 2). Last first start: Wednesday 18 November, 06:00. Lock of George's ratings: before Thursday 19 November, 09:00. AI raters of the threat entries: end before Friday 20 November, 12:00. G10 uses `--allow-drift` with the versions in the records of section 17. C1 uses `--study2b-closed` if Study 2b stopped early. G11 adds the new drivers. One small run measures the run time again. No list, measure, threshold or sentence changes.
- **Draft threat model** (5 December form; exploratory; Mastodon; Gemma). The model lists components and data flows, each with a pointer to code (`universal-ctags`) or documents. A script adds STRIDE letters (six threat kinds). The share of pointers that resolve is measured before any removal (below 80%: "did not work"). Name: "draft threat model, not checked by an expert".
- ctags: installed after the final test and the pin, with `HOMEBREW_NO_AUTO_UPDATE=1 HOMEBREW_NO_INSTALL_UPGRADE=1 HOMEBREW_NO_INSTALLED_DEPENDENTS_CHECK=1`.

### B6. Cloud models

- Astra and Argon work through `codex` and `agy`, never as generators. They rate (review, threat entries, guard 2) and check the new keys on Thursday. They build only after the freeze and the lock of the threat rater files.
- With a paid API key: one reference run, after the Study 2b result and a dated lock line. The line fixes provider, dated model identifier, temperature, maximum tokens, seed or "no seed", the `gemma4:26b` stored passages, the arms (arm A and arm B prompts; the N1 prompt if Part C says three), the 15 tuning stories, 2 repeats, name use, "descriptive, no test". No other cloud generation follows, and none in the final test.
- A tuning run can run during a cloud rater run. A registered run cannot.

### B7. Schedule

The hours are content hours. They follow George's answer of Monday 09:00 (4.5 at most on a 6-hour day). Each work day ends by 19:30 with a short talk about the tuning results, the backup ("push" for both repositories, or a folder copy) and the gate line.

- Wed 18. George: 72 threat ratings 3 (the specification says 1), Module 5 part 2 1.5. Mac: Tune-4, Tune-5; freeze of the new tool at 20:00 with his yes. Agents: threat AI raters; final-test driver, evidence pack, rater wrapper; numbers freeze 1 (Study 2, review, Study 2b).
- Thu 19. George: Module 3 part A 2, Module 11 1.5. Agents: key check, dry run, section 19.
- Fri 20. George: gate of section 19 1.5, Module 2 part 1 2. Night: final test. Agents: threat locks and score, draft of 6.7, numbers freeze 2 (threat).
- Sat 21. George: primary result 0.5, Module 6 2.5, read 6.5 to 6.7 1.5, the date. Agents: analysis, blind sample to the raters. Sun 22: rest.
- **To 5 December.** Mon 23: outcome sentence, numbers freeze 3, Module 12, rest of Module 2. Tue 24: rest of Module 3, Module 13, draft threat model. Wed 25: last model call, Module 7. Thu 26: last numbers freeze, Chapters 1 and 7, Greek abstract, glossary, deck. Sat 28, Mon 30: full read. Tue 1: rehearsals 1 and 2. Wed 2: tests, demos, Modules 8 and 9. Thu 3: spare day. Fri 4: rehearsal 3, package. Sat 5: handover e-mail. Rest: Fri 27, Sun 29.
- **28 November.** Only if each gate of week 1 passed and the final test ran on Friday 20.
- **New modules.** 11: tuning and final test (1.5 h). 12: sources (1 h). 13: STRIDE and code map (1.5 h). Each gets its "you prove it" line before its day.
- **Minimum package** (5 work days from the stop): the PDF with all chapters in a lean form, both abstracts, the extended Greek abstract, the glossary, the review, the deck with real numbers, the demo A recording, the handover e-mail.

### B8. Cut, moved or kept

- Ended: the freeze of Tuesday 17 (lock line, B2), the mid-week gate (Saturday 21). Kept: the gate line, the stop at 19:30, the 1.5 rule, the backup, and T1, T2, T8 each night after a code change.
- Rule 9 changes: the handover date follows the secretariat. A message to the supervisor about his signature is asked only then, as an exception to George's rule of one contact at the end.
- **Permissions page, Monday** (yes or no for each line): local commits with no push (plan files, `final_week/`, new scripts, notebook sections 17 to 19, `tuning/`, `final_test/`, threat step); one Ollama restart and the pin; the lock line; threat step with 72 entries, no link sheet, start after an early stop of Study 2b, his labels alone if the AI raters are late; old cut list closed, nothing cut; two notebook lines (Homebrew event, Study 2b result). He also gives his father's name for the title page.
- Handover e-mail: the text, the note about 15 days before the defence, the narrower title as an option, the extension form.
- On Saturday 21 he keeps or cuts the old items with no slot: tests hour, research block, Word block, 10 citations.

### B9. What the thesis can and cannot say

The fixed sentences of B3 and B5 are the limit. Never "better", "more correct" or "documents help" for the new tool. No comparison of cloud and local models.

### B10. The five largest risks

1. George cannot explain the experiment of the day before in two minutes: no new experiment starts, and the final test moves.
2. No answer from the secretariat by Wednesday 18: he telephones. The minimum package is ready.
3. Wrong keys or too few sections: sentence 5 of B3 can apply.
4. Name use rises while a guard falls, or a gain shows on one product only: drop the change.
5. The software or the load of the Mac changes: one Ollama restart on Monday, the pin, versions in each record, no other heavy job during a run. A broken quote format falls back to the passage number alone.

## PART C. Open after tonight

*For agents. Points 1 to 5 depend on the verdict of Study 2b (lock section 8): the documents carry most of the gain, the instructions carry most of the gain, or mixed. After the run, an agent tells George the choice in two sentences.*

**1. The start prompt of the new tool.**
- Documents: start from arm B and tune the passages first (Tune-1, Tune-2). The "use and cite" text can become shorter.
- Instructions: keep the "use and cite" text, and run Tune-3 (exact quote) before Tune-2. The quote format becomes the main change.
- Mixed: keep the order of B2.

**2. The role of the arm NEW-0 in the final test.**
- Documents: a short check that the documents reached the model.
- Instructions: its own table. The S share of NEW against NEW-0 is then the most important description.
- Mixed: report both, with no test.

**3. The cloud reference run.** The lock line of B6 fixes the arms after the verdict and before the first call.
- Documents: two arms (arm A prompt, arm B prompt), 60 calls.
- Instructions or mixed: three arms (arm A prompt, N1 prompt, arm B prompt), 90 calls.

**4. The words for the treatment.**
- Documents: the thesis can name the old treatment "documentation" (lock 11.4).
- Instructions: the treatment stays "documentation with instructions to use and cite it". Section 5.6 says that the new tool keeps these instructions on purpose.
- Mixed: both shares are written, and the long name stays.

**5. George's sentence for the defence about "documents make requirements better".**
- Documents: "The old tool used more documented names because of the documents. The new tool was tested one time on new stories."
- Instructions: "The old tool used the documents mainly when the prompt demanded it. So the new tool demands a checked quote."
- Mixed: "Both parts add. The final test compares complete tools, not parts."

**Points that depend on the run, not on its verdict.**
- Drift. If the repeat of arm B or arm A differs from the registered value by more than the limit of lock 8.5, the contrasts of that model are "indicative". Tune-0 then takes its noise from runs 1 and 2 of arm N1. The single repeat runs of arm B and arm A cannot give a noise. In each case, section 19 names OLD "the old configuration, run again" and records its versions.
- A hard stop at 02:43 (start 1). Since 16 November at 00:19 a new start follows, until the plan is done (dated line of 16 November in lock section 12). Study 2b is closed when a start prints "Stop: the plan is done", or when George ends the run with a dated line. Only complete arms count. The threat run does not start before that. If the run stops for a different reason and does not continue, the threat run needs a dated line in notebook section 16, George's yes on the permissions page, and the option `--study2b-closed`.
- The order of the note and the run. Code commit `2375647` (notebook section 16) has the time 21:42:50 +02:00. That is 21 seconds before the start at 21:43:11. After the run, an agent confirms that the first record of `records.jsonl` is later than 21:42:50. If it is not, Study 2b is exploratory.
- The Homebrew event. The dated line about it in notebook section 16 is written after the run ends. Its commit needs George's yes (permissions page).

## Words in this plan

- Lock: we save a file and record its fingerprint, so that a later change shows.
- Hash: the fingerprint of a file. A changed file gives a different hash.
- Tuning: short test runs that change one thing. Their results are ideas, not proof.
- Final test: one test on stories that no tuning run used.
- Arm: one method in an experiment, for example the tool with documents.
- Registered: fixed in a dated note before the run.
- Guard: a safety check that stops a false win.
- Drift: results that move between runs when we changed nothing.
- Exploratory: only an idea, not proof.
- Extension: more time to finish the thesis, given by the university.

## What you must be able to explain

You explain these ten things. An agent teaches each one in its module.

1. The audit story (0.7, 41 characters, 1,278).
2. The four stages of the tool, and the three changes of the new tool.
3. Study 2: the methods, the measure, what it does not show, and why 5 stories cannot pass a test.
4. The review: your letters, the two AI raters, and what agreement means.
5. Tuning against the one final test: why new stories, the measure "name use", the two safety checks, the five sentences.
6. What a confirmed quote proves, and what it does not.
7. What the threat step produces, and what a full threat model needs more.
8. The limits and the safe claims.
9. What ran on which model.
10. What you did and what the AI did.

Agents check these for you: hashes and locks, the leak check, the guards of the scripts, the Ollama versions, the rule for eligible sections, the cloud log, ctags, the formulas of agreement.

## Decisions for the author (each yes or no)

1. Do you send the e-mail to the secretariat (the university office) on Monday morning? It asks if you need an extension (more time to finish the thesis). No: we cannot fix a day to hand in the thesis.
2. Do you move the small threat step by one day? It then runs on Tuesday 17 November after your approval, and you rate its 72 entries on Wednesday morning. No: the old limit stays (start before Tuesday 06:00), the step then probably cannot run, and the thesis must say that threat modelling was not built. We need this answer before 12:00 on Monday.
3. Do you accept Saturday 5 December as the planned day to hand in the thesis? The date is final only after the secretariat answers, and on Saturday 21 November you can still choose 28 November if week 1 ended on time. No: you name another date, and we plan again.
4. Do you accept one final test on 18 new stories? Agents write and lock the stories before we tune, and we report the result even if it is bad. No: we cannot say that the new tool is better.
5. Do you accept that you will not read the new stories and their correct answers yourself? A script and two AI raters check them. No: you read all 18 stories yourself after the new tool is frozen, and we add time to the plan.
6. Do you want each requirement to show a passage number and an exact quote? A script checks the quote and removes no requirement. No: the source stays free text, and no script can check it.
7. Do you want a draft threat model for Mastodon? It uses the code and the documents, it exists only in the 5 December plan, and we call it "draft, not checked by an expert". No: the thesis has no draft threat model.
8. Do you accept that Chapters 2 to 5 and Sections 6.0 to 6.4 stay as they are? They describe the old tool, and the new tool gets about 3,000 new words in new sections. No: we rewrite them, and you learn them a second time.
