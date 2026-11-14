# Thesis outline: proposal for your approval

*Proposed on 14 November 2026 (Day 0). A second model checked it against the registered plan, the university rules and the plan of the week. It gives the section names, their content, and the days of drafting and review. It contains no rate, no contrast and no result of an arm, so you can read it before your labels are locked.*

## 1. The rules that shape the outline

- The chapter order, the section numbers and the section names come from the registered plan of 3 January 2026 (its page 9). Each section that the plan did not have is marked **new**, with a reason.
- The university template allows three heading levels. The outline uses no level 4.
- The template limits the introduction to 3 pages.
- The thesis is in English, if the Coordinating Committee approves it (you ask on Monday). So the regulation requires an extended abstract in Greek and a glossary of terms.
- The target is about 55 pages of body text at most, or 22,000 to 24,000 words, with about 14 tables and 6 figures.

## 2. Six points that need your approval

| # | Point | My proposal |
|---|---|---|
| 1 | Sections 6.3 and 6.4 | The registered names stay: "Zero-shot baseline results" and "RAG-enhanced results" (RAG is retrieval-augmented generation). Both sections use the data of May 2026 after the audit: 40 stories, 5 projects, 4 models. Section 6.4 also holds the comparison of the two arms on the F1 score (the harmonic mean of precision and recall). |
| 2 | Section 6.5 | "Comparative analysis" holds Study 2 and Study 2b, and ends with one verdict for each research question. |
| 3 | Section 6.6 | The registered name is "Expert validation". The registered validation by 2 to 3 security professionals was not delivered. The new name is "Blinded review by raters". Its first paragraph says what was registered and what was done: a review in two parts (changed after your decision of 14 November). You and two AI raters label the names in each requirement. The two AI raters alone label if a requirement is supported. |
| 4 | The audit of 19 May | It is told one time, in section 6.2, in about 1.5 pages. Results from before the audit appear only in an appendix, as a register of results that are not valid. |
| 5 | The threat agent mapping step | Background in 2.5, related work in 3.4, design in 4.8, result in 6.7, limits in 7.3. Each place says that it is not a full threat model. |
| 6 | New sections | 2.5, 2.6, 3.4, 3.5, 4.6, 4.7, 4.8, 5.5, 5.6, 6.7, 6.8 and 7.4. The reason for each one is in the tables below. |

## 3. Front matter

| Part | Content | Pages | Drafts | Your review |
|---|---|---|---|---|
| Cover | The library template: the university, the department, the programme, the title in Greek and English, your name, your father's name, registration number, supervisor with rank, month and year. The registered title stays. | 1 | Tool, Day 5 | Day 5 (needs your father's name) |
| Committee page | The three examiners. The names stay empty until the supervisor gives them. | 1 | Tool, Day 5 | No |
| Abstract | One page: half Greek, half English, with key words. One sentence says which part of threat modelling the thesis delivers. | 1 | Opus, Day 4 | Key part, Day 5 |
| Extended abstract in Greek | Required for an English thesis. | 2 to 3 | Opus, Day 4 | Key part, Day 5 |
| Statement on the use of AI | It says: the AI drafted the text under your direction, and you reviewed it. Each AI draft and each of your changes is a separate commit (Appendix I). | 0.5 | Opus, Day 4 | Key part, Day 5 |
| Contents | A Word field. | 1 | Word, Day 5 | No |
| Lists of figures and tables | Word fields on the caption styles, or typed by hand. | 1 | Word, Day 5 | No |
| Abbreviations | Typed by hand. | 1 | Opus, Day 4 | No |

## 4. The chapters

"Drafts" names the model that writes the first draft and the day. A different model checks each draft before you read it.

### Chapter 1. Introduction (3 pages at most)

