# Banned claims

*Written on Saturday 14 November 2026 (Day 0). Sealed until your review labels are locked. The thesis, the deck, the summary and the handover e-mail never make these claims.*

## How to use this file

- Each entry gives the claim as a person would write or say it, why it is false or not supported, and what to say in its place (an ID in `safe_wording.md`).
- "Pattern: yes" means that `banned_patterns.json` has a regular expression for the claim, and `thesis/build.py` stops the build when a chapter line matches it. "Pattern: no" means that a human or a model must catch it in the read.
- A phrase in quotation marks that names a banned word, for example in the analysis lock, is not a claim.
- Abbreviations: AI (artificial intelligence), RAG (retrieval-augmented generation), CLI (command-line interface), ASVS (Application Security Verification Standard of OWASP, the Open Worldwide Application Security Project), F1 (the harmonic mean of precision and recall), EE1 to EE3 (research questions 1 to 3), pp (percentage points), JSON (JavaScript Object Notation), RFC (Request for Comments, a standard document of the Internet Engineering Task Force), PBKDF2 (Password-Based Key Derivation Function 2), GPT (a family of OpenAI models; here a rater), P, N and G in part 1 of the review (the labels for the names of a requirement: the search found each name of the product that is left, the search did not find one or more of them, no name of the product is left), S, G and U in part 2 of the review (the labels for the support of a requirement: supported and correct, generic but correct, unsupported or wrong; the letter G has a different meaning in each part), kappa (an agreement measure for raters, corrected for chance), V1 to V4 (the sensitivity rows of LOCK section 6), d_z (Cohen's effect size for paired data).
- Short names for sources are the same as in `safe_wording.md`: NB (lab notebook), AUD (audit document of 19 May), LOCK (`thesis/analysis_lock.md`), PLAN (`MASTER_PLAN_2026-11-14.md`), COR (`podcast-so-far/corrections.md`), SEALED (`final_week/reports/_sealed/`), MEM (memory notes), AN (`scripts/analyze_study2.py`).

---

## 1. The audit and the results from before it

### BC-01: a result from before the audit is a RAG result
- "Path A showed that RAG helps on four projects."
- "The qwen3.6 sub-test confirms the RAG effect."
- "RAG improved F1 by +100 percent in January."

Why: until 19 May 2026 each retrieval returned the 41-character fallback sentence, so these numbers measure a change of prompt structure, not documentation (AUD lines 12-33). The "+100 percent" is a cap in the code when the baseline F1 is zero (COR:41).
Say instead: SW-04. Pattern: yes.

### BC-02: the audit proved that every retrieval since December was empty
- "The audit proved that every retrieval since December returned nothing."
- "All RAG queries since the first commit were shown to be empty."

Why: the audit proved the fallback only for the archived matrix of 17 to 19 May. Earlier runs kept no retrieval record; they ran with the same threshold, so they are treated as broken (COR:13-14).
Say instead: SW-03. Pattern: yes.

### BC-03: the story-runs called retrievals, or a gap that nobody can explain
- "All 1,280 RAG queries returned the fallback."
- "1,278 of 1,280 retrievals were empty, and two are missing."

Why: the matrix holds {{n:fact.audit.story_runs_archived}} story-runs (key `fact.audit.story_runs_archived`). Of these, {{n:fact.audit.queries_recounted}} logged a retrieval (key `fact.audit.queries_recounted`), and each of these retrievals returned the fallback (key `fact.audit.fallback_recounted`). In the other two story-runs, the reply of gemma4 failed JSON parsing before the record was saved (`presentation/council/recount-1278.md` lines 3-7). The quoted claims above are the banned forms; the thesis never types either count.
Say instead: SW-02. Pattern: yes.

### BC-04: the May matrix took about 30 hours
- "The May matrix ran for about 30 hours."
- "Roughly 30 h of generation."

Why: the archived timers add up to about {{n:may.count.hours_with_reruns}} for the {{n:may.n_cells}} cells that the thesis uses, and to about {{n:may.count.hours_original}} for the first run of the matrix, with the four Bitwarden cells that are not used (SW-12). The notebook figure is wrong (COR:24; MEM/project_review_findings_2026-11-02.md item 9).
Say instead: SW-12. Pattern: yes.

### BC-05: the thresholds were calibrated
- "The retrieval threshold of 0.4 was calibrated on held-out data."
- "The 0.85 match threshold was validated."
- "We optimised the similarity threshold."

Why: 0.4 came from the observed top scores, with no held-out set (SEALED/deck_qa.md Q3). The registered calibration of the 0.85 threshold was never done (SEALED/risk_register.md section 2).
Say instead: SW-01, SW-61. Pattern: yes.

### BC-06: the idea-21 pilot lifted citation
- "Idea 21 lifted citation density by 16 and 18 points."
- "Extract-then-cite raised the use of retrieved names to 76.6 and 89.6 percent."
- "Idea 21 is the headline contribution."

Why: the pilot prompts held the answer vocabulary of the probe, and its baseline arm had lost the worked examples. The lift is withdrawn and never cited (NB:1312-1329; MEM/project_idea21_validity.md).
Say instead: SW-19. Pattern: yes.

### BC-07: the per-run test is primary, or 1 of 20 cells is significant
- "The per-run Wilcoxon test is the primary test."
- "1 of 20 cells reaches p below 0.05."
- "We promoted the per-run test after review."
- "The per-run test is a sensitivity check: three cells survive Bonferroni at 0.0025." (SEALED/deck_qa.md Q4)

Why: the unit is the story. Per-run tests treat near-identical repeats as cases, so they are not evidence, not even as a sensitivity check, and the lock uses no Bonferroni level (LOCK 10.3-10.5). The notebook count "1 of 20" is wrong (COR:21-23).
Say instead: SW-13. Pattern: yes.

### BC-08: the baseline is pure zero-shot, or unaided memory
- "Arm A shows what the model knows unaided."
- "A pure zero-shot baseline."
- "The zero-shot arm measures the prior knowledge of the model."
- "Arm A measures how much is already memorised." (section 14 of the lab notebook, NB:1419-1420)

Why: the baseline receives the system prompt, the system context of the project and the worked examples (COR:31-33). The registered name "zero-shot" stays only as a name.
Say instead: SW-10. Pattern: yes.

### BC-09: the May arms differed only in the documentation, and PBKDF2 or Argon2id shows use of the documents
- "PBKDF2 with 600,000 iterations shows that the model used the documentation."
- "The model gave the Argon2id parameters of RFC 9106."
- "In May the two arms differed only in the retrieved text."

Why: the May template of the documented arm added instructions and three worked examples, one word for word a Bitwarden ground-truth item. The Argon2id values are the minimum of the OWASP Password Storage Cheat Sheet, and they were in the shared worked example (MEM/project_review_findings_2026-11-02.md items 1, 3, 5).
Say instead: SW-15. Pattern: yes.

### BC-10: the ground truth was written by experts, or F1 measures quality
- "The expert-written ground truth of the May stories."
- "I wrote the ground truth by hand."
- "F1 measures the quality of the requirements."

Why: an AI model wrote the ground truth of the 40 May stories, so F1 compares AI output with an AI-written key (PLAN finding 13). With 3 to 4 items and a 0.85 threshold, F1 mostly measures phrasing (AUD lines 76-90).
Say instead: SW-14. Pattern: yes.

### BC-11: the pipeline field is a hallucination rate
- "The hallucination rate fell with RAG."
- "The hallucination rate was 55 to 86 percent."

Why: the field `hallucination_rate` is the share of requirements that match no item of a small answer key. It measures disagreement with that key, not invention (COR:40; LOCK 10.6).
Say instead: SW-16. Pattern: yes.

### BC-12: the judge or the "manual deep read" shows that the requirements are correct
- "The judge found 97 to 100 percent of the requirements relevant, so they are correct."
- "A manual deep read of 920 requirements found zero bad requirements."

Why: the judge (llama3:8b) was never calibrated against humans, and the recount gives 92.2 to 100 percent. The AI assistant did the "manual" read. No human checked the correctness of a requirement in this thesis: in the Study 2 review the human rater labels only the names (part 1), and only two AI raters label support and correctness (part 2) (COR:34-35; SEALED/science_claims.md C12; LOCK 7.2 and 7.3).
Say instead: SW-17. Pattern: yes.

### BC-42: two regimes are established, or the models already know the answer
- "Two regimes are established: generic stories and stories that need the documents."
- "On ordinary stories the models already know the textbook answer."

Why: this rests on one probe project, five AI-written stories, an uncalibrated judge and a null F1 result. A review ruling made it a hypothesis (SEALED/opus_examiner.md section 2, "Two regimes").
Say instead: SW-18. Pattern: yes.

---

## 2. Study 2: design and outcome

### BC-13: the arms of Study 2 differ only in the documentation
- "The arms differ only in the documentation."
- "The four arms, differing only in the project information supplied."
- "The documents alone caused the gain."
- "Documentation access is the effect." (NB:1534)
- "Documentation access raises the share of requirements that cite documented identifiers." (HANDOFF, block of 2026-11-03)

Why: arms B, C and D also received instructions to use and cite the documentation; arm A did not (PLAN finding 3; LOCK 1.4 (d); `data/winning_prompts_idea21/rag_user_prompt.txt:144-170`). Only Study 2b can separate the two, and only with its fixed sentence.
Say instead: SW-24 (and SW-45 after Study 2b). Pattern: yes.

### BC-14: about zero invented identifiers
- "Retrieval adds about zero invented identifiers."
- "Hallucinated identifiers are rare in every arm."
- "The hallucination rate is near zero."

Why: the counter only sees names on the fact sheet, which are real documented names, so it cannot see an invented name (PLAN finding 4; AN lines 47-48 and 131-147). Part 1 of the review also cannot prove that a name is invented: "not found" means only that the local files do not contain it (BC-52).
Say instead: SW-34, SW-38, SW-71. Pattern: yes.

### BC-15: names absent from the supplied documentation are invented
- "The unsupported identifiers are hallucinations."
- "Arm A invented names."

Why: these are real documented names that the prompt did not supply. The lock names them "documented names absent from the supplied documentation", never "invented" (LOCK 4.6).
Say instead: SW-34. Pattern: yes.

### BC-16: documentation makes the requirements more correct or better
- "Documentation makes the requirements more correct."
- "RAG produces higher-quality requirements."
- "Arm B gives better security requirements."

Why: the Study 2 outcome counts copied documented names. A requirement can name a setting and give wrong advice about it (SEALED/opus_examiner.md Q8). Correctness comes only from part 2 of the review, with two AI raters and no human rater, and the rule of LOCK 11.5. Its best verdict is "shown by two AI raters".
Say instead: SW-26, SW-42. Pattern: yes.

### BC-24: the result holds for ordinary stories
- "The result generalises to ordinary user stories."
- "RAG helps on any story."
- "RAG produces more specific requirements." (with no scope)

Why: an AI assistant wrote (or, for Mastodon, re-used) the 15 stories so that their correct requirements depend on the documentation (NB:1382-1386; SEALED/opus_study2_instrument.md (c); LOCK 11.6).
Say instead: SW-20, SW-41. Pattern: yes.

### BC-26: Study 2 is an independent replication for Mastodon, or the fact sheets are independent
- "Study 2 is an independent replication of the Mastodon probe."
- "The fact sheets are independent of earlier outputs."
- "Each fact sheet was written before generation." (with no scope; `S2/README.md:6`)

Why: the Mastodon stories of Study 2 are the five probe stories, and their fact sheets come from the May ground truth and the vocabulary of notebook sections 11 and 12 (`S2/mastodon/stories.json` line 5; SEALED/opus_examiner.md F5, Q12).
Say instead: SW-18, SW-27. Pattern: yes.

### BC-27: the Keycloak and Bitwarden stories were frozen, or the author wrote them
- "The Keycloak and Bitwarden stories were frozen before the run."
- "I wrote the Keycloak stories."

Why: they ran while their status was "DRAFT", and an AI assistant drafted them from the documentation (`S2/keycloak/stories.json` and `S2/bitwarden/stories.json` line 5; COR:7).
Say instead: SW-27, SW-30. Pattern: yes.

### BC-28: code search failed in Study 2
- "In Study 2 the code search returned nothing."
- "The stored retrieval shows zero code chunks for each story."
- "3 to 5 of the 8 stored passages of each story are code files." (SEALED/opus_examiner.md section 1 and Q11)

Why: code files are among the stored passages of each story. The field `n_code_chunks_guess` is always 0 because of a defect in the field (`scripts/run_study2.py:309`; SEALED/opus_examiner.md F6). The "3 to 5 of 8" count is also wrong: some Mastodon stories have only 5 to 7 stored passages, and some stories have fewer than 3 code passages (passage headers in the six `retrieval_frozen.json` files).
Say instead: SW-23. Pattern: yes.

### BC-23: one model is better than the other
- "gemma4:26b outperforms qwen3.8:27b."
- "The citation rates were similar across the two models."

Why: the two models received different passages, because the other model wrote the grep patterns. The registration forbids pooling across models (NB:1416-1417; SEALED/opus_study2_instrument.md (d)).
Say instead: SW-23. Pattern: yes.

### BC-30: more was pre-registered than section 14 names
- "Study 2b was pre-registered."
- "The sensitivity analyses were pre-registered."
- "The study was formally pre-registered."

Why: "pre-registered" applies only to what section 14 of the lab notebook names, and it is an internal notebook entry committed to git, not an external registry (COR:42). The lock came after the Study 2 results (LOCK 1.1). Study 2b and the threat step have their own dated notes in sections 16 and 17.
Say instead: SW-28, SW-44. Pattern: yes.

---

## 3. Study 2: statistics and contrasts

### BC-17: a single cell of Study 2 is significant
- "B minus A was significant in each cell."
- "All six cells were significant."
- "Documentation significantly improved the citation rate."

Why: with 5 stories the smallest two-sided p is 0.0625, so no cell can pass 0.05 (LOCK 3.2; NB:1488).
Say instead: SW-31, SW-33. Pattern: yes.

### BC-18: almost significant, a trend, marginal
- "C minus B was almost significant."
- "There is a positive trend."
- "A marginal effect."

Why: the lock forbids these words (LOCK 3.3). A p at the floor is written with its meaning.
Say instead: SW-31. Pattern: yes.

### BC-19: the pooled test confirms the effect
- "The pooled test confirms the effect (p below 0.0006)."
- "Pooled over 15 stories, the result is established."

Why: the pooled tests were added after the results were read, the two models share the stories, and no pooled p enters a verdict (LOCK 5.3, 11.6; NB:1534-1535). The HANDOFF p-value of the second model came from a normal approximation (SEALED/opus_study2_numbers.md section 6).
Say instead: SW-36. Pattern: yes.

### BC-20: 30 pairs, or runs as independent units
- "B minus A was positive in 30 of 30 pairs."
- "B minus A was positive in every one of the 30 model-story pairs." (NB:1535; SEALED/deck_qa.md Q6)
- "We treated the 15 runs of a cell as independent samples."

Why: the 30 pairs are 15 stories counted once for each model. The three runs of a story share the story and the passages, so runs as units make p too small (LOCK 5 "Why"; SEALED/opus_study2_numbers.md section 8 (d)).
Say instead: SW-33, SW-62. Pattern: yes.

### BC-21: extract-then-cite has no effect, or it helps
- "C minus B shows no effect."
- "Extract-then-cite is equivalent to plain retrieval."
- "Extract-then-cite helps."
- "Extraction added no detectable benefit." or "not detected at n = 5" (SEALED/deck_qa.md section 4, Q7 and section 8)
- "Extract-then-cite is small and inconsistent; the clean effect, if any, is modest." (NB:1544-1547)

Why: C minus B is the registered primary contrast, and no cell can pass 0.05, so its verdict is "inconclusive" whatever the values (LOCK 11.1). An exploratory pooled p does not change this (LOCK 11.6).
Say instead: SW-32. Pattern: yes.

### BC-22: corpus size explains D minus B, or the whole corpus beats retrieval
- "D minus B depends on corpus size."
- "The whole corpus beats retrieval."

Why: two corpora cannot show a cause, and corpus size explains no contrast (LOCK 5.5). The coverage of the stored passages is a better description, but it is also not a test (SEALED/opus_examiner.md F6).
Say instead: SW-35. Pattern: yes.

### BC-29: arm D took only 1.3 to 2 times the time
- "Latency was only 1.3 to 2 times that of arm B."

Why: the notebook sentence does not match the analysis file (SEALED/deck_qa.md section 3, item 7). Times come from the numbers file.
Say instead: SW-35. Pattern: yes.

### BC-25: contamination is defeated, or arm A is clean memory
- "Contamination is ruled out."
- "The design defeats training-data contamination."

Why: contamination is a plausible explanation that the design cannot exclude; the renamed-identifier control did not run (COR:36; PLAN section 10).
Say instead: SW-34. Pattern: yes.

---

## 4. The verdicts

### BC-36: RAG improves recall (EE1 answered yes)
- "RAG improves recall."
- "Documentation raised recall in most cells."

Why: EE1 is "shown" only if 11 or more of the 20 May cells pass the rule of LOCK 11.2; else it is "not shown". The plan expects "not shown" (PLAN section 2, item 2).
Say instead: SW-39. Pattern: yes.

### BC-37: RAG reduces hallucination or false positives (EE2 answered yes)
- "RAG reduces hallucination."
- "Documentation lowered false positives."

Why: the automated measures cannot answer EE2. Only the two review rules of LOCK 11.3 can give a verdict. Part (a), invented names, needs the human labels of part 1, the Fisher test for N and the majority labels. Part (b), unsupported or wrong statements, needs the labels of both AI raters and their Fisher tests for U, and its positive verdict is "shown by two AI raters".
Say instead: SW-40. Pattern: yes.

### BC-38: RAG wins, or the thesis offers a new technique
- "RAG wins over zero-shot."
- "This thesis presents a novel RAG technique."

Why: the claim of the thesis is narrower: an evaluation of when project documentation changes what local models write (SEALED/risk_register.md section 3).
Say instead: SW-70. Pattern: yes.

### BC-51: EE2 as one verdict, or EE2 (b) and EE3 level 2 in other words than the lock gives
- "EE2 (false positives and hallucination): not shown by the automated measures."
- "EE2: shown for the review sample."
- "EE2 (b), unsupported or wrong statements: shown."
- "EE3, level 2 (correct project-specific requirements): shown for the review sample."

Why: EE2 has two fixed parts, (a) and (b), and the verdict gives both (LOCK 11.3). Part (b) and EE3 level 2 rest on two AI raters only, so their positive verdict is "shown by two AI raters", and the negative verdict of EE3 level 2 is "not shown for correctness" (LOCK 11.3 and 11.5).
Say instead: SW-40, SW-42. Pattern: yes.

---

## 5. The review

### BC-32: expert validation was done, or there were two human reviewers
- "Expert validation confirmed the labels."
- "Two independent reviewers labelled the sheet."
- "The requirements were validated by security professionals."

Why: the review has two parts. Part 1 (the names) has one human rater and two AI raters. Part 2 (the support) has two AI raters and no human rater. The registered validation by two human reviewers (lab notebook section 14) and by 2 to 3 security professionals (registered plan) is "not delivered" (PLAN section 8; LOCK 7.2, 7.3 and 7.12).
Say instead: SW-50, SW-61. Pattern: yes.

### BC-33: the AI raters are human or expert raters
- "The AI raters act as independent experts."
- "Gemini served as a second expert reviewer."

Why: Gemini 4 Argon and GPT are AI models. Gemini and the generator Gemma come from one company (PLAN section 8; LOCK 7.6 and 7.10).
Say instead: SW-50, SW-53. Pattern: yes.

### BC-34: the review is double-blind or fully blind
- "A double-blind review."
- "The review was fully blinded."

Why: the sheet hides the arm, but the human rater of part 1 is the author of the system, and the text of a requirement can hint at the arm (SEALED/opus_study2_instrument.md (g); deviation note of 14 November).
Say instead: SW-54. Pattern: yes.

### BC-35: the review proves correctness, or it was sized for a test
- "The review proves that documentation gives correct requirements."
- "The 60 items were sized for a test."

Why: the 60 items were not sized for the tests of the review: two Fisher tests in part 1 (N and P, human labels) and four in part 2 (U and S for each AI rater). They have low power, so "not shown" is not proof that there is no difference (LOCK 7.9 to 7.11). Correctness comes only from part 2, which has no human rater.
Say instead: SW-52, SW-74. Pattern: yes.

### BC-52: a name that the search did not find is invented
- "The names marked "not found" are invented."
- "A name that the search did not find is a hallucination."
- "The N rate is the rate of invented names."

Why: "not found" means that the local documentation folder and the local repository do not contain the name. It does not prove that the name is invented. A real name of the product that is in no local file also counts as "not found" (LOCK 7.2 and the last change line of section 12; `names_rules.md` section 5, rule 4). The lock names part (a) of EE2 "invented names"; the verdict keeps that name and says how N was measured.
Say instead: SW-71, SW-40. Pattern: yes.

### BC-53: the human rater labelled the support, or human labels give S or U
- "With the human labels, the share of U was lower with documents."
- "The author labelled each requirement S, G or U."
- "I checked whether each requirement is supported by the documents."

Why: the human rater labels only part 1, with P, N or G. No human rater labels part 2 (S, G or U) (LOCK 7.2, 7.3 and the change line of section 12; PLAN decision 14). The registered plan of section 14 had the author label S, G or U; the thesis says that this was registered, not done.
Say instead: SW-50, SW-52, SW-72. Pattern: yes.

### BC-54: a result of part 2 without the words that no human expert checked these labels
- "The share of U was lower with documents for both AI raters."
- "EE3, level 2: not shown for correctness."

Why: each sentence about a result of part 2 says that no human expert checked these labels (LOCK 7.12; `merge_rule.md` section 4). The pattern checks each line (a paragraph of the chapter source): a line with a share of S or U, or with the verdict words of part 2, must also hold the words "no human expert".
Say instead: SW-40, SW-42, SW-72. Pattern: yes.

### BC-55: agreement between the raters shows correctness, or is expert agreement
- "High agreement between Gemini and GPT shows that the labels are correct."
- "The agreement between the two AI raters is expert agreement."

Why: kappa measures agreement with the agreement by chance removed. It does not show that a label is correct. Agreement between two AI raters, or between the author and an AI rater, is not agreement between human experts (LOCK 7.7 and 7.10).
Say instead: SW-53. Pattern: yes.

### BC-56: the record proves more than it can about the AI raters
- "The AI raters used only the evidence of the sheet."
- "Gemini could not use its memory of the products."
- "The record proves that no rater used a tool."

Why: the record holds the model names, the times, the exact messages with their hashes, and the logs of the calls on this computer. It cannot show what the service of each provider did on its own side, the exact model build, or whether a rater used its memory of the products. "No file access" rests only on the record: an empty folder for each call, tools switched off or blocked, and no used call with a tool step in its log (`ai_rater_procedure.md` sections 1, 4 and 7).
Say instead: SW-75. Pattern: yes.

### BC-57: the label P shows that a requirement is correct
- "The label P shows that the requirement is correct."
- "A higher share of P means that the requirements are correct."

Why: part 1 measures the names of a requirement. It does not measure if the requirement is correct, or if a name is used correctly. In the arms with documentation the names were in the prompt, so P there mostly shows that a name was copied. The P rate goes beside the EE3 level 1 verdict as a description only (LOCK 11.5; deviation note of 14 November).
Say instead: SW-41, SW-52. Pattern: yes.

---

## 6. The threat step, the tool, the title

### BC-39: the tool produces a threat model
- "The tool produces a threat model for each story."
- "SecReqGen performs threat modelling."

Why: the step is a threat agent mapping step. It has no system diagram, no threats for each element, no response for each threat, no risk value and no check against real attacks (PLAN section 7).
Say instead: SW-55, SW-57. Pattern: yes.

### BC-40: the threat step is validated, gives a likelihood, or is a risk assessment
- "The threat agent mapping step was validated by two AI raters."
- "Each threat agent gets a likelihood score."
- "The step gives a risk assessment for each story."

Why: the plan forbids the words "likelihood", "risk assessment" and "validated" for this step (PLAN section 7, "The name"). Its result is one of two fixed sentences.
Say instead: SW-59. Pattern: yes.

### BC-41: the CLI runs the thesis configuration
- "The CLI runs the thesis configuration."
- "Run secreqgen generate to reproduce the Study 2 results."

Why: the thesis configuration (the code-search retriever, the worked examples, the extraction step) is in the scripts, not in the CLI (project `CLAUDE.md`; PLAN section 5, Day 2).
Say instead: SW-09. Pattern: yes.

### BC-45: an ASVS label means compliance
- "The requirements are ASVS compliant."
- "The output complies with OWASP ASVS."

Why: the label is a topical mapping to the chapters of ASVS version 4.0, not a compliance verdict, and no measure checks ASVS coverage (SEALED/deck_qa.md Q20).
Say instead: SW-11. Pattern: yes.

### BC-43: the results are in Chapter 7
- "The results are in Chapter 7."
- "Chapter 7 presents the Study 2 results."

Why: in the registered plan the results are Chapter 6, and Chapter 7 is conclusions and future work (COR:45).
Say instead: SW-70. Pattern: yes.

---

## 7. Process and reproducibility

### BC-31: the May results are reproducible, or repeatable means valid
- "The May results are reproducible."
- "The runs were repeatable, therefore valid."
- "Methods reproducibility held."

Why: the May model builds cannot be recovered, and the audit showed repeatable statistics on an invalid measure (COR:37; MEM/project_review_findings_2026-11-02.md item 7).
Say instead: SW-06. Pattern: yes.

### BC-44: Study 2b belongs to the registered Study 2, or it ran more than once
- "Study 2b was part of the registered Study 2."
- "Study 2b ran three times."
- "Study 2b confirms the result."

Why: Study 2b was added in the final week, after the Study 2 results were known. It has its own note (section 16), it runs one time, and its result is one of the fixed sentences (PLAN section 6).
Say instead: SW-43, SW-44, SW-46. Pattern: yes.

---

## 8. Added by the adversarial check of 14 November 2026

### BC-46: arm B of Study 2 is the same RAG arm as in the May matrix
- "Arm B is the same RAG configuration as the May matrix."
- "Arm B: frozen idea-19 passages, idea-15 exemplars." (the arm text in the six manifests and NB:1393)

Why: arm B of Study 2 uses the idea-21 user template, with its instructions to use and cite the documentation, not the RAG template of the May matrix. So the May F1 contrast and B minus A of Study 2 do not test the same treatment (SEALED/opus_examiner.md F12 item 10; `data/winning_prompts_idea21/rag_user_prompt.txt:144-170`).
Say instead: SW-24. Pattern: yes.

### BC-47: the names of arm A are memorised, or contamination is "small but real"
- "The few names that arm A cites are memorised."
- "That is the contamination signal, small but real." (NB:1537-1540; SEALED/deck_qa.md section 4 and Q12)
- "Memorised knowledge of these identifiers is small." (SEALED/opus_examiner.md section 2)

Why: these names came from the model and not from the prompt, but the cause is not known. Training-data contamination is a plausible explanation, not an established one, and the renamed-identifier control did not run (COR:36; LOCK 4.6). The opposite claim (contamination is ruled out) is BC-25.
Say instead: SW-34. Pattern: yes.

### BC-48: Study 2 had only one JSON parse failure
- "One JSON parse failure in 330 generations." (NB:1488; SEALED/opus_examiner.md Q15)
- "Only 1 parse failure, retried."

Why: each generation had up to three parse attempts. Inside the kept records, {{n:s2.count.parse_retries}} parse attempts were repeats after a failed parse. The "one failure" is only the generation that failed all its attempts and passed on the record-level retry (`llm_calls` in the six `records.jsonl` files; key `s2.count.parse_retries`).
Say instead: SW-22. Pattern: yes.

### BC-49: the main result is robust
- "The main result is robust." (SEALED/opus_examiner.md section 1)
- "B minus A survives every sensitivity variant."

Why: on 14 November the sensitivity rows V1 to V4 are not computed (`s2.sens.status`). The generic-name list of V3 was written after the results were known. A sensitivity row never replaces the registered row, and EE3 uses only the fixed verdict words of LOCK 11.4.
Say instead: SW-37, SW-41. Pattern: yes.

### BC-50: the author checked or corrected the fact sheets
- "I checked the fact sheets against the documentation."
- "The author's corrections to the fact sheets."

Why: AI models checked the fact sheets (GPT-6 Astra, Gemini 4 Argon, two Claude verifiers and a Claude arbiter). The author approves the list of corrections as a whole and did not verify its technical content (LOCK 1.4 (c), 6.4; NB:1468).
Say instead: SW-30, SW-67. Pattern: yes.
