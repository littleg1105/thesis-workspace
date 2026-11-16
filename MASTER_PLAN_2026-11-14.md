# Master plan: finish the thesis in one week

*Written on 14 November 2026. It replaces `MASTER_PLAN_2026-11-02.md`. Day 0 is Saturday 14 November (setup). Days 1 to 7 are Sunday 15 to Saturday 21 November.*

*How it was made: about 75 AI agents (Haiku, Sonnet and Opus) read the workspace, checked each other's findings, searched the literature, read the university rules, and attacked two earlier drafts of this plan. Their reports are in `final_week/reports/_sealed/`. Do not open that folder before your review labels are locked (rule 1).*

## 1. What the agents found

| # | Finding | Effect on the plan |
|---|---|---|
| 1 | No chapter text exists. | The AI drafts all parts: 22,000 to 24,000 words. You review the key parts (section 4). |
| 2 | Each cell rate and each contrast of Study 2 reproduces from the raw records. Opus wrote new code to prove it. Three p-values and one range need correction, and no script makes the pooled values. | You can cite the rates and contrasts. One analysis method is fixed in writing before any results text. |
| 3 | Arms B, C and D also received instructions to use and cite the documentation. Arm A did not. The notebook says that the arms differ only in the documents. | Study 2b measures the two effects (section 6). The wording is "documentation with instructions to use and cite it". |
| 4 | "About zero invented identifiers" was never measured. The counter can only see names that are on the fact sheet. | Remove the claim. Add an open screen for invented names. Use the review. |
| 5 | The review sheet shows which documents the generator received. That reveals the arm of each item. | Rebuild the sheet before one label is written. |
| 6 | The registered primary contrast (C minus B) is inconclusive. B minus A is a secondary contrast. The pooled p-values were added after the results were read. | Report C minus B first. Call the pooled test exploratory. |
| 7 | The tests pass: 452 unit tests and 33 CLI tests. But `secreqgen --help` crashes, the retriever class still defaults to 0.7, and `run_study2.py --dry-run` overwrites finished manifests. | Two small fixes with new tests. The registered script is not edited and not run again. |
| 8 | The thesis regulation of the programme (25 January 2024) says: (a) after two semesters you need an extension form, signed by you and the supervisor, or the topic counts as abandoned; (b) English is allowed if the Coordinating Committee approves it, and then the thesis needs an extended Greek abstract and a glossary of terms; (c) the defence is public and the talk lasts 25 to 35 minutes; (d) the supervisor must have the full text 15 days before the defence. | Ask the secretariat on Monday for your status and for the English approval. Add the Greek abstract and the glossary. Extend the talk from 20 to about 27 minutes. |
| 9 | The literature pass found 81 sources. A second model opened each one. All 81 exist. | Chapters 2 and 3 cite 30 to 40 of them. A second model checks each cited claim against a quote. You spot-check 10. |
| 10 | The deck is complete, but it says that Study 2 is pending and it is built for 20 minutes. | Fill 83 placeholders, correct four stale lines, extend the talk. |
| 11 | The workspace existed in one copy. | Done on 14 November: you copied the folder, and the workspace is in the private repository `github.com/littleg1105/thesis-workspace`. The folder `podcast-so-far/` is not in it. |
| 12 | No public university rule on generative AI was found. The regulation says that the text must be the product of your own understanding, and a plagiarism system checks the final text. | The thesis has an honest AI-use statement. The drills make sure that you can explain each part. |
| 13 | The ground truth for the 40 May stories was written by AI. | The dataset section says so. The May F1 score compares AI output with an AI-written answer key. |
| 14 | The registered plan promises one threat item: "threat category mapping". In the first meeting the supervisor described a mapping of threat agents with their capabilities. The code has the structure for it (`ThreatAgentMapping`), but no prompt fills it. | Build it as a threat agent mapping step with a small check (section 7). The thesis says that it is not a full threat model. |
| 15 | Added on 14 November in the evening: you could not check the fact sheets of Study 2 yourself. GPT and Gemini checked them at your request, and Claude agents verified the result against the documents. 86 corrections were accepted: 37 names are standard names, 7 names are not in the documents, 29 facts say more than the documents. The Mastodon fact sheets have the most serious faults. | The fact sheets stay as run. The review sheet shows the corrections. The thesis reports the score two times: with the key as run, and with the corrected key. The thesis says who checked what. |

What is solid: the pre-registration was committed about 1 hour 50 minutes before the first run. No fact-sheet name leaks into a prompt. No prompt was cut off. B minus A stays positive under stricter matching rules. A second model tried to refute the 26 serious Opus findings: 23 hold, 3 hold in part.

