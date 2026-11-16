
================================================================================
## JUDGE:METHODOLOGIST

DESIGN: Instruction control (Study 2b): split documents from use-and-cite instructions on the 15 S… | score 8
 STRENGTHS:
  - It is the only design aimed at the audit's main MAJOR finding (B minus A mixes documents and instructions). It is the question an examiner will ask first.
  - B minus N1 is a clean contrast: same passages, same system prompt, and only the five rag-template instruction hunks differ. N1 minus A is a one-factor contrast: same system prompt and same zero-shot template, plus a neutral documentation block.
  - It reuses the 15 registered stories, the fact sheets and the frozen passages. There is no new story review, no ingestion, no code agent and no extractor. One model is loaded at a time, and data/vectordb is not touched.
  - n = 15 per model. The exact floor is 0.000061, so the Bonferroni alpha of 0.0125 for 4 primary tests is reachable. With the registered B minus A (d_z 1.5 to 1.8), a document share of half or more is very likely detectable.
  - The decomposition is exact (K1 + K2 = B minus A). All decision bands and sentences are written before the data. The arm order puts the primary arms first.
  - My arithmetic agrees: 210 generations, qwen3.8 105 x 58 s = 101 min, gemma4 105 x 23 s = 40 min, about 2.35 h expected and about 3.1 h at p90. The author cost is about 1.6 h.
  - The drift threshold is correct: 0.11 x sqrt(1 + 1/3) / sqrt(15) = 0.033, so 0.08 is about 2.4 SD.
  - The worst outcome is bounded. The audit already requires the wording 'documentation with instructions to use and cite it'. So a result where the instructions carry the gain costs one clause and a table, not a rewrite.
 WEAKNESSES:
  - It makes N0 minus A the primary contrast. But N0 changes two factors against A: it adds documents and it removes system-prompt and line-3 text. That is not a one-factor contrast. N1 minus A is the audit's literal control. N0 is better used as a conservative bound, because removing cite text can only push naming down.
  - Arm A is not repeated on the new night, so K1 compares two nights for the documents factor. Only B gets a drift check (R).
  - The share S0 is a ratio of two noisy means. Its standard error is roughly 0.10 to 0.15, so the 0.40 and 0.70 bands can flip on noise near an edge. The bands must be tied to the tests and defined as a ratio of model means, not a mean of per-story ratios.
  - The outcome counts verbatim names, and the cite-by-name instruction targets exactly that outcome. A small K1 would mean that the documents are not named without the instruction. It would not mean that the documents are ignored. The 'hurts' sentence must say 'named', not 'used'.
  - Night 0 start forces the AI build onto Day 0, the setup day. That day already holds the backup, the review-sheet rebuild and the outlines, which are the critical path for the Day 1 labels.
  - It breaks the registered stop rule. The note must say so plainly. It must not say that the rule 'belongs to Study 2'.
 FATAL:

DESIGN: Renamed-identifier control (documents against memory), Mastodon only | score 4
 STRENGTHS:
  - B0 against R is a very clean contrast: the template text is identical by hash, and a round-trip test proves the inverse mapping.
  - There is a method precedent (Longpre et al. 2021). It directly answers the threat that the models memorised a public repository (Sallou et al. 2024).
  - Low machine cost: 150 generations, about 1.7 h by my count. No ingestion. The stories are frozen.
 WEAKNESSES:
  - Arm A already mostly answers its question: Mastodon A is 0.00 and the unsupported count is 0 in every Mastodon arm. The designer expects about 85 percent confirmation.
  - n = 5 stories. The exact floor is 0.0625, so no test can reach 0.05. It relies on margins (0.10), and the noise gate uses the same margin.
  - It leaves the instruction confound fully in place.
  - Seven renamed names also appear in the story text. Code passages become fake repo text, so the R prompt is no longer real project material.
  - It needs a 26-pair mapping that the author must approve, and about 6 AI build hours. That is not cheap for the information it gains.
 FATAL:
  - It cannot change any inference the thesis rests on. It cannot reach significance, and its likely result repeats what arm A already shows. It is a poor use of the single allowed run.

