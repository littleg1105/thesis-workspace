PRINCIPLES
 - Order by dependency. First the story and the audit, then the code, then the statistics, then Study 2, then limits, then the defence. Each step needs the one before it.
 - Retrieve, do not re-read. Every day starts with 10 minutes of questions from earlier days, answered aloud or on paper before you look at any file. Weak answers go back on the next day's list.
 - Learn by doing something small. Each module has one safe exercise: a one-line check, a hand calculation, or a short offline demo. Never run scripts/run_study2.py, even with --dry-run, because it overwrites manifest.json in the finished resu…
 - Prove it without notes. Every module ends with a teach-back aloud, five written answers, or a one-page diagram from memory. If you cannot do it, the module is not done.
 - Pair every module with a chapter draft on the same topic. When you review that chapter, you practise the same facts. Review it with the question 'could I defend this sentence aloud?'.
 - Protect the blinding. Finish the blinded 60-item human review before you open any arm-labelled Study 2 output (records.jsonl arm fields, per_story arm tables, the notebook section 15 cell tables, and slides 16 and 18 with numbers). Until th…
 - Use audio for low-effort time. Play podcast episodes during meals, walks and breaks, and use desk time for reading, doing and proving. The podcast retells the story. It does not replace the files.
 - Trust the JSON files over the notebook where they differ. Section 9 of the lab notebook has stale counts. The right figures are 0 of 20 per-story cells significant, 8 of 20 per-run before correction, and 3 after Bonferroni. Also, the tests …
