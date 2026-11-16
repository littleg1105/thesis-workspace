
================================================================================
## JUDGE:TIME_DEPENDENCY

PLAN: UNDERSTANDING FIRST | score 5
 FATAL:
  - Dependency error on the review sheet. The sheet is rebuilt on Day 2 (after the freeze) but story re-runs happen on Night 2. A re-run changes records, so the sampled 60 items and review_key.json go stale. The colleague gets the sheet on Day 3 and the author labels on Day 4. A rebuild after the first label is forbidden. If even one story changes, the blind review is void or restarts. The cap of 3 re-run stories makes t…
  - The tail of the week is overloaded and has no slack in front of it. Days 2 to 5 are all at 9.0 h with 0 h free. The label step and unblinding only finish on Day 4. Ch 1, Ch 7, the abstracts and the front matter are drafted on Day 5, reviewed on Day 6, and Word assembly, consistency pass, rehearsal 1 and a mock defence all sit on the same Day 6. The AI must apply author edits between review and assembly on that day. O…
  - No backup of the new thesis/ folder until Day 6. Day 1 copies only study2/ and presentation/. Five days of AI drafts and the author's labels exist in one copy on a machine whose root repo has no remote.
 WEAK:
  - Same-day draft then review. Ch 6.1 is drafted and reviewed on Day 1. Ch 6.2 to 6.4 are drafted and reviewed on Day 3. Ch 6.5 and 6.6 are finished and reviewed on Day 4. No time is left for a machine fact-check before the author reads. A wrong number (the RFC 9106 type of error) would reach the author unchecked.
  - Learning blocks are shorter than the study guides they cite. Code reading totals about 6.75 h (including about 0.3 h of podcast). The code-path report sets 8.5 h as the minimum for the 8 high-risk stops. Stops 1 to 3 get 1 h against 2.75 h. Stops 10 and 11 get 0.75 h against 2.75 h. Statistics learning is about 6.5 h against 11.…
  - Podcast time sits inside blocks that were already tight. Day 1 has 114 min of audio in a 2 h block. Day 3 puts ep09 plus concepts, exercise E5 and a hand count into 1.5 h. Day 5 puts ep10, about 400 lines of notebook, the corrections file and a 12-claim classing into 1.5 h.
  - Rehearsals: Day 6 has 'rehearsal 1' and Day 7 has 'rehearsal 3'. Rehearsal 2 does not exist. The 'never cut: three rehearsals' rule cannot be met.
  - Demos get 1.5 h on Day 5 plus 0.75 h on Day 6 for four demos and their recorded fallbacks. The demo report estimates about 24 h of preparation and 2.5 h for recordings alone. Most of that is AI work, but the author still has to run, check and record.
  - Appendices A to F are drafted by AI but are never reviewed by the author in any block.
  - Review load is tight on some days. Day 5 has 1.5 h for the limits text plus Ch 2 and Ch 3 (about 12 pages with claim checks). Day 6 has 2 h for Ch 1, Ch 7, both abstracts, the front matter and the Greek abstract edit. At 10 pages an hour these fit only if there are no error loops.
  - Colleague kappa arrives after the Day 5 evening cut-off. S17, Ch 6.6 and the deck must then change on Day 6, after rehearsal 1 may already have run on the older deck. Unblinding is described as one step but kappa is a second step later.
  - Analyses that read fact sheets (the coverage table) run on Night 1, before the Day 2 freeze. They need a re-run after the freeze. The plan only re-runs the analyzer.
  - Night 1 is wasted for model work, and Night 2 stacks story re-runs, control and judge (about 4 h). It fits, but only if the order is right.
  - The 'one unblinding' rule is not defined for how to merge two reviewers' labels into per-arm rates when they disagree.
 BEST:
  - Learning blocks are separate from review blocks, so learning time is not counted twice (about 22 h LEARN against about 10.5 h WRITE-REVIEW).
  - Daily oral drill with a pass rule: a block counts only after its drill passes. This enforces real understanding.
  - Sealed folder _sealed/ for machine outputs. The author does not open it before the labels are saved.
  - Day 3 Word spike with a real chapter (Ch 6.1) early, plus a hand-fix list.
  - Podcast ep01 to ep07 as a Day 1 orientation with a teach-back line per episode, treated as orientation and not as a source.
  - Downloading the DIONI template on Day 1 and comparing it in Word on Day 6.
  - Explicit stop rules: never work past 10 h, cut list in strict order, no new model run after Night 3.