## 2. What "done" means on Day 7

1. The thesis document: seven chapters in the registered order, front matter, bibliography and appendices, in the university template, with an extended Greek abstract and a glossary of terms.
2. Chapter 6 gives one verdict for each research question (EE1 recall, EE2 hallucination, EE3 specific requirements). Each verdict follows from a rule in section 11 of `thesis/analysis_lock.md`. The rules were fixed on 14 November, before the results text and before the review labels.
3. Each number in the thesis and the deck comes from a file that a script can make again.
4. The blinded review of 60 requirements is complete, in two parts: your letters for the names, locked before you saw any labelled output, with two AI raters; and the labels of the two AI raters for the support.
5. Study 2b ran one time, and its result is reported as it is. The threat agent mapping step ran one time, and its checks are reported as they are.
6. All tests pass. The slow retrieval test (T5) shows that live retrieval returns real text and not the 41-character fallback. One small run through the Study 2b script (T7) shows that the stored passages reach the prompt.
7. The deck has real numbers. You gave the talk three times, each in 25 to 30 minutes.
8. Two demos run offline, and each has a screen recording.
9. You pass a mock examination without notes: 20 of 25 questions.
10. The handover package is ready: PDF, deck, user guide, pushed repositories, a one-page summary, the extension form, one e-mail.

## 3. Decisions

| # | Decision | State |
|---|---|---|
| 1 | The week is a setup day plus 7 full days. | Decided by you. |
| 2 | Title. The problem: the registered title promises threat modelling, but the tool does none. The output format has a field for threats, no prompt asks for it, and it is empty in all 1,749 Study 2 requirements. The fix: the tool gets a threat agent mapping step with a small check (section 7). This is the item that the registered plan names. The cover keeps the registered title. The abstract, Chapter 1 and Chapter 7 say which part of threat modelling was delivered, and what a full threat model needs beyond it. The handover e-mail offers the narrower title "Automated Generation of Security Requirements and Threat Agent Mapping using RAG and LLMs in the SSDLC" as an option. | Decided by you: add threat modelling. Two Opus judges chose its form. It starts only after you approve its dated note. |
| 3 | One more study with a model run this week. | Decided by you. Its form is Study 2b (section 6). It starts only after you approve its dated note. |
| 4 | Rebuild the review sheet so that each item shows the same evidence. New seed, new key. The old files stay as a record. | Confirmed by you with "start". Done on 14 November: built, attacked by a second model, one leak removed, eight checks pass. |
| 5 | The stories and fact sheets stay as they were run. They are the scoring key. The corrections go in a separate file, and the thesis reports both results. | Confirmed by you with "start". Changed on 14 November: the corrections come from GPT, Gemini and Claude agents (finding 15), not from your own check. You approve the list (`study2/story_check/corrections_summary.md`). |
| 6 | The second and third raters are AI models: Gemini 4 Argon and GPT (through Codex). | Decided by you. |
| 7 | Two code fixes: the help crash, and the 0.7 default in the retriever class with a warning. | Confirmed by you with "start". |
| 8 | One e-mail to the secretariat on Monday: your thesis status and the extension form (the MSc form is not on the public forms page), the approval for English, the defence steps, how to change the registered title, an AI-use declaration, the DIONI steps. | Confirmed by you with "start". The draft is `final_week/email_secretariat_draft.md`. |
| 9 | Your patronymic for the title page. | Open. Needed by Day 5. |
| 10 | The AI may make these local commits: inside `thesis/`, the lock of your labels, the lock of the AI rater files, the Study 2b code, and section 16 of the lab notebook after your approval. It never pushes without your word. | Confirmed by you with "start". |
| 11 | The AI creates all parts of the text. You review the key parts. | Decided by you. |
| 12 | The extension form needs the supervisor's signature. Ask the secretariat first. Put the form in the handover e-mail on Day 7, unless the secretariat says that it cannot wait. | Confirmed by you with "start". |
| 13 | Gemini and GPT also rate the threat entries, with the same procedure as in the review: after your file is locked, two times each, with no file access. | Decided by you: yes. |
| 14 | The review is in two parts. Part 1 (the names in each requirement, letters P, N, G): you, Gemini and GPT. Part 2 (is the requirement supported by the documents, letters S, G, U): Gemini and GPT only. Reason: a third check showed that part 2 needs knowledge of the three products; a careful junior engineer would need 8 to 11 hours and would have to guess. | Decided by you on 14 November: "Both. I will do it, and the models will do it." No label existed. |

## 4. What decision 11 means