| Section | Content | Drafts |
|---|---|---|
| 1.1 Motivation and purpose | Why security requirements are written late or not at all, and what a tool can do. | Opus, Day 4 |
| 1.2 Problem statement | The gap: a general model does not know the settings of one project. One paragraph says which part of threat modelling the thesis delivers. One paragraph gives the scope and what is out of scope: open-source projects, local models, no full threat model, no panel of experts. | Opus, Day 4 |
| 1.3 Research questions | The three research questions as registered (EE1 to EE3, from the Greek ΕΕ): EE1 (recall), EE2 (precision: false positives and hallucination), EE3 (specific requirements). | Opus, Day 4 |
| 1.4 Structure of the thesis | One paragraph for the seven chapters. | Opus, Day 4 |

Your review: key part, Day 5.

### Chapter 2. Background (8 pages)

| Section | Content | Drafts |
|---|---|---|
| 2.1 Security requirements engineering | Terms, where requirements come from, the secure development life cycle. | Sonnet, Day 1 |
| 2.2 Large language models (LLMs) | What a model is, local models, limits such as invented content. | Sonnet, Day 1 |
| 2.3 Retrieval-augmented generation (RAG) | Embeddings, vector search, reranking, the whole corpus in the context. | Sonnet, Day 1 |
| 2.4 The OWASP ASVS standard | The Application Security Verification Standard (ASVS) of OWASP, its categories, and the version that the tool uses. | Sonnet, Day 1 |
| 2.5 Threat modelling and threat agents (**new**) | What a threat model contains, and what a threat agent is. Reason: sections 4.8 and 6.7 need it, and the title names threat modelling. | Sonnet, Day 1 |
| 2.6 How studies with language models are evaluated (**new**) | Precision, recall and F1, paired tests, effect size, agreement between raters, pre-registration, reproducibility. Reason: Chapter 6 uses each of these terms. | Sonnet, Day 1 |

Your review: full read on Day 6. You check 10 citations on Day 4.

### Chapter 3. Related work (5 pages)

The chapter starts with the search method: the sources, the search terms and the number of results.

| Section | Content | Drafts |
|---|---|---|
| 3.1 LLMs in software security | Studies that use models for security tasks. | Sonnet, Day 1 |
| 3.2 RAG for technical documentation | Studies on retrieval over product documentation and code. | Sonnet, Day 1 |
| 3.3 Automated requirements generation | The closest systems to this tool. | Sonnet, Day 1 |
| 3.4 Threat modelling with language models (**new**) | Short. Reason: the title names threat modelling. | Sonnet, Day 1 |
| 3.5 How this work differs (**new**) | One table, and one paragraph for each of the three papers that you read on Day 3: Lian 2025 (F2SRD), the SANER 2026 paper, Baltes 2025. Reason: it states the contribution against prior work. | Sonnet, Day 1 |

Your review: full read on Day 6. You read the three papers on Day 3.

### Chapter 4. System architecture (7 pages)

| Section | Content | Drafts |
|---|---|---|
| 4.1 Architecture overview | The four stages: ingestion, retrieval, generation, evaluation. One diagram. | Sonnet, tonight |
| 4.2 Document ingestion pipeline | Loading, chunking by headings, embeddings. | Sonnet, tonight |
| 4.3 Vector database and retrieval | The vector store, the similarity threshold, the reranker, and the silent fallback text that caused the audit. | Sonnet, tonight |
| 4.4 System context module | The description of the system that each prompt receives. | Sonnet, tonight |
| 4.5 LLM integration and generation | The model client, the prompt builder, the output format. | Sonnet, tonight |
| 4.6 Evaluation pipeline (**new**) | Paired runs, semantic matching with a ground truth, the tests. Reason: the plan had no section for the evaluation code. | Sonnet, tonight |
| 4.7 The experiment configuration (**new**) | The retriever with code search, the prompts with examples, and the step that extracts names. It says clearly that this configuration is in the scripts, not in the command-line interface (CLI). Reason: the results use a configuration that the registered architecture does not have. | Sonnet, tonight |
| 4.8 The threat agent mapping step (**new**) | Design only: the four fields, the closed lists, the link step. Written after you approve the note for that step. If the run did not start by Day 3 at 06:00, this section says that the step was not built. Reason: the registered item "threat category mapping" and the title. | Sonnet, Day 2 |