PLAN: DELIVERABLE FIRST | score 7
 FATAL:
  - No flaw that ends the week by itself. The dangerous items are conditional. (1) Day 1 carries about ten parallel AI jobs and a 2.5 h freeze by the author. The sheet pack must go to the colleague at 17:00 after the freeze and the AI rebuild. If that slips, the colleague loses a day and the Day 3 18:15 unblinding either waits or goes single-reviewer. The plan has a fallback, so this is a delay and not a failure. (2) The…
 WEAK:
  - Learning time is partly counted twice. Day 2 (3.25 h), Day 3 (2.5 h) and Day 4 (1.25 h) are tagged WRITE-REVIEW but also serve as code reading for stops 1 to 11. Real code reading is about 4.5 to 5 h against the 8.5 h minimum in the code-path report. Statistics learning is about 5.25 h against 11.5 h in the guide. Group C plus t…
  - No scheduled machine fact-check between draft and author read. The plan relies on lint, numbers.md, a citation-key check and a second-model ID check. It does give a lag of at least one day between draft and review for every chapter, which is a real strength. A claim-level check (numbers, file:line, ledger wording) is still not s…
  - Day 3 spot-check of refs is 1 h for 15 random items, all of the must-read five, and a careful read of Goodman and Bean. That is about 2 h of work. Ch 3 claim checking then repeats on Day 4 in 1.25 h for about 14 pages with Ch 2.
  - Day 4 is heavy: 2.5 h for Ch 6.5, Ch 6.6 and every number on every figure.
  - Word route: the plan gives about 0.75 h on Day 1, 0.5 h on Day 4 and 2 h on Day 5. The thesis report budgets about 4.5 h in all. It does leave Days 6 and 7 as buffer, which is better than Plan 1.
  - Appendices A to F, bibliography, Baltes table and lint results get 1 h on Day 5. Appendices with prompts, stories and tables may be 20 pages or more.
  - Demo preparation: the author runs and records four demos in 1.75 h plus 1 h. The AI builds the kit. The demo report's 24 h estimate shows the real cost is high. The plan's cut list handles it, but demo 3 (pre-test) is on the second cut list while it is also in the Day 6 plan.
  - Inconsistent night rule: freeze is 22:00 on Day 3, but the 'night slot for a failed control or judge re-run' is after 22:00.
  - Backups are 'daily' in the decisions but appear as tasks only on Days 1, 6 and 7.
  - The DIONI template is requested by e-mail and its comparison is not scheduled. It is on a public page and can be downloaded on Day 1.
  - Day 1 LEARN of 2.25 h includes about 32 min of podcast, the claim ledger, the top of a 347-line HANDOFF, notebook lines 1380 to 1560 and a 10-question quiz. Tight.
  - Week is 7 days with no rest day at 8.25 to 8.5 h. Fatigue is a risk in the label sittings and in the Day 5 to Day 6 proof reading.
 BEST:
  - Dated critical path: freeze and sheet rebuild on Day 1, send to colleague Day 1 17:00, own labels Day 2 morning, colleague cut-off Monday 18:00, single unblinding Day 3 18:15. The results chapter, figures and deck then follow with 4 days of room.
  - Day-lag review: every chapter is drafted at least one day before the author reads it.
  - Word assembly on Day 5 with a v1 PDF, then v2 on Day 6 and a final on Day 7. This leaves a two-day buffer for Word problems.
  - Unallocated time is spread (0.5 to 0.75 h on most days, 3 h on Day 7) and the longest day is 8.5 h.
  - Rule for story edits: no story-text edits, fact-sheet edits only for factual errors, logged and reported both ways. This keeps the review sheet valid.
  - Control addendum written and dated before the run. Control output sealed and read only at unblinding.
  - Two timed rehearsals on Day 6 and a notes-free final on Day 7. Oral drills with scores (18 of 22, then 20 of 22).
  - Copy of the intel reports from /private/tmp into thesis/study_pack/ so they persist.
  - Demo policy: no live generation in the 20-minute talk, recorded fallbacks, separate vector store folder.