- The AI drafts each part. A different model checks each draft against the numbers file, the sources and the list of safe wording.
- The key parts that you review: both abstracts, the extended Greek abstract, Chapter 1, sections 6.5 and 6.6 with each figure and table, the three verdicts, the threats to validity, Chapter 7, and the AI-use statement.
- Chapters 4 and 5 and sections 6.1 to 6.4 are your study texts in Modules 2 and 3. You read Chapters 2 and 3 and the appendices for the first time in the full read on Day 6.
- The AI-use statement says exactly this: the AI drafted the text under your direction, and you reviewed it. Each AI draft and each of your changes is a separate commit, so a log shows what you changed.
- The defence is oral. The committee grades your answers and your work, not only the text. So the learning modules and the drills are not optional.

## 5. The week

### Day 0, Saturday 14 November: setup (about 4 hours left)
Done: the folder copy and the private GitHub repository.

You:
- Answer the open decisions (0.3 h).
- Read the summary of the university rules (0.5 h): `final_week/rules_summary.md`. It is outside the sealed folder and contains no Study 2 result.
- Read and approve the chapter outlines that the AI proposes (0.5 h).
- Changed on 14 November: you do not check the fact sheets line by line. Read the first page of `study2/story_check/corrections_summary.md` and approve the list (0.2 h). Do not edit the `stories.json` files. Do not open the `results` folders or the old review sheet.
- Prepare the labelling (0.3 h, can move to Day 1 in the morning): read `review_v2/names_rules.md` (one page).

AI and machine, in this order:
1. Draft the e-mail to the secretariat.
2. Write the analysis lock, the safe-wording file, the numbers file (a script checks it against the JSON files) and the list of banned claims.
3. Rebuild the review sheet. A second model checks that no arm cue remains. Write the rule that merges three raters, the scoring script, and the instruction text for the AI raters.
4. Propose the chapter outlines. They name the sections of Chapter 6 but give no rate, contrast or arm result. After your approval, create `thesis/` with the build script, the IEEE citation style and the authorship log.
5. Only then start the drafts of Chapter 4, Chapter 5 and sections 6.1 to 6.4.

Gate: the new sheet has no arm cue. The corrections list is approved. The outlines are approved.

### Day 1, Sunday 15: label blind, then learn the story (9 h)
You:
- Part 1 of the review (3 h): the six practice items with the answers (0.5 h), then your letter for each of the 60 requirements in two sittings (2.5 h). Then the AI commits your file and records its hash and time in the notebook. This is the lock.
- Module 1, the story and the audit (2.5 h): read the audit report, run the 41-character check on one old run and one new run, and tell the story aloud in 3 minutes.
- Run the tests T1 to T8 with the AI (1 h).
- Read and approve the dated note for Study 2b, and look at the difference between the prompts (0.5 h).
- Evening: the key is opened one time. Read the review result for the three raters (0.25 h).
- Drill and backup (0.5 h).

AI and machine, in this order:
1. While you label: the two code fixes with tests, the Study 2b build, the new test module for T8, the prompt check, and the second model's read of the prompt differences. Nothing from these jobs is shown to you before the lock.
2. After the lock: the AI raters, then the tests T1 to T8 with you, then the Study 2b note for your approval.
3. The analyses that need no model, into the sealed folder: the open screen for invented names, the coverage table, the sensitivity rows, the exact tests. The checks of drafts by a different model. The drafts of Chapters 2 and 3 with a quote table.
4. At 22:30 the AI starts the Study 2b run without you (about 3.7 hours), only if all seven conditions of section 6 pass. If one fails, the run moves to Day 2 at 22:30.

Gate: your labels are locked with proof. The AI raters are done. T1 to T8 pass. The Study 2b note was committed before the run started.

### Day 2, Monday 16: the pipeline and the code (8.1 h)
You:
- Send the e-mail to the secretariat (0.1 h). Morning quiz (0.2 h).
- Read the Study 2b result with the AI: which of the fixed sentences applies (0.4 h).
- Read and approve the dated note for the threat step (0.4 h).
- Module 2 (4 h): read code stops 1 to 7 with the exercises. Use Chapters 4 and 5 as your study text and note errors.
- Statistics, part A (1.5 h): paired design, the Wilcoxon test, the 0.0625 floor for 5 stories, d_z. Three exercises by hand.
- Word block (1 h): compare the MSc template with `template_diatrivis_dioni_en.docx` in `0 - Paperwork/regulations/`, and set the styles, the title page and the committee page from both. Build one real chapter and one Greek paragraph to PDF.
- Drill (draw the pipeline from memory) and backup (0.5 h).