Your review: sections 4.1 to 4.7 are your study text in Module 2 (Day 2). You note errors. You read 4.8 together with 6.7 on Day 5.

### Chapter 5. Implementation (6 pages)

| Section | Content | Drafts |
|---|---|---|
| 5.1 Technology choices | The libraries and models, and the differences from the registered plan. | Sonnet, tonight |
| 5.2 The CLI tool SecReqGen | The commands, the configuration, one example run. Where the user guide and the code repository are (registered deliverables). | Sonnet, tonight |
| 5.3 Code structure and design patterns | The modules and how they connect. | Sonnet, tonight |
| 5.4 Prompt engineering | The templates, the examples in the prompt, the test that stops a leak of answers into a prompt. | Sonnet, tonight |
| 5.5 Testing (**new**) | The table of the tests T1 to T9 of the plan, and the two defects that were fixed in the final week. One known defect stays: a dry run of the registered Study 2 script writes over its manifests, and that script is not edited. Drafted on Day 1 with T1 to T8. The T9 row is added on Day 6. Reason: the plan puts the test logs in a table in Chapter 5. | Sonnet, Day 1 |
| 5.6 Reproducibility (**new**) | Manifests, hashes, stored passages, the numbers file, how to run each experiment again. Updated on Day 3 for Study 2b and the threat step. Reason: the registered objective of a reproducible evaluation method. | Sonnet, tonight |

Your review: your study text in Module 2 (Day 2). You note errors.

### Chapter 6. Evaluation and results (22 pages)

| Section | Pages | Content | Drafts |
|---|---|---|---|
| 6.1 Evaluation dataset | 2 | The 40 stories of May with a ground truth that an AI wrote. The 15 stories of Study 2 with fact sheets. Your story check: a marked placeholder until your corrections file exists. Data and ethics: the open-source sources and their licences, no personal data, and what was sent to the external AI raters. | Opus, tonight |
| 6.2 Evaluation methodology | 3 | Each registered measure (precision, recall, F1, hallucination rate, the calibration of the match threshold), and how it was measured or that it was not. The audit of 19 May and what it made not valid. The registration of Study 2. The fixed analysis method. A table of all studies (the May matrix, the probe, Study 2, Study 2b, the threat step, the review): question, data, models, and status (registered before the run, or added in the final week). A table "registered against delivered": a marked placeholder tonight, built on Day 3. | Opus, tonight |
| 6.3 Zero-shot baseline results | 2 | What the models write with no documentation: precision, recall and F1 for each model and project (May data). | Opus, tonight |
| 6.4 RAG-enhanced results | 4 | The search for a retrieval configuration after the audit. The results with documentation (May data). The comparison of the two arms on F1 for 20 cells. The probe with five stories that need a documented name. | Opus, tonight |
| 6.5 Comparative analysis | 5 | 6.5.1 The design of Study 2, with a table of run details (models and versions, runs, stored passages). 6.5.2 The registered contrasts: the primary contrast first, then the secondary contrasts. The pooled tests are marked exploratory. 6.5.3 Study 2b: documents and instructions. It says that this run broke the rule "no new inference after 6 November", that it ran one time, and that it is reported whatever the result. If the run moves to Day 2, this subsection is a marked placeholder until Day 3 in the morning. 6.5.4 Sensitivity analyses: the scoring key as run against the key with your corrections, the stricter matching rules, the coverage of the stored passages, and the open screen for invented names with your judgement of the list (a marked placeholder until Day 4). Cost. 6.5.5 One verdict for each research question. | Opus, Day 2 |
| 6.6 Blinded review by raters | 2 | Two parts. Part 1: the names in each requirement, with one human rater and two AI raters: the rules, the lock, the rates for each rater, the agreement. Part 2: the support of each requirement, with the two AI raters only. The Gemma items and the Qwen items are in separate rows, because Gemini and Gemma come from one company. Registered as "Expert validation", which was not delivered. | Opus, Day 2 |
| 6.7 The threat agent mapping step (**new**) | 2 | What the step produced and the result of its six checks. It says that the step was added in the final week, after the main results were known. Drafted after your 72 ratings and the AI rater files are locked. If the run did not start by Day 3 at 06:00, this section says that the step was not built. Reason: the registered item "threat category mapping" and the title. | Opus, Day 3 |
| 6.8 Threats to validity (**new**) | 2 | The limits of the measures, the design, the data and the conclusions. A table: this thesis against published guidelines for studies with language models. Reason: an examiner expects it, and you review it as a key part. | Opus, Day 4 |