MISSING FROM ALL:
 - The capacity assumption. Both plans use 7 days at 9 h (63 h). A normal full-time week is about 40 h. Neither plan states which one the author means, and neither gives a version for 5 days. If it is 5 days, about 15 to 17 h must go: judge, control, demos 2 to 7, Ch 3 depth, appendix polish, deck backup slides.
 - A machine fact-check gate between every AI draft and the author read. Needed: a Haiku sweep of numbers against numbers.md, a Sonnet check of file:line cites and ledger wording, then the author reads. Neither plan prices this or schedules it.
 - A second read after fixes. Each review makes an error list. Nobody re-reads the fixed text. Add a short diff-only re-read of changed paragraphs.
 - A rule to merge two reviewers' labels into per-arm rates when they disagree. Without it, Ch 6.6 and S17 have no single number.
 - A hash or timestamp proof of blinding (labels file saved before any arm-labelled file opened). Plan 1 has timestamps in a gate. Plan 2 has a key hash. Neither joins the two into one logged check.
 - A decision rule for a story-text error found at freeze time (re-run before the sheet rebuild, or accept as a limit). Plan 1 gets this wrong. Plan 2 only forbids edits.
 - A table of which analyses read fact sheets and must re-run after the freeze (coverage, analyzer, figures, numbers.md).
 - Real figures for time per learning topic. Both plans cut learning to about half of the study-guide estimates (code about 7 h of 11.5 h, statistics about 5 to 6.5 h of 11.5 h). The week plan should say that the AI-made code tour and the drills replace the missing hours, or add the time.
 - An hour budget for demo building and recording that matches the demo report (about 24 h for the full set). Both plans mix 'AI builds' and 'author runs' without a number for author verification.
 - A Word spike at full scale on Day 1 with a real chapter, a Greek abstract and the caption lists. The thesis report budgets about 4.5 h for Word. Both plans give 3 to 3.5 h.
 - Front-matter facts the AI cannot know (committee names and ranks, defence date, AI-use statement) are asked late. Ask on Day 1.
 - A mid-week replan gate (Day 3 evening) with a written yes or no on the cut list. Plan 2 has triggers but not a scheduled gate.
 - A rest or light block. Neither plan has a rest day or a protected evening during a 56 h week.
 - One consistent note of the latency conflict and test count conflict in a table the AI must close before Ch 5 and Ch 6.5 are drafted (A 40, B 40, C 48, D 68 s per generation against 64, 70, 77, 397 s per story; 437 against 485 tests).

RECOMMENDED SYNTHESIS: Use Plan 2 as the spine and add Plan 1's learning rules.

Order: Day 1 freeze stories, rebuild sheet once, send to colleague 17:00, back up. Day 2 label 60 items. Day 3 18:15 unblind once. Day 4 results chapter and figures. Day 5 Word v1. Day 6 v2, deck, two timed rehearsals. Day 7 final, send.

Fixes:
1. Forbid story-text edits. If one is found, re-run before the sheet rebuild or state it as a limit.
2. Add a machine fact-check pass between each draft and the author. Keep a one-day lag.
3. Keep LEARN blocks separate from REVIEW blocks. Add 1.5 h a day by cutting the judge, demos 5 to 7 and Ch 3 depth. Keep daily drills that must pass.
4. Run the Word spike on Day 1 with a real chapter. Download the DIONI template that day.
5. Back up thesis/ every evening.
6. Define a rule for reviewer disagreement.
7. Ask the author whether the week is 5 or 7 days. For 5 days, use the cut list now.
8. Hold a Day 3 evening replan gate.