AI and machine: draft section 6.5 (Study 2, Study 2b, one verdict for each research question, a table of run details) and section 6.6 (the review). Build the threat step (section 7): the prompts, the script with a strict check of each entry, its tests, the fixed generic table and the rating sheet. In the night, after Study 2b is complete, the threat run starts (about 1 hour). Make the figures. Build the demo kit. Write the user guide: it must say that the scripts, not the CLI, run the thesis configuration. Add dated correction notes to the notebook, a SUPERSEDED banner in HANDOFF, and the true test state in CLAUDE.md. Check Chapters 2 and 3 and their quote table with a different model, before Day 3. Get the extension form, and fill in your part by Day 6.

Gate: your pipeline drawing is correct. The Word route gives a correct PDF. The Study 2b result is in the notebook. If the run moved to the night of Day 2, you read the result on Day 3, section 6.5 keeps a marked placeholder, and the AI fills it and checks it on Day 3 in the morning.

### Day 3, Tuesday 17: statistics and the literature (8.7 h)
You:
- Morning quiz (0.2 h).
- Module 3 (4 h): per-story against per-run tests, Bonferroni, F1 and partial matches, the judge, kappa, pre-registration. Use sections 6.1 to 6.4 as your study text. Match one raw run by hand.
- Research block (1.5 h): read three papers (abstract, method, limits) and the AI summary of the fourth. Read the "how this work differs" paragraphs that the AI wrote, and say each one aloud.
- Rate the 72 threat entries blind (1 h). Then the AI locks your file.
- Module 5, part 1 (1.5 h): the four arms of Study 2, the stored passages, the fact sheets.
- Drill, backup and the mid-week gate (0.5 h). The evening is rest.

AI and machine: check sections 6.5 and 6.6 with a different model. Compute the checks of the threat step that need no rater, and keep them sealed until your ratings are locked. Then run the AI raters on the threat entries. Draft section 6.7 on the threat step. Build two tables: registered against delivered, and the thesis against the Baltes guidelines. At 22:00 the freeze starts: no run that calls a model or writes the vector store.

Gate: five written statistics answers are correct. You can say how your work differs from each of the three papers. Your threat ratings are locked. The cut-list decision is written.

### Day 4, Wednesday 18: Study 2 and the results (7.95 h)
You:
- Morning quiz (0.2 h).
- Module 5, part 2 (2.5 h): the prompt subtraction, code stops 10 and 11, Study 2b in two minutes. Make the results table yourself. Judge the list of invented-looking names.
- Review sections 6.5 and 6.6 with each figure and table (3 h). Check each number against the numbers file.
- Spot-check 10 citations of Chapters 2 and 3 against the quote table (0.5 h).
- First look at slides 15 to 18 with the new numbers (0.75 h).
- Read the results of the threat step, and answer five questions about it aloud (0.5 h).
- Drill and backup (0.5 h).

AI and machine: freeze the numbers file in the morning. Draft Chapter 1, Chapter 7, both abstracts, the extended Greek abstract, the glossary, the AI-use statement, the threats to validity, and the short protocols for the future-work items. At night a different model checks each of these drafts against the frozen numbers file and the safe-wording file, before your review on Day 5. Update the deck and extend the talk script to about 27 minutes. Build version 0.9: all chapters except 1 and 7.

Gate: the Chapter 6 numbers are final. Chapter 6 has three verdict lines. Version 0.9 exists as a PDF.

### Day 5, Thursday 19: limits and the key parts (8.1 h)
You:
- Morning quiz (0.2 h).
- Module 6 (2.5 h): sort the 12 claims into safe, caveat and never cite. Learn the three meanings of "hallucination" in this thesis.
- Review the key parts (3.4 h): Chapter 1 (3 pages at most), Chapter 7, both abstracts, the extended Greek abstract, the glossary, the threats to validity, the AI-use statement, and section 6.7 on the threat step.
- Assemble version 1 in Word with the AI and check the figures (1.5 h).
- Drill and backup (0.5 h).

AI and machine: correct what you marked. Night: a consistency pass on version 1 (numbers, cross-references, banned claims), the deck rendered from the frozen numbers, tests T1, T2 and T8.

Gate: PDF version 1 exists with all seven chapters and no placeholder. The AI-use statement matches the authorship log.

### Day 6, Friday 20: full read, deck, rehearsals (8.7 h)
You:
- Morning quiz (0.2 h).
- Read version 1 as an examiner (4.75 h). Read the key parts closely. Read the other parts against the consistency report. Mark only errors that block.
- Deck pass on the rendered deck (0.75 h).
- Two timed rehearsals and the first oral drill (2.5 h).
- Backup and fix list (0.5 h).