DESIGN: Study 3: template-matched replication on 10 new frozen stories (2x2: documents x instructi… | score 5
 STRENGTHS:
  - It is the only design with new data whose fact sheets are frozen before the run. NA against NB differs in exactly one block body, which is the cleanest documents contrast of all four designs.
  - n = 10 gives a floor of 0.002. The power simulation is honest and labelled as a simulation.
  - The 2x2 layout gives the instruction effect and the instruction-alone offset as well.
 WEAKNESSES:
  - The stories and fact sheets are drafted by AI from the same corpus in one day. The circularity returns. The retrievability screen selects stories on the precondition of the outcome, which inflates the effects.
  - Co-primary contrasts with 'no multiplicity correction because never combined' is a weak argument. Two primary claims need a correction, or one of them must be primary.
  - It needs fresh retrieval with the code agent. Both models are resident (46 of 48 GB) and ingestion wipes data/vectordb in the same week as T5 to T7. It needs a 250-line copy of the runner, the largest new-code risk of the four designs.
  - Selection rules for stories are invented after the audit. This is a new forking path that an examiner can attack.
  - Author cost is 1.8 h on paper, with no slack. At the observed Study 2 pace (12 to 15 min per story) the cards alone take 2 to 2.5 h.
 FATAL:
  - The author-time cap fails at the observed review pace. It only fits if cards take 6 minutes each, and no one has measured that pace.

DESIGN: Study 2c: coverage ladder (documentation-only retrieval at 8 and 16 passages, with a no-mo… | score 4
 STRENGTHS:
  - The template is held constant across B, E8 and E16, so the instruction confound cancels.
  - The no-model coverage gate is a good stop rule, and the uptake numbers were computed before the run.
  - It cites relevant literature (Barnett et al. 2024 on missing content, Liu et al. on context position).
 WEAKNESSES:
  - B to E8 changes three things at once: it removes code, adds documentation passages and makes the context longer. The contrast is confounded by design.
  - It compares against the registered B from another night, with no same-night B or drift arm.
  - Its key question is about Bitwarden (n = 5, floor 0.0625), and the coverage account is already shown descriptively.
  - It needs ingestion and new retrieval, which wipes data/vectordb, and a new retrieval configuration after the results. To an examiner this looks like tuning retrieval post hoc: a new forking path in the method itself.
  - Its uptake prediction is not blind, as the design itself admits.
 FATAL:
  - It answers a secondary finding (D against B) and leaves the main confound untouched. It also adds a retrieval-tuning forking path. That is a bad trade for the one allowed run.

RULING: Run Design 1 (Study 2b, instruction control) with the changes below. It is the only candidate that attacks the audit's main finding with a clean, powered, paired contrast on data that already exists. It needs no new stories, no ingestion and no retrieval, and its worst outcome only confirms wording the thesis must already use. My main change is the choice of primary contrast. The primary split becomes K1 = N1 minus A (documents plus a neutral label, everything else identical) and K2 = B minus N1 (the five rag-template instruction hunks, everything else identical). These are the two one-factor contrasts, and they sum exactly to the registered B minus A. N0 stays as the key secondary: it removes the shared background cite text as well, so it gives a conservative lower bound on the document share. I add one small arm, A' (arm A repeated, 1 run), so that both registered references get a same-night drift check. Total: 240 generations. Expected time is about 2.7 h (qwen3.8 120 calls x 58 s = 116 min, gemma4 120 x 23 s = 46 min). At p90 it is about 3.4 h, and the primary block finishes within about 2.1 h even at p90. The run starts on Night 1, after the label lock, not on Night 0. Then nothing needs sealing from the author's labels, and the AI build does not compete with the review-sheet rebuild on Day 0. Night 2 is the fallback. The study is honest as a separate post-hoc study only if section 16 says four things: it was triggered by the 14 November audit and not by the size or direction of any result; it breaks the project's own rule of no new inference after 6 November; it is run once and reported whatever the result; and its unit of test (15 stories per model) differs from section 14 because n = 5 cannot reach 0.05. Designs 2 and 4 cannot reach significance on their key question and leave the main confound in place. Design 3 is the better long-term study, but it re-creates the circularity and breaks the author-time cap at the observed review pace. Put it in Chapter 7 as future work.

CHANGES TO THE WINNER:
 - Primary contrasts: K1 = N1 minus A and K2 = B minus N1, per model, n = 15 stories. Four primary tests, Bonferroni alpha 0.0125. N0 minus A and N1 minus N0 are secondary (conservative bound, and the effect of the background cite text), tested at 0.05 and labelled secondary. Pooled tests (each story averaged over both models) are exploratory only.
 - Share: S = mean(K1) / mean(B minus A) per model, as a ratio of model means, never a mean of per-story ratios. Report S_N1 (primary) and S_N0 (lower bound). Decision bands require the tests to agree. 'Documents carry most of it' needs S_N1 at least 0.70 and K1 significant in both models. 'Instructions carry most of it' needs S_N1 below 0.40 and K2 significant in both models. Anything else is 'mixed', with the two S values given. Near a band edge (within 0.05), the sentence says 'about S', not the band label.
 - Add arm A' (zero-shot template, registered system prompt, 1 run, 15 stories x 2 models = 30 generations). Pre-register the drift rules: |R minus B| above 0.08, or |A' minus A| above 0.05, in a model flags drift. With drift, the registered-reference contrasts become indicative for that model. Only then may Night 2 extend R and A' to 3 runs.
 - Order: per model, block 1 = N1 (runs 1 to 3), R and A' interleaved by story in run-major order, then block 2 = N0 (runs 1 to 3). Analysis uses complete runs only. If the hard stop cuts block 2, N0 is reported with the runs it has and flagged.
 - Rewrite every decision sentence to say 'named documented identifiers', never 'used the documents'. The instruction tells the model to name, which is the outcome itself. A small K1 means the documents are not named without the instruction. It does not mean they are ignored.
 - Section 16 states the honesty points plainly: triggered by audit finding F2; breaks the project rule of no new inference after 6 November (do not frame the rule as 'Study 2 only'); run once; reported whatever the result; unit of test changed to 15 stories per model because n = 5 cannot reach 0.05; the bands were chosen after B minus A was known; written predictions (the designer's forecast is fine to keep).
 - Section 16 also states the residue. The exemplars still demonstrate token citation in all arms. In N1, the zero-shot line 3 and the system sentence 'If the docs name a configuration key, cite that key by name' become live once documents are present, which is why N0 exists. N1's label sentence is description, not instruction. The extra prompt length that comes with documents is not separable.
 - Use one exact-test module (enumeration, midranks, zeros dropped, rounding to 10 decimals, sample-SD d_z, sign counts). It must reproduce the known values (0.0625 at n = 5 all one sign, 0.000061 at n = 15, Mastodon qwen3.8 C minus B 0.375, qwen3.8 pooled C minus B 0.048). Reuse the same module to correct the Study 2 p-values (audit F4, F8, F9), so that the week gains a needed fix from it.
 - The scorer subtracts identifiers that are found in the exact sent prompt with the exact context string removed. It must first show that re-scoring the registered A and B through this path gives the same means (gemma4 0.022 and 0.511, qwen3.8 0.056 and 0.489).
 - Keep Design 1's guards: a new script that imports helpers and never edits run_study2.py or analyze_study2.py; a new output folder results_s2b that the registered analyzer never scans; all three prompt files present in each folder; '$retrieved_context' exactly once in each rag template; frozen-context sha256 and length checks; prompt_eval_count below 12,000; a --dry-run that writes nothing; a 4 h hard stop.

CONDITIONS BEFORE THE RUN:
 - The Day 0 backup gate has passed. The hash list of all registered Study 2 files, the three registered prompt files, both registered scripts and data/vectordb is saved (review_key.json is hashed as an opaque file and never opened).
 - The author's 60 labels are locked by hash on Day 1 before the run starts. No new output, count by arm or rate is shown before that.
 - check_s2b_prompts.py passes: rep/ files equal the registered hashes; n1 rag differs from zero_shot by the single block only; n0 differs from n1 by the listed deletions only; no leftover placeholder.
 - A fresh model that did not build the prompts reads only the diffs and lists every sentence in N1 and N0 that tells the model to use, prefer, cite or name documentation. Its list must equal the residue written in section 16.
 - Ollama version and the model digests equal the registered manifests, or the difference is written into section 16 before the run (and the drift arms carry the weight).
 - The frozen-retrieval check passes for all 30 (story, model) entries: the file exists, the ids match stories.json, sha256 equals context_sha256, and the minimum length is about 3,723 characters (none at 41).
 - The smoke run (1 story, both models, arms N1, N0, R, A', 1 run, into a scratch folder) passes: exact context present in N prompts; none of 'MUST use this', 'GROUNDED-CITATION', 'FIRST, derive' in N1 or N0; no 'GROUNDED CITATION RULE' in the N0 system prompt; the R prompt equals the registered B prompt; JSON parsed; requirements above 0. Nobody reads the generated text.
 - The analyzer regression passes on the registered records (means and exact p-values listed above) before any new record exists.
 - Section 16, with the arms, contrasts, alpha, bands, drift rules, predictions and residue, is committed (author approval) before the first real generation. Nothing in the rules changes after the first record is written.
 - No other script that calls Ollama or writes data/vectordb is running. T5 to T7 have finished. The run starts by 22:30 on Night 1 (fallback Night 2, before 22:00 on Day 3 at the latest).

WHAT TO CUT FROM THE WEEK:
 - Plan section 9, 'No new model run this week', and decision 3: rewrite both to name Study 2b as the single post-hoc run. Keep 'Not this week: the renamed-identifier control, the content judge, new models'.
 - The Day 2 AI job 'the control protocol as an appendix' is replaced by section 16 and the Study 2b result. This saves AI time.
 - The Day 2 author task 'compare the two prompt templates with diff' moves to Day 1 and merges with the approval of the N1 block (no extra author time).
 - Demo D (Day 7): cut it now and keep demos A and C. This returns about 0.5 author hours. The rest of the about 1.6 h (or about 1.7 h with A') comes from the 6 h buffer, which falls to about 4.5 h.
 - Audit F13 'add the pooled computation to analyze_study2.py' is replaced by the shared exact-test module in the new analyzer. Do not edit the registered analyzer.

SECOND RUN IF TIME: None as a separate study. The only cheap add-on worth its cost is A' (arm A repeated once, 30 generations, about 25 minutes). I have folded it into the winner as a drift check for K1. The renamed-identifier control needs an author-approved mapping and about 6 AI build hours, and it cannot reach significance, so it stays an appendix protocol. If a drift rule fires, Night 2 may extend R and A' to 3 runs (60 more generations, about 1 h). That is the only extension allowed.

================================================================================
## JUDGE:EXAMINER_MANAGER

DESIGN: Instruction control (Study 2b) on the 15 Study 2 stories | score 8.5
 STRENGTHS:
  - Targets the first MAJOR audit finding. An examiner who reads rag_user_prompt.txt will ask 'is your gain just your prompt?' first. Today the answer is an argument. After the run it is a number.
  - Splits the registered B minus A gap exactly (K1 + K2 = B minus A). The headline result is decomposed, not replaced, so no registered number changes.
  - n = 15 stories per model gives a floor of p = 0.000061, so a primary test can pass the Bonferroni alpha of 0.0125. No other candidate on existing data can do this.
  - No new stories, no fact sheets, no ingestion, no agent, no extractor, and one model loaded at a time. It does not touch data/vectordb, so it cannot collide with T5 to T7.
  - About 1.6 author hours, about 2.3 to 3.1 machine hours, about 4 AI build hours.
  - Easy to explain as a 2-row table plus a 5-line template diff.
 WEAKNESSES:
  - N1 (the template-only neutral arm) answers a sub-question that only an expert asks. It costs 90 generations and adds a fifth row to explain. N0 already removes that residue.
  - The drift check repeats only B. K1 (N0 minus A) compares a new night with the 2 Nov A records, so the claim that 'K1 uses A and N0 only' is not immune to drift.
  - It leaves 'can the instructions alone produce documented names?' unmeasured. The stress test answered that by argument only.
  - Post hoc and against the registered 'no new inference after 6 Nov' rule. Section 16 must say this in its first paragraph.
  - A result in the 'instructions carry it' band narrows the headline late in the week.
 FATAL:

DESIGN: Renamed-identifier control, Mastodon only | score 4
 STRENGTHS:
  - Safe and well guarded: byte-identical prompts, a round-trip gate, no ingestion, separate folder.
  - The instruction confound cancels inside the B0 against R contrast.
  - Uses a known method precedent (Longpre et al. 2021, Xie et al. 2024) and answers the data-leakage threat that Sallou et al. name.
 WEAKNESSES:
  - Arm A already answers most of the question: 0.00 on Mastodon, and an unsupported count of 0 in every Mastodon arm. Its designer expects about 85 percent confirmation.
  - Leaves the biggest attack (B minus A is documents plus instructions) untouched.
  - 5 stories, so the p floor is 0.0625. Decisions rest on margins only.
  - About 6 AI build hours, plus a mapping table the author must approve. The 'cite made-up names' story takes longer than two minutes to explain.
  - Demo value is low: one backup slide.
 FATAL:
  - Low value for its cost: it closes a question the thesis can already answer from arm A in question time. The instruction-only arm I0 in the ruling below measures memory under cite pressure on all 15 stories at almost no extra cost.

DESIGN: Study 3: 2x2 replication on 10 new stories | score 5
 STRENGTHS:
  - The only design with independent data frozen before the run. It can reach p = 0.002.
  - A clean 2x2 (documents by instructions) gives a good figure.
  - It answers the 'fact sheets were not frozen' complaint.
 WEAKNESSES:
  - About 9 AI build hours on the busiest days, plus a copy of run_study2.py with about 250 changed lines.
  - It needs ingestion and fresh retrieval, so it writes the shared vector store and has to be ordered around T5 to T7.
  - The new fact sheets are again AI drafts from the same corpus, so circularity returns. The retrievability screen raises the B ceiling further, and Study 3 effect sizes cannot be compared with Study 2.
  - No human review of its outputs this week.
  - Its own designer says the same neutral 2x2 on the 15 existing stories answers the template confound just as well, for about 1 hour less author time.
 FATAL:
  - The author budget is not credible. Study 2 reviews took 12 to 15 minutes per story, so 10 story cards take 2 to 2.5 hours and use the whole 2-hour cap before anything else. The author also has a 2-hour fact-sheet check on Day 0. At 1.8 hours on paper there is zero slack, and the plan buffer falls from 6 to about 4 hours.

DESIGN: Study 2c: coverage ladder (8 and 16 documentation passages) | score 3.5
 STRENGTHS:
  - Holds the instruction template constant across B, E8 and E16.
  - Speaks to the Bitwarden D-over-B result with an intervention.
  - No new stories.
 WEAKNESSES:
  - It answers a secondary question that the planned no-model coverage table already explains (31 percent against 100 percent coverage, and similar uptake of the names present).
  - It needs ingestion, which runs vectorstore.clear() on data/vectordb, plus fresh retrieval and a chunk-count gate. That is a new failure path in the week of the freeze.
  - B to E8 changes three things at once: it removes code passages, adds documentation passages and makes the context longer.
  - It keeps the B minus A instruction confound in every comment on the result.
  - About 1.75 author hours for a question an examiner rarely asks first. It is hard to tell in two minutes.
 FATAL:
  - Wrong question for the week. Its expected result is already shown by data the plan computes without a model, and it leaves the main examiner attack open.

RULING: Run the instruction control (Study 2b), reshaped into a full 2x2 on the 15 registered stories: documents (no or yes) by use-and-cite instructions (no or yes). The four cells are A (registered, no documents, no instructions), I0 (new: B template and system prompt, with the passage block replaced by a fixed inert line), N0 (new: frozen passages with every use-or-cite sentence removed, as Design 1 defines it) and B (registered). Add R, a same-night repeat of A and of B at 1 run each, as the drift check. Drop N1 from the run and keep it in the appendix protocol. Total: N0 90 + I0 90 + R 60 = 240 generations, about 2.5 h expected and about 3.2 h pessimistic. Why this design: it is the only candidate that closes the first question an examiner will ask ('is your gain just your prompt?'). It needs no new stories, no ingestion and no second model, and it costs about 1.6 author hours. It has enough power to pass a corrected test (n = 15, floor 0.000061). With I0 in place of N1, the same night also measures the stress test's untested claim that an instruction alone cannot produce documented names. On public Mastodon it also measures memory under cite pressure, which was the only new information the renamed design offered, and it does this on all 15 stories. A 2x2 table is the easiest thing in the thesis to explain in two minutes and to show on one slide. Without this run the thesis must defend its main contrast with the sentence 'documentation with instructions to use and cite it, and we cannot separate the two'. An examiner can push that into a narrowed claim at the defence, and the author has no number to answer with.

CHANGES TO THE WINNER:
 - Replace N1 with I0. I0 is a new prompt folder data/winning_prompts_s2b/i0/ with byte copies of the registered system_prompt.txt and rag_user_prompt.txt. Its retrieved context is a fixed line 'No project documentation was retrieved for this story.' Do not use the 41-character fallback string, so the 41 check still means broken retrieval. I0 against B then differs only in the passage block content. Keep N1 as a written protocol in the appendix.
 - Run N0 exactly as Design 1 defines it (deletions S1, S2, S3 and U1, plus the one plain passage block). The check script must confirm that the unconditional system bullet 'If the docs name a configuration key, cite that key by name' is gone. It sits inside the GROUNDED CITATION RULE block (S3).
 - Make R repeat both A and B, 1 run per story per model (60 generations). Apply the 0.08 drift threshold to each. If B drifts, K2 is indicative. If A drifts, K1 is indicative. The claim that K1 is immune to drift is removed.
 - Primary contrasts (4 tests, Bonferroni alpha 0.0125): K1 = N0 minus A and K2 = B minus N0, per model. Share S0 = K1 / (B minus A). Keep Design 1's bands: S0 of 0.70 or more means 'documents carry it', below 0.40 means 'instructions carry it', anything between is 'mixed', plus the model-disagreement rule.
 - Secondary, descriptive, never deciding a rule: K5 = I0 minus A (instructions alone), and the interaction (B minus N0) minus (I0 minus A). Fixed sentences: if I0 minus A is at most 0.05 in both models, write 'the instructions alone, without documents, produced almost no documented names'. If it is above 0.15 in a model, write 'instructions alone drew documented names from memory in X of requirements, so part of the B rate may be memory', and report Mastodon separately.
 - Arm order inside the night: N0 (3 runs), then R (B, then A), then I0 (3 runs), all run-major. If the 4 h hard stop fires, the primary contrasts and the drift check are complete. Analyse complete runs only.
 - The analyzer implements the fixed method by enumerating all 2^n sign patterns. Before it touches new data, it must reproduce the registered means (gemma4 A 0.022 and B 0.511, qwen3.8 A 0.056 and B 0.489) and return p = 0.0625 at n = 5 and 0.000061 at n = 15.
 - Do not edit run_study2.py at all this week. Drop plan v3 code fix 3 (the output-folder variable), because run_study2b.py has its own output root and refuses any folder named 'results'. Record the hash of run_study2.py in manifest_s2b.json, because the new script imports helpers from it.
 - The record stores the exact system and user prompts that were sent, with their sha256. The scorer subtracts identifiers found in the sent prompt after removing the exact context string.
 - The talk shows a 2x2 table plus a diff of the B and N0 prompts for one story. The 2-minute line is: 'Same stories, same passages, same night. We switched the documents on and off and the instructions on and off. This is the split.'

CONDITIONS BEFORE THE RUN:
 - The Day 0 backup gate has passed: a checked second-disk copy and a push to a private remote. Nothing for Study 2b is built before this.
 - The rebuilt review sheet exists and a second model has found no arm cue in it. The Study 2b build must not delay this Day 0 job, because Day 1 labelling depends on it.
 - A hash list has been saved of every registered Study 2 file (stories, manifests, records, retrieval_frozen, corpus_D, analysis JSON, the 3 prompt files, run_study2.py, analyze_study2.py) and of data/vectordb. review_key.json is hashed as an opaque file and never opened.
 - check_s2b_prompts.py passes. The rep/ and i0/ copies equal the registered hashes. N0 differs from the registered files only by the listed deletions and the one block. $retrieved_context appears exactly once in each rag template. All three files are present in every folder, because a missing file silently falls back to the built-in default.
 - A different-family model reads only the diffs and lists every sentence in N0 that tells the model to use, prefer, cite or name documentation material. The expected list is empty. Any residue is either fixed or written into section 16.
 - Frozen retrieval is checked for all 30 (story, model) entries: the file exists, the story ids match, sha256 equals context_sha256, and the minimum length is about 3,723 characters (never 41).
 - Ollama is version 0.40.11 and both model digests equal the manifests. No other experiment script is running, and T6 and T7 have finished if this is Night 1. llama3:8b is not loaded.
 - --dry-run writes nothing (the directory listing is the same before and after). A one-story smoke run into the scratchpad passes: arms N0, I0, A and B, both models, 8 generations. The sent prompts contain the expected blocks and none of 'MUST use this', 'GROUNDED-CITATION', 'FIRST, derive' or 'GROUNDED CITATION RULE' in N0. Prompt tokens are below 12,000 and n_requirements is above 0.
 - Section 16 is approved by the author and committed before 22:00. It must contain the question, arms, outcome, fixed method, the bands and fixed sentences, the drift rule, and an opening sentence that names the broken 6 Nov stop rule and the 14 Nov audit as the trigger. It is reported whatever the result.
 - Start window: Night 0 only if every gate above is green by 22:00 and the review sheet is done. Otherwise Night 1, after T6 and T7. Night 2 is the last start, at 22:00 latest. If none is possible, section 16 gets a dated 'not run' line.
 - Sealing: the run prints counts and seconds only. Results stay in results_s2b and are not scored or shown until the Day 1 label file is hash-locked.

WHAT TO CUT FROM THE WEEK:
 - Plan v3 decision 3 flips from 'No' to 'Study 2b, post hoc, section 16'. Remove the Day 2 AI job 'control protocol as an appendix'. The appendix keeps only short protocols for N1, the renamed-identifier control and Study 3 as future work.
 - Merge the Day 2 Module 2 exercise 'compare the two prompt templates with diff' with the author's review of the N0 diff. This saves about 0.25 h.
 - Cut demo C (prompt subtraction) now. It is already first on the cut list. Use part of its slot for the 2x2 diff demo. This saves about 0.4 h net on Day 7.
 - Drop plan code fix 3 (the output-folder variable in run_study2.py). The registered runner is not edited this week. This saves about 0.2 h of review and removes a risk.
 - Take the remaining author time, about 0.8 h, from the 6-hour buffer. Do not take it from the label sittings, the full read, the rehearsals or the drills.
 - Plan section 6, the line 'No new model run this week', changes to 'one post-hoc run, Study 2b'. The renamed-identifier control, the coverage ladder and Study 3 stay out of the week and are named as future work in Chapter 7.

SECOND RUN IF TIME: None beyond what the ruling already folds in. I0 (90 generations) and the A repeat (30) are the 'second small run'. They add no author review time, because they need no new stories or fact sheets and produce only two extra table rows. N1 could go last in the queue only if the pessimistic estimate stays under 3.5 h, but I advise against it: it adds a fifth row to explain for little defence value. Do not add the renamed-identifier or coverage-ladder runs to the same night. Both need about 6 or more AI build hours, and the coverage ladder needs ingestion, which wipes data/vectordb.