================================================================================
## JUDGE:EXAMINER_COMPLETENESS

PLAN: UNDERSTANDING FIRST | score 6.5
 FATAL:
  - None that stops the week outright. The nearest is the thin presentation block: about 5 author hours across the week, one timed rehearsal on Day 6, and Day 7 says 'Rehearsal 3' although no rehearsal 2 is planned.
 WEAK:
  - Backup is weak. Day 1 copies only study2/ and presentation/. The new thesis/ folder has no copy until Day 6, and the root workspace (no remote) is not copied on Day 1.
  - Colleague gets the review sheet on Day 3 with a cut-off on Day 5 evening. That is only about 2 days for 3 to 4 hours of work, so kappa is unlikely.
  - Research pass is thin for a defensible Related Work chapter. Six papers get abstract, method and limits reading on Day 5, and Ch 2 and Ch 3 get 1.5 h of review together. The author may still not answer 'how does this differ from F2SRD or the SANER 2026 paper'.
  - No threat-modelling literature is planned. The scope-out is decided on Day 5, late. Registered promises (expert validation of 2 to 3 professionals, LangChain, Llama 3 and Mistral, 10 projects) are not collected in one deviation table.
  - Does not state that the author is both labeller and a person who knows the hypotheses. Does not map the thesis onto Baltes 2025 or the Empirical Standards, which an examiner may use as a checklist.
  - ASVS 4.0 versus 5.0 mismatch is not mentioned.
  - Demo work is small (1.5 h on Day 5). The demo kit is written by the AI and only run, not explained by the author.
  - 'Run successful tests' means unit tests plus the analyzer. No end-to-end smoke run of the pipeline is planned.
  - Authorship and AI-use disclosure is listed only as a fact to supply. No plan for the examiner question 'how much did you write'.
  - Plan assumes 60 to 70 body pages. No university file gives that range.
 BEST:
  - Order by learning dependency and end each day with an oral drill. A learning block counts only after its drill passes. This is the best proof of understanding in any plan.
  - Run the audit yourself: the 41-character one-liner on one pre-audit and one post-audit file, plus the offline demo.
  - Sequence of nights is correct: story re-runs first, then control, then judge after ollama stop. No collision.
  - Story freeze on Day 2 before the review sheet is rebuilt, and a sealed folder for AI outputs until labels are saved.
  - Day 1 downloads the DIONI template and Day 6 compares the thesis with it.
  - Explicit cut list and stop rules, and Day 7 reserves 4 free hours.
  - Decisions.md with defaults so nothing waits for the supervisor, secretariat or colleague.

PLAN: DELIVERABLE FIRST | score 7.5
 FATAL:
  - None that stops the week outright. The nearest is a night-job clash. The judge runs Night 1, before the story-edit re-runs that the plan allows 'before Day 2 night'. A re-run story would then be judged on stale records, or two model jobs would overlap.
 WEAK:
  - Understanding is passive. Code stops 1 to 3 get about 1.25 h and stops 6 to 11 are 'review the AI draft against the code'. The author may not be able to answer a hard question on the pipeline, even with exercises and quizzes.
  - Research pass is thinnest here: abstract skim of five papers on Day 1 and a 1 h spot-check on Day 3. No plan to read any paper for the author's own related-work answers. No threat-modelling sources.
  - Day 1 is overloaded (about 8.5 h) and the colleague pack is due at 17:00, which depends on the freeze and the sheet rebuild finishing in time.
  - Colleague has Monday 18:00 as cut-off, about 2.5 days. Better than Plan 1, still tight.
  - The DIONI template is asked of the secretariat but not downloaded from the public page, and there is no step that compares the final PDF with it.
  - Backup is 'daily' in the decisions but only Day 1 and Day 6 appear as blocks. No private remote is forced.
  - Demo policy is split: no live generation in the talk, but definition of done asks for a live gemma4 run. Fine for Q&A, but unclear.
  - No stated plan for the AI-use or authorship question beyond a Q&A drill and a statement in Ch 7.
  - No end-to-end smoke run of the pipeline. 'Run successful tests' is unit tests, analyzer regression and demos.
 BEST:
  - Dated days with clock times and gates that can be checked.
  - Author labels on Day 2 morning and unblinds once on Day 3, with the key hash recorded. This gives the longest time for colleague labels.
  - Appendix table mapping the thesis to the eight Baltes guidelines (met, partly met, not met), plus the Ch 7 sentence that registered dataset, models and expert validation changed.
  - Ask the secretariat one e-mail on Day 1 (English text, DIONI, defence, AI declaration, title) and do not wait.
  - Word spike early: save the .doc as .docx on Day 1, test on Day 2 and Day 4, assemble Day 5, so there is a buffer.
  - Three timed rehearsals, two oral drills of the 22 questions, notes-free final test, offline readiness check, recorded demo fallbacks on two disks.
  - Fresh-clone test of the user guide, SHA-256 package manifest, state-at-handover block in HANDOFF.md.
  - Rule that numbers.md wins over drafts and the JSON wins over numbers.md, with a lint for [__], '1 of 20', 'Path A' and em-dashes.