AI and machine: correct the errors and build version 2. Check Chapters 2 and 3 for copied text. Render the deck again. Test the user guide on a fresh clone (T9). Draft the one-page summary and the handover e-mail.

Gate: version 2 has no blocking error. Each timed run takes between 25 and 30 minutes. The drill score is 18 of 22 or more.

### Day 7, Saturday 21: proof, demos, package, handover (7.75 h)
You:
- Re-read only the changed paragraphs. Check the final PDF against the DIONI template that you set on Day 2 (1 h).
- Run and record the two demos, and print the threat table for one story. Test with Wi-Fi off (1.25 h).
- Mock examination: 25 questions, then the talk without notes (2.5 h). The questions include "show me a threat model" and "was it the documents or your instruction?".
- Check the summary, the e-mail and the user guide against the list of safe wording (1 h).
- Package and push (1.5 h). Send the e-mail (0.5 h), or schedule it for Monday morning. The e-mail carries the full text, the extension form, the option of a narrower title, and a note that the regulation needs the text 15 days before the defence.

AI and machine: the final build, a hash list of the package, and a "state at handover" block at the top of HANDOFF.

Gate: 20 of 25 questions correct. The package list is complete.

Total for Days 1 to 7: about 58.3 hours. At 9 hours a day the capacity is 63 hours, so about 4.7 hours are buffer. The week now holds two new runs. If a day slips, use the cut list at once. There is no free day. Lunch is one hour each day and work stops at 19:30.

## 6. Study 2b: documents and instructions

The question: did the documents make the models name real project settings, or did the instruction to cite them?

The design: the same 15 stories, the same stored passages, the same two models. Two things are switched on and off.

| | No instructions | With the "use and cite" instructions |
|---|---|---|
| No documents | Arm A (registered) | New arm I0 |
| With documents | New arm N1 | Arm B (registered) |

- N1 is the prompt of arm A plus the stored passages in a plain block.
- I0 is the prompt of arm B with the passages replaced by one fixed line.
- Drift check: arms A and B run one more time on the same night.
- N0 runs last: documents with each "cite" sentence removed, also from the system prompt. It gives a strict lower limit.
- Size: 330 generations, about 3.7 hours, with `qwen3.8:27b` and `gemma4:26b`. Order in the night: N1, the drift check, I0, then N0. Start: Day 1 at 22:30. Fallback start: Day 2 at 22:30. There is no later start, so the run ends before the Day 3 freeze.
- Code: a new script `scripts/run_study2b.py`, new prompt folders, and a new results folder `real_test_cases/study2b/`. The registered script, prompts, records and manifests are not touched. The run does not ingest documents, so it does not touch the vector store.

The tests, fixed before the run:
- K1 is N1 minus A: the effect of the documents. K2 is B minus N1: the effect of the instructions. K1 plus K2 is the registered B minus A.
- Each is tested for each model, with 15 stories, with the exact Wilcoxon test. There are four tests, so each must pass 0.0125.
- For each model, the share S is the mean of K1 divided by the mean of the registered B minus A. The sentences below need S to be in the same band in both models.

The sentences, fixed before the run:
- If S is 0.70 or more and K1 passes in both models: "the documents carry most of the gain".
- If S is below 0.40 and K2 passes in both models: "the instructions carry most of the gain; the documents were named mainly when the prompt demanded it".
- In each other case: "mixed", with both shares.
- I0 minus A is reported as a description. If it is 0.05 or less in both models: "the instructions alone produced almost no documented names".
- Drift: if the repeat of B differs from B by more than 0.08, or the repeat of A from A by more than 0.05, the contrasts for that model are called indicative.

Conditions before the first generation:
1. A hash list of each registered Study 2 file is saved.
2. Your 60 labels are locked.
3. The prompt check passes, and a second model has read the prompt differences and found no hidden instruction.
4. The 30 stored contexts (15 stories for each of the 2 models) are verified. None has 41 characters.
5. A small run of one story into a scratch folder passes. Nobody reads the generated text.
6. The dated note (section 16 of the lab notebook) is committed with your approval.
7. The Ollama version and both model versions equal the registered manifests, or the difference is written in the note before the run. T5 to T8 have passed. No other script that calls a model or writes the vector store is running. A dry run writes nothing. The run stops itself after 5 hours, and the analysis uses complete arms only.

What the note must say: this run breaks the rule "no new inference after 6 November". The audit of 14 November caused it, not the size of any result. It runs one time. It is reported whatever the result. Its unit is 15 stories for each model, because 5 stories cannot pass a test.