Your review: sections 6.1 to 6.4 are your study text in Module 3 (Day 3). Sections 6.5 and 6.6 are key parts (Day 4). Sections 6.7 and 6.8 are key parts (Day 5).

### Chapter 7. Conclusions and future work (4 pages)

| Section | Content | Drafts |
|---|---|---|
| 7.1 Conclusions | The answer to each research question, in the words of the verdicts. | Opus, Day 4 |
| 7.2 Contributions | The tool, the datasets, the audit method, the studies. | Opus, Day 4 |
| 7.3 Limitations | Short. It points to section 6.8. It says what a full threat model needs beyond the mapping step. | Opus, Day 4 |
| 7.4 Future work (**new**) | The studies that were not done, each with a short protocol in Appendix H. Reason: the chapter title of the plan promises this section. | Opus, Day 4 |

Your review: key part, Day 5.

## 5. Back matter

| Part | Content |
|---|---|
| Bibliography | 30 to 40 sources in Chapters 2 and 3, plus the tools, models and standards of Chapters 4 to 7. Numbered in the IEEE style. |
| Glossary of terms | English terms with the Greek term for each. Required for an English thesis. Opus drafts it on Day 4. You review it on Day 5. |
| Appendix A | The prompts. |
| Appendix B | The 15 stories of Study 2 with their fact sheets, and your corrections. |
| Appendix C | The full tables of results. |
| Appendix D | How to run each experiment again: commands, fixed parameters, hashes. The Study 2 registration, the analysis lock and the dated notes of Study 2b and the threat step, with their commit hashes. Updated on Day 3. |
| Appendix E | Register of results that are not valid (from before the audit). |
| Appendix F | The review: the rules, the instruction text for the AI raters, the rule for three raters. Labels from a human who labels later go here as an addendum. They are not merged into the result. |
| Appendix G | The threat step: the closed lists, the generic table, the prompts, and one example threat table for one story. |
| Appendix H | Short protocols for the future-work items. Opus drafts them on Day 4. |
| Appendix I | The authorship log: which model drafted each part, and what you changed. |
| Appendix J | The user guide in short form (a registered deliverable). It says that the scripts, not the CLI, run the thesis configuration. |

## 6. Figures and tables (names only)

- Figures: the pipeline; the experiment configuration; the audit (length of the retrieved text before and after the correction); the per-story lines for B minus A; the 2 by 2 result of Study 2b; the coverage of the stored passages.
- Tables: all studies and their status; registered against delivered; datasets; models and fixed parameters; tests T1 to T9; the 20 cells of May; run details of Study 2 and Study 2b; Study 2 rates; Study 2 contrasts; Study 2b; coverage; review rates; agreement between raters; checks of the threat step; this thesis against the guidelines.

## 7. How a number enters the text

A chapter source does not contain a typed result. It contains a key, for example `{{n:s2.count.requirements}}`. The build script replaces the key with the value from the numbers file. So each number in the thesis has one source, and a change of the numbers file changes the text.

## 8. What happens after your approval

1. I create the chapter files in `thesis/chapters/`. The build script, the IEEE citation style and the authorship log exist already.
2. The drafts of Chapter 4 (4.1 to 4.7), Chapter 5 (without 5.5) and sections 6.1 to 6.4 start. They need no result of Study 2.
3. Each draft goes to a different model for a check against the numbers file and the wording files.

To approve, answer "outline approved", or name the points that you want to change.