PLAN: THIRD PLAN (not present in my input; only two plans were sup… | score 0
 FATAL:
  - The text of the third plan was missing from the audit input, so it was not audited.
 WEAK:
 BEST:

MISSING FROM ALL:
 - A registration-versus-delivery table. The title promises threat modelling, the plan promised 2 to 3 security professionals, LangChain, Llama 3 and Mistral, ten projects and a week-24 deadline that has passed. Plan 2 has one sentence in Ch 7. An examiner will want a full table with the reason for each change.
 - A threat-modelling related-work paragraph with verified sources. The research pass has no threat-modelling results, so the scope-out has nothing to stand on.
 - An authorship and AI-use plan. Most chapters are AI-drafted. The examiner will ask what the author wrote, checked and understood. A short disclosure text and a log of author checks are needed.
 - An end-to-end smoke test of the tool the author can run alone: one model, one project, n=2, with the retrieval-length check. The request says 'run successful tests'.
 - Hard-question proof for the research pass. The author should write, in his own words, 6 to 8 'how my work differs' answers and be quizzed on them. Neither plan makes that a gated drill.
 - A plagiarism and similarity check and a citation-style decision. No file fixes a style, so pick one numeric style and say so.
 - A check that the human-review design matches what the thesis will claim. The author is both labeller and informed about the hypotheses, the sample is about 15 to 20 items per arm, and the key stays closed. State this limit and use intervals.
 - A defence-date fallback. Both plans leave '[defence date]' open and assume the supervisor package goes out on Day 7. Neither says what happens if the date or the deadline is sooner or has passed.
 - A copy of the whole root workspace (2.7 GB datasets, the single-copy May work, the untracked deck) to a second disk plus a private remote, on Day 1, with a re-copy each night.
 - A named list of what to say when the second reviewer never answers. Neither writes the Ch 6.6 single-reviewer text early.

RECOMMENDED SYNTHESIS: Use Plan 2 as the spine and add the best of Plan 1. Keep the dated days, the Day 2 morning blind review, the single unblinding, the Baltes table, three timed rehearsals and the fresh-clone test. Fix the night order from Plan 1: story re-runs, then the control, then the judge after ollama stop, with the freeze at the end of Night 3. On Day 1, copy the whole root workspace, not only study2/, and re-copy each night. Download the DIONI template on Day 1 and compare the PDF with it on Day 6. Replace passive code review with Plan 1's drills: trace one story through the code without notes, and pass each concept aloud before moving on. Add a 2 to 3 hour research block on Day 3 or Day 5: read six papers, write 'how my work differs' answers, and drill them. Add threat-modelling sources. Add a registration-versus-delivery table, an AI-use disclosure and author-check log, and a one-story, n=2 smoke run. Write the single-reviewer text for Ch 6.6 on Day 2, not at the end.