If the run has not started by Day 2 at 22:30, the note gets a dated "not run" line, and the thesis keeps the wording of finding 3.

## 7. The threat agent mapping step

The question: your title says threat modelling. What does the thesis deliver for it?

What was promised: the registered plan has one threat item, "threat category mapping". In the first meeting the supervisor described a mapping of threat agents with their capabilities, as an add-on that can feed a risk assessment. The code has had the structure for it since December. Only the prompt was missing.

What the tool produces: for each user story, a short list of threat agents. Each entry has four fields from closed lists: the category of the agent, the access route, a capability level (three levels), and a relevance rank from 1 to 5. A second step links each entry to the requirements that address it.

The name: "threat agent mapping step". The thesis does not call it a threat model. It does not use the words "likelihood", "risk assessment" or "validated" for it.

What it is not: it has no system diagram with trust boundaries, no threats for each element of a system, no designed response for each threat, no risk value, and no check against real attacks. Chapter 1 and Chapter 7 say this in one paragraph.

The run:
- The 15 stories, the two models, 3 repeats: 90 threat calls. A threat call gets the story, the system context and the stored passages. It does not see the requirements, so it cannot copy them.
- Then 30 link calls on the first repeat. The other model family makes the links. Then 15 control calls, which link the entries to the requirements of a different story.
- About 135 calls and about 1 hour, in the night of Day 2, after Study 2b is complete.
- New files only: `scripts/run_threat_mapping.py`, `data/threat_prompts/`, `real_test_cases/study2_threat/` and one new test file. No registered file changes.

The checks, fixed before the run:
1. Structure: each entry must use the closed lists. A wrong value is counted as invalid. It is never replaced with a default.
2. Stability: the three repeats for one story must agree with each other.
3. Story fit: the lists for one story must agree more with each other than with the lists for other stories of the same project. If they do not, the model gave one generic list for each story, and the step fails.
4. Model agreement: how much the two models agree.
5. Link control: if links to a wrong story are more than half as frequent as links to the right story, the links are not reported as a result.
6. Rated sample: 72 entries from 9 stories. For each story: 3 entries from each model, 1 entry from a fixed generic table, and 1 entry from a different story. You rate each entry blind: specific and plausible, generic, or wrong. Gemini and GPT rate the same entries after your file is locked, and the thesis reports the agreement. The generic table is written and committed before the run.

The sentences, fixed before the run: one for a pass ("stable across repeats, and more specific to the story than a generic table") and one for a failure ("a generic list, not better than a checklist"). A failure is reported with the same weight as a pass.

Your part: about 3 hours. You approve the note on Day 2 (0.4 h). You rate the 72 entries on Day 3 (1 h). You read the result and answer questions on Day 4 (0.5 h). You review section 6.7 on Day 5 (0.4 h). The mock examination on Day 7 has three questions on it.

Conditions before the first call:
1. Study 2b is complete.
2. The dated note (section 17 of the lab notebook) is committed with your approval. It holds the lists with their sources, each threshold, each sentence, and the statement that the step was added in the final week, after the main results were known.
3. The prompts and the generic table are committed, and their hashes are in the note.
4. A second model has opened the two standards behind the lists: NIST SP 800-30 for the agent categories, and CVSS for the access routes. If one cannot be verified, the note names no standard.
5. All 485 tests and the new tests pass. A small run of one story for each model passes.
6. Your answer to decision 13 is recorded.

If the run cannot start by Day 3 at 06:00, the note gets a dated "not run" line. Then the thesis says that threat modelling was not built, and the handover e-mail asks to drop the words from the title.

## 8. The review: two parts

Changed on 14 November in the evening (decision 14), before any label.