MODULES

 M1 The story and the audit | 2.5h | day 1
   GOAL  : Tell the whole thesis in order, and explain the 0.7 threshold bug, the 41-character fallback and why repeatable results were not valid. Know the three research questions and what the tool is meant to do.
   LISTEN: Podcast ep01 (Two ideas and a plan, 16.5 min), ep02 (Five days in December, 15.2 min), ep05 (It depends, 15.9 min), ep06 (Swap the model, 15.1 min) and ep07 (Forty-one characters, 17.1 min). About 80 …
   READ  : 1) coded_project/secreqgen/docs/RAG_RETRIEVAL_AUDIT_2026-05-19.md lines 12-33, 76-90, 136-157, 184-200. 2) podcast-so-far corrections.md lines 9-23 and 36-40 (two thresholds, per-story test, three meanings of 'hallucination'). 3) docs/HANDOFF.md lines 1-120 only (lines 1-347 are current, the rest is history). 4) presentation/chair_rulings.md item 8 (R8, the two thresholds). Skim, do not study, the first third of the …
   DO    : Run the one-line length check from the project CLAUDE.md on one pre-audit run_001.json and one post-audit *_winning_* run_001.json. Note the 41 values against the real sizes. Then find both threshold values in src/secreqgen/config.py and in the run JSON config block: the retrieval cosine threshold (0.7 fixed to 0.4) and the F1 match thresholds (0.85 and 0.70…
   PROVE : Teach back aloud for 3 minutes, no notes, to an empty room or a phone recorder: the thesis from the first meeting to the audit. Include the words 'threshold 0.7', '41 characters', '1,278' and 'manipulation check'. Then answer in 60 seconds: 'Why did 1,278 empty retrievals still give significant p-values?' (the two prompts differed in structure, so the test m…

 M2 The pipeline and the code | 3.5h | day 2
   GOAL  : Explain each of the four pipeline stages in plain words, point to the file where each runs, and show how the audit bug can still happen. Know where the winning configuration lives and why the shipped CLI does not run it.
   LISTEN: Podcast ep08 (The rebuild, 18.1 min) and ep03 (New Year's Eve, 18.5 min, for the dataset and the CVE ground truth). Play ep08 on a walk after the reading session. Remember the ep03 numbers are superse…
   READ  : In order, with a pencil: src/secreqgen/ingestion/embedder.py:29-142 and retrieval/vectorstore.py:40-60 (embeddings, cosine); ingestion/chunker.py:43-198 (chunking, skim 487-530); retrieval/retriever.py:103-198 and 324-325 (threshold and the silent fallback); retrieval/reranker.py:37-124 (cross-encoder rerank); generation/prompts.py:54-143 (templates, safe_substitute); generation/generator.py:232-350 (JSON parsing, re…
   DO    : Run the offline fake-store demo from the code report: build a SimpleRetriever with a fake store, run it at threshold 0.7 and then 0.4, and print the context. You should see the 41-character fallback at 0.7 and the chunk at 0.4. Then do the numpy check: two random unit vectors, and show that the dot product equals 1 minus squared L2 over 2. Then call _extract…
   PROVE : Draw from memory a one-page diagram of ingestion, retrieval, generation and evaluation. Label the file for each box, the threshold step, the fallback string, the reranker, the code agent and the few-shot patch. Then write five answers: (1) why similarity is 1 minus distance over 2; (2) what happens to an h4 heading; (3) what safe_substitute does on a missing…

 M3 The evaluation method and the statistics | 3h | day 3
   GOAL  : Compute and explain every statistic on the slides by hand: paired design, Wilcoxon, the p-value floor, Cohen d_z, pseudo-replication, Bonferroni, F1 with the partial-match quirk, kappa, and what pre-registration means here.
   LISTEN: Podcast ep04 (The veto at three in the morning, 16.0 min) for why the thesis uses repeated, paired, per-story statistics. Play it at lunch. Then ep09 (What F1 can't see, 17.4 min) on a walk in the eve…
   READ  : The stats analyst's study guide (scratchpad intel/stats_guide.md), concepts 1 to 11 and exercises E1 to E6. Then src/secreqgen/evaluation/multi_run.py:113-240 and 280-340 and metrics.py:125-230. Then the lab notebook section 9 (lines 698-864) for the cross-family matrix, but use the JSON files for counts, not the stale text. Then lab notebook lines 1380-1457 (section 14, the pre-registration) and lines 1487-1505 (d_z…
   DO    : Do exercises E1 to E5 on paper with a calculator: E1 rank five differences and get the exact two-sided Wilcoxon p of 0.125; E2 compute d_z of 0.10, -0.04, 0.20, 0.06, 0.15 (about 1.03); E3 compute kappa of 0.60 from the 3 by 3 table; E4 make the table of the smallest p, which is 2 divided by 2 to the power n, for n from 3 to 15 (n=5 gives 0.0625); E5 the toy…
   PROVE : Write answers to five questions without notes: (1) why a story and not a run is the unit; (2) why 0.0625 is a floor and not 'almost significant'; (3) why switching to the per-run test after the per-story test came out null would be outcome switching; (4) what a partial match does to P and R; (5) why raw agreement can be high while kappa is low. Then teach ba…

 M4 Human review of the 60 items (blinded) | 1h | day 4
   GOAL  : Understand the S, G, U labels and the decision rule well enough to label 60 requirements consistently, and finish the blinded review before any arm-labelled Study 2 output is opened.
   LISTEN: Nothing new. Re-play ep11 (One night in November, 16.7 min) only if you have not yet heard it, and only the design part. Ep11 retells the Study 2 design (15 stories, four arms, two models, three runs)…
   READ  : Study 2 README (study2/README.md lines 5-22), scripts/build_study2_review_sheet.py lines 1-22, 64-96 and 131-139 (what S, G and U mean and what the sheet shows), and the pre-registration in the lab notebook lines 1424-1429. Do not open review_key.json, records.jsonl arm columns or any section 15 table. The review sheet shows a documentation block that can hint at the arm class. Note it, and write it in the limitation…
   DO    : Before labelling, write the S, G, U rule in your own words and add one rule for each borderline case. Label three practice items from the sheet and check each against your rule. Then label all 60 items in one or two focused sittings. Keep a notes column for any item that you could not decide. Save the label file in a second place. Also name the second review…
   PROVE : Write the three labels in one sentence each (S supported and correct, G generic or unsupported but not wrong, U unsupported or invented) and the rule for the hardest borderline case. Teach back aloud in 2 minutes: 'Why does the human review matter more than the citation count?' Pair this module with a review of the draft of the evaluation design section on t…

 M5 Study 2: design, outputs and results | 3h | day 4
   GOAL  : Explain the four arms, frozen retrieval, the fact sheets, the prompt subtraction, and what each of B minus A, C minus B and D minus B shows, using the real numbers, after the blinded review is complete.
   LISTEN: Re-listen to ep11 (16.7 min) now with the results in front of you, and play ep10 (Five months, then a council, 16.7 min) for why idea 21 failed (prompt leakage and baseline drift) and what the council…
   READ  : After the review is done, read in this order: study2/README.md (lines 1-40) and one story's fact_sheet in study2/mastodon/stories.json; scripts/run_study2.py lines 1-33, 81-86, 126-155, 283-320 and 338-343; scripts/analyze_study2.py lines 1-20, 37-48, 74-103 and 119-147; src/secreqgen/generation/grounded_citation.py:93-190; lab notebook lines 1388-1403 (arms), 1405-1410 (subtraction), 1436-1454 (stop rule and JSON), …
   DO    : Four safe exercises, none of which writes results. (1) Print context_chars for the 15 stories from retrieval_frozen.json and check that none equals 41. (2) Run scripts/analyze_study2.py to stdout (no --json) and match one printed cell to the notebook table. (3) Take one record from records.jsonl and list by hand its cited, prompt-given and attributable ident…
   PROVE : Draw from memory the table of 6 cells with the sign of B minus A, the d_z range (1.05 to 1.81) and the sign counts (30 of 30 pairs, and 15 of 15 stories positive). Then answer in writing: (1) what A, B, C and D each receive and why Keycloak is missing from D; (2) why the gemma4 and qwen3.8 folders hold different passages and what that forbids; (3) why 7 of 3…

 M6 Limits, validity and the honest claims | 2.5h | day 5
   GOAL  : State each claim at the right strength, know which of the 12 ledger claims are SAFE, CAVEAT or DO_NOT_CITE, and list the four types of threat to validity with one example each.
   LISTEN: Podcast ep09 (What F1 can't see, 17.4 min) again if the F1 story is weak, and ep10 for the idea 21 failure. Skip anything you already know well. Replay ep07 for the one-line audit story if the day 1 a…
   READ  : The science analyst's claim ledger (scratchpad intel/science_claims.md). Then lab notebook lines 904-909 and 915-958 (F1 and contamination), 1312-1333 and 1518-1521 (leakage and why section 12 was withdrawn), 1510-1517 (identifiers and contamination), 1522-1526 (whole corpus against retrieval) and 1538-1541 (what is not shown). Then the risk analyst's promises-versus-delivery table and never-say list (scratchpad inte…
   DO    : Do three short writing exercises. (1) Write a 100-word limitations paragraph, then compare it to the study 2 report part B4. (2) Draw the renamed-identifier control as a 2 by 2 table (old or new names, arm A or B) and write what result would support the claim and what would weaken it. (3) Make a table with one row for each meaning of 'hallucination' (the pip…
   PROVE : Say aloud without notes, in 3 minutes: the two claims that are SAFE, then the three biggest caveats, then four things Study 2 does not show (it is not correctness, it is not the EE1 recall question, it is only two models and three projects, and arm A is not unaided memory). Then write five answers: (1) the three meanings of hallucination and which you report…

 M7 The defence: talk, answers and authorship wording | 2.5h | day 6
   GOAL  : Deliver the 20-minute talk within the time and answer the likely questions in the right words. Know the three takeaways, the two regimes, the authorship wording and the title and threat-modelling answer.
   LISTEN: Re-play ep01 (for the title and plan story) and ep07 on a walk, while you say the audit story out loud at the same time as the host. Skip anything that does not help the talk.
   READ  : presentation/script_final.md lines 7-13 (takeaways, acts), 20-22 (compression valves), 65-302 (the script) and the Q1, Q8, Q14 to Q16, Q19 and B7 and B9 answers. Then presentation/chair_rulings.md R5, R6 and R8 (pre-registration wording, authorship wording, two thresholds). Then presentation/deck/project/slides/close.html. Slides 16 and 18 and the Study 2 placeholders can be filled now that the review is done. Fix th…
   DO    : Do three timed full runs of the talk with a stopwatch, and note the time at S04, S10, S15 and S19. After the Study 2 slides are filled the talk is about 19:26, so cut about 100 spoken words. Rehearse the two-second silence between S06 and S07, and the valve at S04 and S10. Say the pre-registration sentence and the two authorship lists aloud. Draft a 60-secon…
   PROVE : Say without notes: the five acts and the four checkpoint times, each takeaway with its number, and the audit story in 60 seconds (0.7, 41 characters, 1,278 of 1,278, fix 0.4 with seven tests, the two JSON-failure records). Then answer aloud the first ten oral drill questions below, timed at 60 seconds each. Pair this module with a review of the conclusion an…

 M8 Whole-thesis consolidation and mock viva | 2.5h | day 7
   GOAL  : Close the gaps found in the week, rehearse the full set of questions under time pressure, and check that every number you will say matches the JSON files and the final chapters.
   LISTEN: Pick the episodes you scored worst on: for most people ep07 (the audit), ep09 (F1) and ep11 (Study 2 design). Listen at 1.0 speed while you pack up or go for the last walk. Do not listen to anything n…
   READ  : Your own written answers from days 1 to 6 (the 'weak' pile first). Then the mastery checklist below. Then the final-fable-examiner.md file and chair_rulings.md R1 to R22 as a question source. Do not open new material.
   DO    : Run a mock viva with all 25 oral drill questions. Use a phone recorder or a friendly AI assistant as a hard examiner, but give it only the question list and not the review key. Record yourself, then replay and mark any answer over 90 seconds, any use of 'I' for something an assistant did, and any claim that says 'RAG improves quality'. Then do a final number…
   PROVE : Tick the mastery checklist. Any statement you cannot tick in a calm state goes on a half-page list, and you re-do the matching module exercise once. Pass mark: 20 of 25 ticked and no unticked item from the audit, the two thresholds, the p-value floor, or the blinding rule. Then give one 5-minute oral summary of the thesis to a person who is not in the field.

 M9 Environment and demo readiness (learning the tool by running it) | 1.5h | day 5
   GOAL  : Be able to start the tool, show the offline demos and run a small safe test without damaging the finished Study 2 results.
   LISTEN: Podcast ep02 (Five days in December, 15.2 min) again at a break if the pipeline stages are still hazy. It is short and gives the four stages in order.
   READ  : The tests analyst's report (scratchpad intel/tests_env.md) and the demo analyst's report (scratchpad intel/demos.md), the four safe demos only: the audit before and after, retrieval scores at 0.7 and 0.4, prompt subtraction, and a record receipt. Also the project CLAUDE.md sections on commands and on 'never run two experiment scripts at once' (each run wipes data/vectordb).
   DO    : Fix the Typer pin in pyproject.toml (Typer 0.15.3 with Click 8.3.1 crashes --help, and test_help passes anyway) and check that 'python -m secreqgen --help' works. Run the unit tests (452 pass) and then the integration tests (Ollama 0.40.11 is up with qwen3.8:27b, gemma4:26b and llama3:8b). Build the four safe offline demos. Only if you need a live demo, make…
   PROVE : Without notes, start the tool, show the 0.7 against 0.4 demo and explain each printed line in 90 seconds. Then answer: 'Can a reviewer run your tool and get your result?' and 'What does the secreqgen command not do?'. Pair this module with a review of the reproducibility and appendix material in the chapter drafts.

MASTERY CHECKLIST
 - I can tell the thesis story in order in 3 minutes, from the first meeting to Study 2, without notes.
 - I can explain why every pre-audit retrieval returned the 41-character fallback and why nothing crashed.
 - I can say why 1,278 empty retrievals still gave significant p-values, and why that means repeatable is not valid.
 - I can name the manipulation check that would have caught the audit bug on day one.
 - I can state the two thresholds (retrieval cosine 0.7 fixed to 0.4, and F1 match 0.85 with partial 0.70) and say which one broke retrieval.
 - I can name the four pipeline stages and give the file where each one runs.
 - I can explain cosine similarity and why similarity equals 1 minus distance over 2 for unit vectors.
 - I can explain how the dense retrieval and the cross-encoder rerank differ, and which one sees the threshold.
 - I can say which parts of the winning configuration are not in the shipped CLI.
 - I can explain why F1 measures phrasing more than quality, using the PKCE pair at 0.806.
 - I can say what a partial match does to precision, recall and F1.
 - I can explain why the story, not the run, is the unit of analysis.
 - I can compute the smallest two-sided Wilcoxon p for n pairs and say why 0.0625 at n=5 is a design floor.
 - I can compute Cohen's d_z for a small list and say what d_z 1.8 says about consistency.
 - I can say why the per-story result (0 of 20) is the headline and the per-run result (8 of 20, 3 after Bonferroni) is a sensitivity result.
 - I can say what the pre-registration was and was not (a self-registration in the notebook, committed to git).
 - I can name the four Study 2 arms, what each receives, and why arm D has no Keycloak.
 - I can explain why retrieval was frozen and why that makes C minus B a test of extraction only.
 - I can explain the prompt subtraction and the terms attributable, supported and unsupported identifier.
 - I can state B minus A, C minus B and D minus B with direction, effect size and one caution each.
 - I can explain why B minus A is close to mechanical, and what the blinded human review adds.
 - I can describe the S, G and U labels and the rule for a borderline case, and I finished the review before I opened any arm-labelled output.
 - I can give three meanings of 'hallucination' in this thesis and say which one I report for EE2.
 - I can list what Study 2 does not show and the four types of threat to validity with one example each.
 - I can say aloud, in the right words, what I did and what my AI research assistant did, and who found the idea 21 leak.

ORAL DRILL
 - What is the thesis about, in two sentences?
 - What are your three research questions?
 - What did the audit of 19 May 2026 find?
 - What are the two thresholds in your work and what does each one do?
 - Why did the tool not crash when retrieval returned nothing?
 - Why did you use local Ollama models and not a hosted API?
 - What is the difference between the zero-shot arm and the RAG arm?
 - Why is F1 a weak measure of security requirement quality?
 - What does a partial match do to your precision and recall?
 - Why did you use the story, not the run, as the unit of analysis?
 - Why do you report a test whose smallest possible p-value is 0.0625?
 - What is Cohen's d_z and what does a value of 1.8 mean?
 - Is B minus A not just a test that the model copies words?
 - How do you know the identifiers the models cite are correct and not just present?
 - What is a fact sheet, who wrote it, and why is it not circular?
 - Why did you freeze retrieval in Study 2?
 - What is the prompt subtraction and which May problem does it fix?
 - Why does arm A count every cited identifier as unsupported, and why is arm A not unaided memory?
 - Whole-corpus prompting beat retrieval on Bitwarden. Why retrieve at all?
 - What did you pre-register, where, and how is that not an external registry?
 - What does your title promise that the tool does not do?
 - Why should an examiner believe your 30 of 30 positive pairs when no cell is significant?
 - What did idea 21 show, why did you withdraw it, and who found the problem?
 - What would the renamed-identifier control show, and what would weaken your claim?
 - If I asked you to rerun everything tomorrow with one more month, what single change would give the biggest gain in the strength of the claim?
