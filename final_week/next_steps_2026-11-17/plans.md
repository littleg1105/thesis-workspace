# Plans for the next steps

17 November 2026, 03:20. Research: 6 Sonnet agents (one topic each, read only) and 1 Opus agent that checked all plans for errors. I checked the main facts myself. Nothing in plans C, E and F runs before the author says go. Plans A and B have his go ("you can do steps 1 2 and 8 without checking in").

## State on 17 November, 05:55 (newer than the text below)

- **Plan A is done.** The command-line tool has the tested setup behind the option `--docs`. Code repository: commit `096f4ee`, pushed. A real run with the local model `gemma4:26b` works. How to use it: `coded_project/secreqgen/README.md`.
- **Plan B1 is done.** With no documentation the new prompt wrote 5 specific, 162 general and 1 wrong requirement of 168. With documentation: 74 specific, 3 general and 4 wrong of 81. Page: `final_week/final_test_2026-11-17/final_test_result.md`, section 9.
- **Plan B2 is ready for the author.** The sheet of 30 requirements is in `coded_project/real_test_cases/final_test/names_check/`. Start with its `README.md`. About 1 hour.
- Plans A and B1 did not wait for the disk. They ran in a clean copy of the two repositories outside iCloud Drive, because at 04:13 a script in the thesis folder read a removed data file as empty.
- The thesis folder is now behind GitHub. It gets the new commits with one sync, when the disk is stable.
- Still open, as below: the disk (the author), plan C (his decision), plan E (his go), plan F.

## State of the machine (a blocker)

- The disk is 98% full: 881 GB used, 20 GB free of 926 GB.
- macOS removes the local copies of files in iCloud Drive to get space. The thesis folder is in iCloud Drive.
- Removed tonight, after 01:30: about 8,600 files of the Python environment, about 5,900 files of the three source trees, 18 documentation files, and files of the run folders. The data is not lost: it is in iCloud, and both repositories are on GitHub.
- Effect: each read fetches the file again. The unit tests took 32 minutes (normal: about 2). The judges cannot search the source trees. Plans A and B cannot run in this state.
- Fix (the author): free at least 50 GB, then in Finder use "Keep Downloaded" on the Thesis folder. Known large folders: LM Studio 50 GB (not used by the thesis), podcast-so-far 26 GB, Ollama models 36 GB (needed).

## Step 1. Save the work: done

- Code repository: commit `6742916` (34 files of the tested tool), pushed. 0 commits not on GitHub.
- Main repository: commit `586bc93` (865 files, 102 MB: the final test, the runs, the records), pushed at 03:19 (88 commits). 0 commits not on GitHub.
- Both GitHub repositories are private (checked before the push). The scan found no real key (two made-up test values only).
- Unit tests before the push: 1,204 passed, 1 failed (`test_dry_run_writes_nothing`). The test compares folder listings before and after a dry run. The three hash lists of the registered data are OK, so no registered file changed. Probable cause: iCloud changed files during the 32-minute run. To check again when the disk is fixed.

## Plan A. Put the tested setup into the real tool (step 2, has his go)

**Facts found**
- The command-line tool runs neither the old tested setup nor the new one. Its built-in prompt differs from both.
- Two earlier statements of mine were out of date: `--help` works (fixed on 14 November), and the search default is 0.4 already.
- In the final test, the prompts of the new tool held a code-search hit in 0 of 222 answers. So a tool with documentation only equals the tested tool on these stories.

**Steps, each with its check**
1. New class `WordSearchRetriever` in `src/secreqgen/retrieval/`. It holds the lab functions, copied word for word. Check: the freeze list of 31 lab files still has its hashes.
2. The three prompt files of the tested prompt go into the package. Check: byte-equal to the lab files.
3. `render_markup` and `drop_empty` are copied (they clean Keycloak template text). Check: the same output as the lab on stored blocks.
4. One setting chooses the search: `word` or `dense`. `dense` stays the default until step 5 passes.
5. Equality test: for the 15 Study 2 stories, the passage block of the tool must be byte-equal to the stored block of the lab.
6. Parser: run the tool's parser over the 528 stored answers of the final test and compare with the lab parser. Change the parser only if a difference shows.
7. One local run with Ollama on one Study 2 story (never a final-test story).
8. The thesis says: the final test ran on hosted models; the tool runs the same prompt and search with local models.

**Effort:** about 5 hours. I write the code; 1 Opus agent reviews the change. No model cost.

## Plan B. Two pieces of evidence (step 8, has his go)