- **Part 1, the names (you, Gemini and GPT).** File: `review_v2/names_sheet.md`. Each of the 60 requirements has a small table of the technical names in it. The table says for each name: is it a name of the product or a standard name, if a search found it (found or not found, not the place of the find), and if the story or the system description holds it. You give one letter: P (it uses names of the product, and each exists), N (it uses a name that the search did not find), G (it uses no name of the product). The rules are in `review_v2/names_rules.md`, one page. You do not judge if a requirement is correct.
- **Part 2, the support (Gemini and GPT only).** File: `review_v2/review_sheet.md` with the evidence files. The letters are S, G and U. No human does this part. The thesis says in each sentence about part 2 that no human expert checked these labels.
- **Order.** You try the six practice items first (`names_practice.md`, then `names_practice_answers.md`). Then you give your 60 letters. Your file is locked with a commit and a hash. Then the AI raters run both parts, two times each. The sheet and the rules go in the prompt, with no file access (the exact steps are in `review_v2/ai_rater_procedure.md`). Each rater file is locked before the key is opened. The key is opened one time.
- **What leaves your machine:** the 60 requirements, the stories, the fact sheets, the tables of names and excerpts of public documentation. The messages hold no name and no personal data. Corrected on 14 November after a check of the two rater commands: the commands run under your own Google and OpenAI accounts, and they add their own system text to each call. That text holds the name of your user account on this Mac (`georgeg`) in file paths.
- **The report.** Part 1: the rates of P, N and G for each arm with your letters, the agreement (kappa) for each pair of raters, and the items from Gemma and from Qwen in separate rows, because Gemini and Gemma come from the same company. Part 2: the rates for each AI rater and the agreement between the two.
- **The wording.** Part 1: "one human rater and two AI raters". Part 2: "two AI raters and no human rater". The registered promise of validation by 2 to 3 security professionals is "not delivered". No other rater is added after the key is opened. If a human colleague labels later, those labels go in an appendix as an addendum, and they are not merged into the main result.

## 9. The learning track

| Module | Day | Hours | You prove it when you can |
|---|---|---|---|
| 1 The story and the audit | 1 | 2.5 | Tell the story in 3 minutes, with "0.7", "41 characters" and "1,278" |
| 2 The pipeline and the code | 2 | 4.0 | Draw the four stages from memory and name the file for each |
| 3 Evaluation and statistics | 2 and 3 | 5.5 | Explain why 0.0625 is the floor for 5 stories and not "almost significant" |
| 4 The review labels | 0 and 1 | 0.8 | Explain the letters P, N and G, and get the six practice items right |
| 5 Study 2 and Study 2b | 3 and 4 | 4.0 | Draw the six-cell table from memory and explain the 2 by 2 table in two minutes |
| 6 Limits and honest claims | 5 | 2.5 | Say two safe claims, three caveats, and four things Study 2 does not show |
| 7 The talk and the answers | 6 | 2.5 | Give the talk in 25 to 30 minutes |
| 8 Mock examination | 7 | 2.5 | Answer 20 of 25 questions without notes |
| 9 The tool: tests and demos | 1 and 7 | 2.25 | Start the tool, run demo A, and explain each printed line |
| 10 The threat agent mapping step | 2, 3 and 4 | 1.9 | Say in two minutes what it produces, how it was checked, and what a full threat model needs beyond it |

- Each day starts with a 10-minute quiz on the days before, and ends with a drill.
- The podcast is optional, for breaks and walks: ep01, 02, 05, 06, 07 on Days 0 and 1; ep08 on Day 2; ep04 and 09 on Day 3; ep10 and 11 on Day 4.
- Honest note: the study guides estimate 20 to 23 hours for code and statistics. The plan gives about 13.5 focused hours. If a drill fails, the buffer goes there first.

## 10. The research pass

- Literature: 81 verified sources. Chapters 2 and 3 cite 30 to 40. Chapter 3 starts with the search method and has a short section on threat modelling with language models. The citation style is IEEE numeric.
- The three papers that you read on Day 3: Lian 2025 (F2SRD, the closest prior system), the SANER 2026 paper on RAG for security requirements, and Baltes 2025 (guidelines for studies with language models). The AI gives you a 10-minute summary of Goodman 2016 (what reproducibility means).
- Your own data, with no model: an open screen for invented names, a coverage table (it explains why the whole corpus helped on Bitwarden only), sensitivity rows, exact tests with one fixed method, and the 20-cell F1 table made again from the JSON files.
- Two small model runs: Study 2b and the threat step.
- Not this week: the renamed-identifier control, a replication on new stories, the content judge, a full threat model with a system diagram. Chapter 7 names them as future work, each with a short protocol in an appendix.

## 11. Tests: what "successful" means

| Test | State on 14 November | Target | When |
|---|---|---|---|
| T1 Fast unit tests | 452 pass | Stay green after each change | Day 1, then each night |
| T2 CLI tests | 33 pass | Stay green | Day 1, then each night |
| T3 `secreqgen --help` | Crashes | Works. The test fails if it crashes again | Day 1 |
| T4 Retriever default | 0.7 in the class | 0.4, a warning when no chunk passes, a new fast test | Day 1 |
| T5 Slow retrieval regression test | Not run | Passes, log saved | Day 1 |
| T6 Integration tests with Ollama | Not run | Pass with 0 skipped | Day 1 |
| T7 Small end-to-end run | None | One story through the Study 2b script into a scratch folder. No context of 41 characters. The registered results keep their hashes | Day 1 |
| T8 Analyzer regression | Not run | The new test module gives the registered means and the known p-values | Day 1, then each night |
| T9 Fresh clone | Not run | The user guide works on a clean copy | Day 6 |

The logs go to `thesis/evidence/` and into a table in Chapter 5.

## 12. Presentation material and demos

- Slides: correct S15 to S18, B9 and B10. Report C minus B first. Add the 2 by 2 table of Study 2b. Add one slide and one backup slide for the threat step. Extend the script from 20 to about 27 minutes. The cover says "date to be set".
- Three figures for both thesis and deck: the pipeline, the per-story lines for B minus A, and the 2 by 2 result of Study 2b.
- Handouts: the one-page summary, a "show me where" table (claim, file, line), and a question sheet with 22 written answers plus the 15 hardest questions from Opus.
- Demo A, the audit in 30 seconds: one old run prints 41 for each story, one new run prints real sizes. No model. The talk shows its recording.
- Demo B, the 2 by 2: the prompts of arms B and N1 for one story side by side, then the result table.
- For the question "show me a threat model": a printed threat table for one story, with the closed lists and the checks. No live run.
- Each demo has a screen recording. No live generation in the talk.

## 13. Rules

1. Blinding: until your labels are locked, do not open the records, the key, the sealed folder, slides 16 to 18, the section 6.5 draft, section 15 of the lab notebook, the `analysis_*.json` files, or the Study 2 lines at the top of HANDOFF. The AI prints nothing that shows which arm made a requirement, also not in test output.
2. One experiment script at a time. Never run `run_study2.py` again, not even with `--dry-run`. After Day 3 at 22:00: no run that calls a model or writes the vector store.
3. Only post-audit numbers. The JSON file wins over the numbers file, and the numbers file wins over a draft. One analysis method is fixed in `thesis/analysis_lock.md` before any results text.
4. A different model checks each AI draft before you read it.
5. The scoring key does not move: the stories and fact sheets stay as run.
6. Each AI draft and each of your changes is a separate commit.
7. If a review takes 1.5 times its block, stop, list the open errors, move on.
8. Stop work by 19:30. Back up each evening. The Day 3 evening is rest.
9. No step waits for the supervisor or the secretariat.
10. The AI commits only where you allowed it, and it pushes only on your word.

## 14. Cut list, mid-week gate, minimum package

Already cut: the renamed-identifier control, the replication on new stories, the content judge, a full threat model with a system diagram, the threshold-scores demo, the prompt-subtraction demo, bootstrap intervals, lint clean-up, README polish, appendix polish, and each change to `run_study2.py`.

When a day slips by more than 1.5 hours, cut in this order:
1. Your rating of the links in the threat step. The rated threat sample shrinks from 72 to 48 entries.
2. Arm N0 in the text, and the coverage figure. Keep the tables.
3. Chapter 3 shrinks to 3 pages and Chapter 2 to 5 pages.
4. Statistics group B and code stops 10 and 11 become a 15-minute AI briefing each.

Never cut: the backup, the blinded review and its lock, the analysis lock, the machine check of drafts, the full read, the rehearsals, the drills.

Mid-week gate: on Day 3 in the evening, compare progress with the gates and write the decision.

Minimum package, if the week fails: the thesis PDF with all chapters in a lean form, the review, the deck with real numbers, the demo A recording, and the handover e-mail.

## 15. Models for the week

| Model | Job |
|---|---|
| Haiku | Sweeps: numbers against the numbers file, citation keys, placeholders, banned claims, paths |
| Sonnet | Drafts of Chapters 2 to 5, scripts, figures, deck updates, the demo kit |
| Opus | Drafts and checks of Chapters 1, 6 and 7, statistics, the examiner in your drills |
| Fable | Orchestration, the daily gate, final decisions with you |
| Gemini 4 Argon and GPT | AI raters for the review and for the threat entries. Nothing else |

## 16. Files

- `MASTER_PLAN_2026-11-14.md`: this plan.
- `final_week/rules_summary.md`: the university rules in short. You can open it at any time.
- `final_week/reports/_sealed/`: the agent reports, the curriculum, the list of 81 sources, the stress tests, the designs for the extra study. Sealed until your labels are locked.
- `0 - Paperwork/regulations/`: the thesis regulation, the programme regulation and the DIONI templates from the public pages.
- Made during the week: `thesis/` (chapters, numbers file, analysis lock, safe wording, evidence, authorship log), `real_test_cases/study2b/`, `real_test_cases/study2_threat/`, and sections 16 and 17 of the lab notebook.