**B1. Judge labels for the run with no documentation**
- 14 standard stories. For each story: 12 requirements of the run with no documentation and 6 new requirements of the new tool, mixed, so a judge cannot tell them apart.
- Same judges as in the final test: 28 Sonnet agents, 3 Opus agents, and I read the disputed ones.
- No pass rule. It gives numbers only.
- What to expect: with no documentation the model writes general requirements. So the result is probably "general, not wrong", and not "wrong". Then the sentence is: "RAG turns general requirements into specific, supported ones, and does not add wrong ones."

**B2. The author's own labels**
- 30 requirements of the final test, tool hidden, about 1 hour.
- He checks if the product names in a requirement are real, with the same sheet form and rules as on 15 November (each name with the line where the search found it).
- Limit: this checks the judges on names only. It does not check "real name, wrong feature".

## Plan C. Threat step: needs a decision

**Facts found**
- The registered plan promises two things only: the title, and one task line "implement threat category mapping". No research question and no deliverable names threats.
- The saved specification (1,508 lines, 135 model calls, six checks) is not built. Its last start time is today 06:00.
- Chapter 2 already explains STRIDE and threat agents, and already says that the step is not a threat model.

**Choice (a): not built.** Four sentences in the thesis: not built, why, what a threat model needs, future work. The handover asks to drop the words from the title. Effort: 30 minutes.

**Choice (b): a small step, marked as exploratory.**
1. One model call for each story, with the same documentation passages and the same grounding rules as the requirements.
2. Output: 3 to 5 entries. Each has the agent type, the access route and the capability level (the closed lists of the saved specification), and one sentence: what the agent does to which named part.
3. A second small call links each entry to the requirements that answer it.
4. A script check refuses any value outside the lists.
5. Run: the 15 Study 2 stories, the 2 local models, 2 repeats. 90 calls on the Mac, no cost.
6. The author rates 24 entries blind BEFORE he sees any result. The sheet hides the model, the origin and the passage numbers. Two AI raters answer the same question.
7. The sentence for each outcome is written before the run, and the author sees every condition before he says yes.
- Name in the thesis: "threat agent mapping step". Never "threat model".
- Effort: 6 to 8 hours of work, 1.5 hours of the author. About 8 Sonnet agents for the rating.

**Advice:** (b) if the disk is fixed today and the author has 1.5 hours. If not, (a).

## Plan D. Citation check: do not build

- Tested on 1,368 labelled requirements of 16 November (37 wrong).
- The best rule finds 8 of the 37 wrong ones. 11 of 12 flags are false alarms.
- Reason: most wrong requirements use a real name for the wrong feature. A name search cannot see that.
- Kept: the tool shows the source page of each cited passage (part of plan A). One sentence in "future work".

## Plan E. Thesis text

**Facts found**
- Written: chapters 2, 3, 4, 5 and sections 6.1 to 6.4 (about 23,000 words). Empty: 1, 6.5, 6.6, 6.7, 6.8, 7, the abstracts.
- The written chapters say "local models only" in about 15 places. The final test ran on hosted models.
- Section 6.4 has two open markers that stop the build.
- The three verdicts that the registered rules give:
  - Question 1 (recall against documented requirements): not shown. 0 of 20 cells pass.
  - Question 2 (fewer invented or wrong statements than zero-shot): not shown. 17.6 against 2.3 of 100 invented names, p = 0.065.
  - Question 3 (specific requirements with real names): shown. 81 against 18 of 100 by the author's labels.
- The final test is a fourth result: the tuned tool against the old tool.

**Order**
1. The numbers of the review, Study 2b and the final test go into the numbers file (the build checks each number in the text against it).
2. Sections 6.5, 6.6, 6.8.
3. Section 6.7 (after the decision of plan C).
4. Chapters 4 and 5: about 800 words (the "local" sentences, one new section on the word search with one table). After plan A.
5. Chapter 7, chapter 1, the abstracts (English, extended Greek), the glossary.

**The author decides:** how to describe "local first, hosted for the final test".
**The author reviews:** the verdicts of 6.5, sections 6.6 and 6.8, chapter 7, both abstracts (4 to 5 hours).
**Effort:** about 10,000 words, 14 to 18 hours of drafting and checking. About 6 Sonnet agents (one for each part, plus a checker for each), 1 Opus agent for the final check.

## Plan F. University items (the author)

- Extension form: after two semesters it is needed, signed by the supervisor. Its state is unknown.
- Thesis in English: needs approval, an extended Greek abstract and a glossary. I draft the last two in plan E.
- The text goes to the supervisor 15 days before the defence. The talk is 25 to 35 minutes.

## Order that I propose

1. The author fixes the disk.
2. Plan A and plan B1 run (no check-in needed).
3. The author decides plan C (a or b) and gives go for plan E.
4. Plan E starts with the numbers and sections 6.5, 6.6, 6.8. It needs only stored results.
5. Plan B2 and, if (b), the blind rating of plan C: the author's two hours.
