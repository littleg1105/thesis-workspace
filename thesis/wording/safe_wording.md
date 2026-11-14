# Safe wording

*Written on Saturday 14 November 2026 (Day 0). Sealed until your review labels are locked, because some entries speak about results. Each chapter draft, each slide and the handover e-mail is checked against this file, `banned_claims.md` and `banned_patterns.json`.*

## How to use this file

- Each entry has an ID, a class, the text and the evidence.
- **SAFE**: the text can stand alone.
- **CAVEAT**: the text must appear together with its caveat sentence, in the same paragraph.
- **Variants**: some entries give two or three versions. Use only the version that the named rule of `thesis/analysis_lock.md` (the "lock") gives. Never write two versions.
- `{{n:?}} [what]`: a number. A later agent replaces it with a key `{{n:KEY}}` of `thesis/numbers/numbers.json`. Never type the number. For facts that are not Study 2 results, the bracket also gives the expected value, so that the linking agent can check the key.
- `{{lit:X}}`: a constant of the design (a threshold, a floor, a seed). It is not a result.
- "Documented name": an identifier on the fact sheet of a story.
- Abbreviations, defined here once: AI (artificial intelligence), LLM (large language model), RAG (retrieval-augmented generation), CLI (command-line interface), JSON (JavaScript Object Notation), OWASP (Open Worldwide Application Security Project), ASVS (Application Security Verification Standard), F1 (the harmonic mean of precision and recall), pp (percentage points: 100 times the difference of two rates), d_z (Cohen's effect size for paired data), kappa (Cohen's agreement measure, corrected for chance), EE1 to EE3 (research questions 1 to 3; EE comes from the Greek ΕΕ), SHA-256 (a file fingerprint), NIST (US National Institute of Standards and Technology), CVSS (Common Vulnerability Scoring System), SSDLC (secure software development life cycle), GPT (a family of OpenAI models; here a rater), PKCE (Proof Key for Code Exchange), S, G and U (the review labels: supported and correct project-specific constraint, generic but correct, unsupported or wrong), V1 to V4 (the sensitivity rows of LOCK section 6), E1 to E6 (the error codes of the story check).
- `{{n:KEY}}`: the display string of that key replaces it. Some display strings already hold "p =", "pp" or "(exploratory, added after the results were read)". Never type these words again next to the key.
- A key with the status `exploratory` in `numbers.json` needs the word "exploratory" in the same sentence or paragraph.

Short names for sources (all under `/Users/georgeg/Documents/Uni Docs/Thesis/` unless the path starts with `/`):

| Short name | File |
|---|---|
| NB | `coded_project/secreqgen/docs/RAG_ABLATION_LAB_NOTEBOOK.md` (lab notebook) |
| AUD | `coded_project/secreqgen/docs/RAG_RETRIEVAL_AUDIT_2026-05-19.md` |
| LOCK | `thesis/analysis_lock.md` |
| PLAN | `MASTER_PLAN_2026-11-14.md` |
| S2 | `coded_project/real_test_cases/study2/` |
| AN | `coded_project/secreqgen/scripts/analyze_study2.py` |
| COR | `podcast-so-far/corrections.md` |
| SEALED | `final_week/reports/_sealed/` |
| MEM | `/Users/georgeg/.claude/projects/-Users-georgeg-Documents-Uni-Docs-Thesis/memory/` |
| RECOUNT | `presentation/council/recount-1278.md` |

---

## 1. The audit of 19 May 2026 and what it made not valid

### SW-01 (SAFE)
> Until 19 May 2026, the retriever kept only passages with a cosine similarity of {{n:fact.threshold.old}} or more. With the embedding model all-mpnet-base-v2 on these documents, the best matches scored about {{n:?}} [range of real top cosine scores in the audit: about 0.45 to 0.65]. So in the audited matrix of 17 to 19 May no passage passed, and the retriever returned its fallback sentence "{{n:fact.retriever.fallback_string}}" ({{n:fact.retriever.fallback_length}} characters), with no error and no warning. The fix set the threshold to {{n:fact.threshold.locked}}. This value came from the observed top scores, with no held-out set. It is a gate for retrieval, not an outcome measure.

Evidence: AUD lines 12-23, 201, 242-243, 268-271, 295; `coded_project/secreqgen/src/secreqgen/config.py:101`; COR:11 and COR:14 (some December ingestion queries scored 0.722 and 0.727, so "no passage passed" is proved only for the audited matrix); SEALED/deck_qa.md section 7, Q3 (HANDOFF lines 317 and 362).

### SW-02 (SAFE)
> The audited matrix of 17 to 19 May holds {{n:?}} [archived story-runs of the pre-audit 16-cell matrix: 1,280] story-runs ({{n:fact.audit.cells_recounted}} cells, {{lit:10}} runs, {{lit:8}} stories). Of these, {{n:fact.audit.fallback_recounted}} logged a retrieval, and each of these retrievals returned the fallback sentence. In the other two story-runs, the reply of gemma4 failed JSON parsing before the record was saved.

Evidence: RECOUNT lines 3-7; AUD lines 71-74; MEM/project_review_findings_2026-11-02.md item 8.

### SW-03 (CAVEAT)
> The earlier experiments kept no retrieval record: the runs of December 2025 and January 2026, the pilots of 3 and 4 May, Path A of 5 May and the qwen3.6 sub-test of 15 and 16 May. They ran with the same threshold of {{lit:0.7}}, so the thesis treats them as runs with no working retrieval.

Caveat to add: "The files cannot prove this for each earlier query, but in either case these results are not valid as RAG results."

Evidence: COR:13-14; AUD line 483.

### SW-04 (SAFE)
> Each result from before 19 May 2026 measures a change of prompt structure, because the RAG prompt held the fallback sentence and no document text. The thesis never cites such a result as a RAG result. Appendix E lists these results as not valid.

Evidence: AUD lines 19-33; LOCK 2.1; project `CLAUDE.md`, section "Which documents to trust".

### SW-05 (CAVEAT)
> After the fix, retrieval returned real text. The 41-character check ran on each raw run of the {{n:may.n_cells}} cells of the May matrix that the thesis uses. The number of cells with one or more story-runs whose retrieval text has {{n:fact.retriever.fallback_length}} characters is {{n:may.n_cells_retrieval_failure}}.

Caveat to add: "The check runs on each raw run before a number is used. A cell that fails it is a retrieval failure and leaves the summary."

Evidence: LOCK 10.1; SEALED/science_claims.md C2; the check command in the project `CLAUDE.md`.

### SW-06 (SAFE)
> The audit is a methodological finding. The treatment (retrieval) failed silently, no check caught it for months, and the invalid runs still gave repeatable statistics. Repeatable is not the same as valid. What held in May is repeatability: the same pipeline gave the same verdicts when it ran again. The May model builds cannot be recovered, so the thesis calls the May results repeatable, not reproducible.

Evidence: AUD lines 29-33; COR:37; MEM/project_review_findings_2026-11-02.md item 7.

---

## 2. The tool and the pipeline

### SW-07 (SAFE)
> SecReqGen is a CLI tool. It generates security requirements from user stories with local LLMs that Ollama serves, with or without project documentation. It has four stages: ingestion, retrieval, generation and evaluation.

Evidence: `coded_project/secreqgen/src/secreqgen/` (modules `ingestion`, `retrieval`, `generation`, `evaluation`); project `CLAUDE.md`, section "Architecture".

### SW-08 (SAFE)
> The thesis configuration retrieves documentation passages (dense search, then a cross-encoder reranker over 30 candidates) and adds the hits of a code-search agent. The agent writes grep patterns and searches the source repository of the project. So the model receives documentation and code, not documentation only.

Evidence: `coded_project/secreqgen/scripts/run_cross_family_winning_config.py:268-276`; SEALED/study2.md A3; SEALED/opus_examiner.md F6.

### SW-09 (SAFE)
> The scripts, not the CLI, run the thesis configuration: `scripts/run_cross_family_winning_config.py` for the May matrix and `scripts/run_study2.py` for Study 2.

Add "The user guide says so." only after the user guide exists and says it.

Evidence: PLAN section 5 (Day 2); `thesis/outline.md` section 4.7; project `CLAUDE.md` ("The thesis's winning configuration lives in scripts/").

### SW-10 (SAFE)
> The registered "zero-shot" arm is a no-documentation baseline. In the May matrix after the audit and in Study 2, it still receives the system prompt, the system context of the project and the worked examples, so it is not unaided memory. Before 20 May the baseline had no worked examples.

Evidence: COR:31-33; `prompt_user_non_doc` of the Study 2 arm A records (it holds the system context and the worked examples); SEALED/science_claims.md "Never say"; SEALED/risk_register.md section 3.

### SW-11 (SAFE)
> Each requirement carries a category label from the chapters V1 to V14 of OWASP ASVS version 4.0. The label is a topical mapping, not a compliance verdict. The registered plan cites version 5.0, and no measure in the thesis checks coverage of ASVS.

Evidence: `coded_project/secreqgen/data/winning_prompts_idea21/system_prompt.txt` line 2; SEALED/deck_qa.md Q20; SEALED/opus_examiner.md section 2 (EE1); LOCK 11.2.

---

## 3. The May matrix (after the audit)

### SW-12 (SAFE)
> After the audit, the May matrix ran {{lit:4}} generator models on {{n:fact.may.n_projects}} projects ({{n:may.n_cells}} cells). Each project has {{lit:8}} stories ({{n:fact.may.n_stories}} stories in total), and each story ran {{n:fact.params.repeats_may}} times in each arm. The archived timers add up to about {{n:?}} [hours of generation in the post-audit May matrix, from the archived timers: about 42] hours of generation.

Evidence: LOCK 10.1-10.2; COR:21, 24; MEM/project_review_findings_2026-11-02.md item 9.

### SW-13 (CAVEAT)
> The unit of the May matrix is the story. For each cell, the primary test is the exact Wilcoxon test on the per-story F1 score, RAG minus the no-documentation baseline. It gave p below {{lit:0.05}} in {{n:may.summary.f1.n_cells_p_below_0_05}} of the {{n:may.n_cells}} cells.

Caveat to add: "The analysis lock fixed this method after the May values were read, so this count is exploratory. Per-run tests treat near-identical repeats at temperature {{n:fact.params.temperature_may}} as cases, so they appear only in an appendix, labelled "per run, not independent", and they are never evidence. With 8 stories the smallest p is {{lit:0.0078}}, so the thesis uses no Bonferroni level for 20 cells."

Evidence: LOCK 1.1, 1.3, 3.2, 10.3-10.5; COR:21-23; status `exploratory` of the key `may.summary.f1.n_cells_p_below_0_05`.

### SW-14 (SAFE)
> An AI model wrote the ground truth of the {{n:fact.may.n_stories}} May stories, with 3 to 4 requirements for each story ({{n:fact.may.n_ground_truth}} in total). So the May F1 score compares AI output with an AI-written answer key. With a match threshold of {{n:fact.params.match_threshold}}, F1 depends strongly on phrasing: a correct requirement on PKCE (Proof Key for Code Exchange) scored a similarity of {{n:?}} [similarity of the PKCE example in the audit: 0.806] and counted as zero.

Evidence: PLAN finding 13; LOCK 10.6; AUD lines 24-28, 76-90; MEM/project_study2_audit_2026-11-14.md ("AI wrote them").

### SW-15 (SAFE)
> In the May matrix, the template of the documented arm added instructions and three worked examples that the baseline template did not have. One of these examples is word for word a Bitwarden ground-truth requirement (PBKDF2-SHA256 with at least 600,000 iterations). So the May F1 contrast measures documentation together with these prompt differences, and the PBKDF2 value is never evidence that a model used the documentation. The Argon2id values in the shared worked example come from the OWASP Password Storage Cheat Sheet.

Evidence: MEM/project_review_findings_2026-11-02.md items 1, 3 and 5; COR:27-28; `coded_project/real_test_cases/bitwarden/ground_truth.json:24`.

### SW-16 (SAFE)
> The pipeline field `hallucination_rate` is the no-match rate: the share of generated requirements whose best similarity to every ground-truth item is below {{lit:0.70}}. It measures disagreement with a small answer key, not invention.

Evidence: COR:40; LOCK 10.6; `coded_project/secreqgen/src/secreqgen/evaluation/metrics.py:30`.

### SW-17 (CAVEAT)
> An automated judge (llama3:8b) rated {{n:?}} [range of the share of requirements that the content judge rated relevant, Codex recount: 92.2 to 100 percent] of the requirements as relevant, in both arms, on the first run of each May cell. The read of about 920 May requirements, called a "manual deep read" in the notes, was done by the AI assistant.

Caveat to add: "The judge was never calibrated against humans. The result says only that this screen cannot separate the arms. It says nothing about correctness. Before the blinded review of Study 2, no human checked the correctness of a requirement."

Evidence: SEALED/science_claims.md C12; COR:34-35; NB:1336-1340.

### SW-18 (CAVEAT)
> On the five Mastodon probe stories of May (lab notebook section 11), the no-documentation runs cited {{n:?}} [distinct docs-only identifiers over 5 runs, baseline, qwen3 and qwen3.6, Codex recount: 0.0 and 0.2] distinct names that only the documentation contains, and the RAG runs cited {{n:?}} [the same, RAG arm: 7.2 and 6.6]. None of the counted strings is in the shared templates, and strings that a story names are left out of its count.

Caveat to add: "The AI assistant wrote these five stories, and they cover one project and two models. They are also the Mastodon stories of Study 2, so for Mastodon Study 2 re-uses them and is not an independent replication. Together with the May F1 results, the probe is at most evidence toward two regimes (ordinary stories and stories that need the documents). This is a hypothesis."

Evidence: NB:1330-1333 (recount), 1033-1052, 1097-1100; MEM/project_review_findings_2026-11-02.md item 2; SEALED/opus_examiner.md section 2 ("Two regimes").

### SW-19 (SAFE)
> The May pilot of extract-then-cite (idea 21, lab notebook section 12) is withdrawn. Its prompts held the answer vocabulary of the probe, and its baseline arm had lost the worked examples. The thesis never cites its reported numbers. Arm C of Study 2 tests extract-then-cite again with repaired prompts.

Evidence: NB:1312-1329; MEM/project_idea21_validity.md items 1 and 2; COR:17.

---

## 4. Study 2: question and design

### SW-20 (SAFE)
> Study 2 asks one narrow question. On stories whose correct security requirements depend on documented, project-specific configuration, does a model that receives the documentation name the documented settings in its requirements? And does an extract-then-cite step add anything when the passages stay fixed? An AI assistant wrote (or, for Mastodon, re-used) the {{n:fact.study2.n_stories}} stories so that they need the documentation. So the result does not estimate the effect of documentation on ordinary user stories.

Evidence: NB:1382-1386; SEALED/opus_study2_instrument.md (c) and safe wording 4; SEALED/opus_study2_numbers.md section 10.

### SW-21 (SAFE)
> Study 2 used 3 projects (Mastodon, Keycloak and Bitwarden) with 5 stories each. It had four arms: A, no documentation; B, stored retrieved passages; C, the same passages plus a list of names that an extractor took from them; D, the whole documentation corpus, only where it fits a context window of {{lit:98,304}} tokens. Two generators, qwen3.8:27b and gemma4:26b, ran each story in each arm {{lit:3}} times at temperature {{lit:0.1}}. The code-search agent and the extractor are always the other model. Arm D did not run for Keycloak, because its corpus is too large, as registered.

Evidence: NB:1388-1403; LOCK 4.8; the six `S2/<project>/results/<model_slug>/manifest.json` files.

### SW-22 (SAFE)
> Study 2 made {{n:s2.count.generations_ok}} successful generations with {{n:s2.count.requirements}} requirements. Each generation had up to three JSON parse attempts. Inside the kept records, {{n:s2.count.parse_retries}} parse attempts were repeats after a failed parse. {{n:s2.count.error_lines_superseded}} generation failed all its parse attempts and succeeded on the registered single retry. So {{n:s2.count.error_records_after_retry}} records failed after the retry.

Evidence: NB:1460-1465 (its "1 JSON-parse failure" counts only the retried generation); the six `records.jsonl` files (field `llm_calls`); LOCK 4.7; SEALED/study2.md B1 and B3 (e).

### SW-23 (SAFE)
> Retrieval ran one time for each project, model and story. Arms B and C reused the stored passages in each repeat, so C minus B isolates the extraction step. The two models received different passages, because the other model wrote the grep patterns. So the thesis compares arms only inside one model, and it does not compare the models. Code search did run: each story has at most {{lit:8}} stored passages, and {{n:?}} [lowest and highest number of code-file passages among the stored passages of one story, over the 15 stories and both models] of them are code files. The field `n_code_chunks_guess` in `retrieval_frozen.json` is always 0 because of a defect in that field.

Evidence: SEALED/study2.md A4; SEALED/opus_study2_instrument.md (d); SEALED/opus_examiner.md F6; `coded_project/secreqgen/scripts/run_study2.py:309`; the passage headers in the six `retrieval_frozen.json` files. Do not copy "3 to 5 of 8" from SEALED/opus_examiner.md section 1: some Mastodon stories have only 5 to 7 stored passages, and some stories have fewer than 3 code passages.

### SW-24 (SAFE)
> The user template of arms B, C and D adds instructions to use and cite the documentation; the user template of arm A has none. The system prompt is the same in all four arms, and it has a general citation rule. So the thesis names the treatment "documentation with instructions to use and cite it". The template of arm B also tells the model to cite a list of names that only arm C receives. So C minus B isolates the list of names together with its own cite instruction. Arm B of Study 2 uses this template, so it is not the same "RAG" arm as in the May matrix.

Evidence: PLAN finding 3; LOCK 1.4 (d); `coded_project/secreqgen/data/winning_prompts_idea21/rag_user_prompt.txt:144-170`; field `prompt_system` of the Study 2 records ("GROUNDED CITATION RULE" in each arm); SEALED/opus_study2_instrument.md (a); SEALED/opus_examiner.md F4, F12 item 10 and Q9.

### SW-25 (SAFE)
> The primary outcome starts from each requirement. A requirement scores 1 when its text names at least one identifier from the fact sheet of its story that the non-documentation part of the prompt did not contain (the system prompt, the template, the story and the system context). Else it scores 0. The value of a record is the mean over its requirements, the value of a story is the mean over its runs, and the rate of a cell is the mean over its stories. The match is a case-sensitive substring match. So a fact-sheet entry that is a prefix, for example `OIDC_`, also counts each longer name that starts with it, and a short entry can match inside a longer word. The sensitivity rows V2 and V3 check this.

Evidence: NB:1405-1410; LOCK 4.1-4.5 and 6 ("Why"); AN lines 37-48 and 133-147; SEALED/opus_examiner.md F2 (prefix entries) and F5.

### SW-26 (SAFE)
> The outcome measures that documented names were copied into the requirements. It does not measure that a requirement is correct. A requirement that names a setting can still give wrong advice about it.

Evidence: SEALED/opus_examiner.md Q8; SEALED/opus_study2_numbers.md section 10; SEALED/opus_study2_instrument.md (c).

### SW-27 (CAVEAT)
> An AI assistant drafted the stories and fact sheets of Keycloak and Bitwarden from the same documentation that the retriever indexes. The Mastodon stories are the five probe stories of May, and their fact sheets come from the May ground truth and the vocabulary of lab notebook sections 11 and 12.

Caveat to add: "So the direction of B minus A was almost certain before the run. The sizes, the rate of arm A and the effect of extraction were not."

Evidence: line 5 of `S2/mastodon/stories.json`, `S2/keycloak/stories.json` and `S2/bitwarden/stories.json`; COR:7; SEALED/opus_study2_instrument.md (c); SEALED/opus_examiner.md F5 and Q2.

### SW-28 (SAFE)
> The question, the design, the outcome, the three contrasts and the predictions were written in section 14 of the lab notebook. They were committed to git {{n:fact.registration.minutes_commit_to_first_record}} before the first Study 2 record. After that commit, the run script got smoke fixes (prompt-only JSON, tolerant agent parsing) before the run, and the analyzer got one change after the run: it keeps the last line of a retried record. The text of section 14 did not change; later text was added as addenda. This is a registration inside the lab notebook, not an entry in an external registry. The word "pre-registered" applies only to what section 14 names.

Evidence: keys `fact.registration.commit_hash`, `fact.registration.commit_time`, `fact.registration.first_record_time`; commit `4ca9166` (2026-11-02 00:35:45), commit `70805e2` (02:25:43, run script) and commit `41c56d0` (06:55:47, analyzer: last line for each story, arm and run) in `coded_project/secreqgen`; SEALED/opus_study2_instrument.md (h); PLAN section 1 ("What is solid"); COR:42.

### SW-29 (SAFE)
> The thesis lists these deviations from section 14. (a) The p-values come from the exact test, not from the default of the scipy library. (b) No JSON-mode option was sent, because the runtime of these models does not support it; all arms used prompt-only JSON with up to three parse attempts. (c) The Keycloak and Bitwarden stories ran while their status was "DRAFT". (d) Arms B, C and D also received instructions to use and cite the documentation. (e) The pooled tests were added after the results were read. (f) The review sheet does not show the documentation that the model received, and the raters are one human and two AI raters. (g) The registered name "unsupported" changes to "documented names absent from the supplied documentation". (h) Study 2b and the threat agent mapping step break the rule "no new inference after Friday 6 November 2026". (i) The content-quality judge is not delivered. (j) Section 15 (b) promised a new run of each story that the review changes. No story runs again: the corrected key gives a sensitivity row instead.

Evidence: LOCK 1.4 (a) to (i) and 6.4; NB:1441, 1445-1454, 1468, 1530-1536, 1556-1559.

### SW-30 (CAVEAT)
> The stories and fact sheets stay as they were run, because they are the scoring key. Their hashes match the manifests. On 14 November AI models cross-checked the fact sheets: GPT-6 Astra and Gemini 4 Argon checked the 10 Keycloak and Bitwarden stories, and then two Claude verifiers and a Claude arbiter checked all 15 stories. The accepted corrections are in a separate file, committed with its SHA-256 hash before V4 is computed, and they give the sensitivity row V4. The key as run stays primary.

Caveat to add: "The author approved the list of corrections as a whole. He did not verify its technical content. If he has not approved it when the sensitivity rows are computed, V4 is "not delivered"."

Evidence: LOCK 1.4 (c) and 6.4; NB:1468; PLAN decision 5; field `dataset_sha256` in the six manifests; SEALED/study2.md B5.

---

## 5. Study 2: the outcome and each contrast

### SW-31 (SAFE)
> With 5 stories, the smallest two-sided p of the exact Wilcoxon test is {{lit:0.0625}}. So no single project of Study 2 can pass {{lit:0.05}}, whatever the data. The thesis writes this floor with its meaning: "p = {{lit:0.0625}}, the smallest value that 5 stories can give". When a zero difference makes n smaller, it writes "the smallest value that 4 non-zero differences can give".

Evidence: LOCK 3.2-3.3; NB:1488; `thesis/numbers/stats.py` (`wilcoxon_exact`, field `p_min`).

### SW-32 (SAFE)
> The registered primary contrast, C minus B, comes first. Its mean difference ranged from {{n:?}} [lowest cell mean of C minus B, display with sign and "pp"] to {{n:?}} [highest cell mean of C minus B, display with sign and "pp"], and it was above zero in {{n:?}} [cells with a mean C minus B above zero] of 6 cells. No cell can pass {{lit:0.05}}, so the verdict for C minus B is "inconclusive". This is a design fault that the thesis reports: with 5 stories for each cell, the registered primary test could not pass {{lit:0.05}} whatever the data.

Evidence: LOCK 5.1-5.2 and 11.1; NB:1414; `S2/analysis_2026-11-02.json` field `per_story`; `thesis/numbers/stats.py`; keys `s2.<model>.<project>.c_minus_b.mean_pp` (six cells); SEALED/opus_examiner.md F3 and Q1.

### SW-33 (CAVEAT)
> B minus A is a registered secondary contrast. It was above zero in {{n:?}} [cells with a mean B minus A above zero, key as run] of 6 cells; section 14 predicted "above zero in every project". Its mean difference ranged from {{n:?}} [lowest cell mean of B minus A, display with sign and "pp"] to {{n:?}} [highest cell mean of B minus A, display with sign and "pp"], and d_z ranged from {{n:?}} [lowest cell d_z of B minus A] to {{n:?}} [highest cell d_z of B minus A]. Under gemma4:26b, {{n:s2.gemma.pooled.b_minus_a.n_pos}} of 15 stories had a difference above zero; under qwen3.8:27b, {{n:s2.qwen.pooled.b_minus_a.n_pos}} of 15. These two counts add the three projects of one model; they are counts of stories, not tests.

Caveat to add: "The exact p of each cell was: Mastodon {{n:s2.gemma.mastodon.b_minus_a.p}} and {{n:s2.qwen.mastodon.b_minus_a.p}}; Keycloak {{n:s2.gemma.keycloak.b_minus_a.p}} and {{n:s2.qwen.keycloak.b_minus_a.p}}; Bitwarden {{n:s2.gemma.bitwarden.b_minus_a.p}} and {{n:s2.qwen.bitwarden.b_minus_a.p}} (gemma4:26b first, then qwen3.8:27b). With 5 stories no cell can pass {{lit:0.05}}. The value of d_z is not stable with 5 stories. Arm A never saw the documentation, so the direction of B minus A was almost certain before the run (SW-27). The two models share the stories, so the 15 stories under each model are not 30 cases. The treatment is documentation with instructions to use and cite it, and the outcome counts documented names, not correctness."

Evidence: NB:1419-1420 and 1490-1497; LOCK 3.4, 5.1, 5.3 and 11.4; `S2/analysis_2026-11-02.json`; `thesis/numbers/stats.py`; SEALED/opus_examiner.md Q2. The keys `s2.<model>.pooled.b_minus_a.n_pos` have the status `exploratory` because they belong to the pooled block; the count itself is the sum of the three registered `n_pos` keys of that model. Do not put the pooled p beside these counts.

### SW-34 (CAVEAT)
> Without documentation, the rate of arm A was {{n:?}} [lowest cell rate of arm A] to {{n:?}} [highest cell rate of arm A]. A documented name that a requirement cites, but that is not in the documentation the model received, is a "documented name absent from the supplied documentation". In arm A each cited name is of this kind; the highest mean was {{n:?}} [highest mean distinct absent names per story in arm A, with its cell] distinct names for each story. This count only sees names on the fact sheet, so it cannot detect an invented name.

Caveat to add: "These names came from the model, not from the prompt. Training-data contamination is a plausible explanation, not an established one. The design cannot exclude it or confirm it, because the renamed-identifier control did not run."

The cell values for a table: keys `s2.<model>.<project>.rate.a` and `s2.<model>.<project>.absent.a` (six cells each).

Evidence: LOCK 4.6; NB:1474-1476, 1510-1514; AN lines 47-48 and 131-147; SEALED/opus_study2_numbers.md section 9; COR:36.

### SW-35 (CAVEAT)
> D minus B was {{n:s2.gemma.mastodon.d_minus_b.mean_pp}} ({{n:s2.gemma.mastodon.d_minus_b.p}}) on Mastodon and {{n:s2.gemma.bitwarden.d_minus_b.mean_pp}} ({{n:s2.gemma.bitwarden.d_minus_b.p}}) on Bitwarden under gemma4:26b, and {{n:s2.qwen.mastodon.d_minus_b.mean_pp}} ({{n:s2.qwen.mastodon.d_minus_b.p}}) on Mastodon and {{n:s2.qwen.bitwarden.d_minus_b.mean_pp}} ({{n:s2.qwen.bitwarden.d_minus_b.p}}) on Bitwarden under qwen3.8:27b. Section 14 predicted "similar citation at 10 times the prompt tokens or more", and the thesis says for each cell whether this prediction held. A table beside it gives, for each story, the prompt tokens (keys `s2.<model>.<project>.prompt_tokens_per_story.b` and `.d`) and the seconds (keys `s2.<model>.<project>.seconds_per_story.b` and `.d`). The coverage table gives the share of fact-sheet identifiers that the stored arm B passages contain: {{n:?}} [coverage share, Mastodon] for Mastodon, {{n:?}} [coverage share, Keycloak] for Keycloak and {{n:?}} [coverage share, Bitwarden] for Bitwarden.

Caveat to add: "The coverage table is a description with no test. Two corpora cannot show a cause, and corpus size explains no contrast. No cell can pass {{lit:0.05}}." Only if the coverage table and D minus B agree, the thesis may add the description: "D minus B was larger where the stored passages held fewer of the documented names." Never write that pasting the corpus "helped" or "beats" retrieval.

Evidence: LOCK 5.5 and 6.5; NB:1415-1416 and 1421-1422 (the prediction); SEALED/opus_examiner.md F6 and Q14; SEALED/deck_qa.md section 3, items 6 and 7 (do not quote the latency sentence of NB:1551-1552).

### SW-36 (CAVEAT)
> Exploratory, added after the results were read: pooled over the 3 projects within one model (15 stories; 10 for D minus B), the exact test gave, under gemma4:26b, {{n:s2.gemma.pooled.c_minus_b.p}} for C minus B, {{n:s2.gemma.pooled.b_minus_a.p}} for B minus A and {{n:s2.gemma.pooled.d_minus_b.p}} for D minus B; under qwen3.8:27b, {{n:s2.qwen.pooled.c_minus_b.p}}, {{n:s2.qwen.pooled.b_minus_a.p}} and {{n:s2.qwen.pooled.d_minus_b.p}} in the same order.

Caveat to add: "The two models share the stories, so their pooled tests are not two pieces of evidence. No pooled p enters a verdict, and the thesis never leads with a pooled p."

Each p display already ends with "(exploratory, added after the results were read)". Do not write "p =" before a key: the display string starts with it.

Evidence: LOCK 5.3 and 11.6; NB:1499-1505 and 1534-1535; SEALED/opus_study2_numbers.md section 6 (the exact p and the scipy p differ).

### SW-37 (CAVEAT)
> In the sensitivity rows, B minus A was above zero in {{n:?}} [cells, V1 case-insensitive match], {{n:?}} [cells, V2 whole-token match], {{n:?}} [cells, V3 whole-token match without the generic names] and {{n:?}} [cells, V4 corrected key, or the words "not delivered"] of 6 cells.

Caveat to add: "A sensitivity row repeats the registered contrasts with another match rule or another key. It never replaces the registered row, and it gets no pooled test. An AI auditor wrote the list of 35 generic names of V3 after the results were known, and the thesis prints that list."

Use only after the sensitivity rows exist: on 14 November the key `s2.sens.status` says "not computed yet".

Evidence: LOCK 6.1-6.4; `thesis/numbers/sensitivity_generic_names.json` (field `names`, 35 entries); `thesis/numbers/README.md` (keys `s2.sens.*` are reserved).

### SW-38 (CAVEAT, use only after the label lock and the marking)
> The open screen found {{n:?}} [distinct code-like names "not found", for each project, model and arm] code-like names that no documentation file, stored passage or repository file contains and that the non-documentation prompt did not give. After the label lock, the author marked each pooled name, with arm and model hidden: {{n:?}} [names marked invented] invented, {{n:?}} [names marked generic] generic and {{n:?}} [names marked real] real.

Caveat to add: "The screen gives an upper bound with no test. It is not a hallucination rate."

Evidence: LOCK 6.6; `coded_project/secreqgen/scripts/study2_names.py` (functions `extract_names`, `requirement_text`); PLAN finding 4.

---

## 6. Study 2: the three verdicts

Each Study 2 verdict names its scope (LOCK 11.6): "15 stories that were written to need the documents, 3 projects, 2 models". It also gives the number of stories that the cross-check marked with code E6 (a good answer is possible with no documents): {{n:?}} [stories with code E6 in `study2/story_check/crosscheck_2026-11-14.json`].

### SW-39 (SAFE, use the variant that LOCK 11.2 and the key `may.ee1.verdict` give)
> Variant "not shown": EE1 (recall): the claim "RAG gives a higher recall than zero-shot" is not shown. The rule needs a mean per-story recall difference above zero, with p below {{lit:0.05}}, in 11 or more of the {{n:may.n_cells}} May cells; {{n:may.ee1.n_cells_pass}} cells passed.

> Variant "shown": EE1 (recall): the claim "RAG gives a higher recall than zero-shot" is shown in {{n:may.ee1.n_cells_pass}} of the {{n:may.n_cells}} May cells.

Text that goes with both variants: "The mean per-story recall ranged from {{n:may.ee1.rag.recall_min}} to {{n:may.ee1.rag.recall_max}} with RAG and from {{n:may.ee1.zero_shot.recall_min}} to {{n:may.ee1.zero_shot.recall_max}} without documentation; the difference ranged from {{n:may.ee1.diff.recall_min}} to {{n:may.ee1.diff.recall_max}}. This rule is exploratory: it was set after the May values were read. An AI wrote the ground truth, the RAG template of May also added instructions and worked examples (SW-15), and no measure checks coverage of OWASP ASVS. "Zero-shot" is the registered name of the no-documentation baseline (SW-10)."

Evidence: LOCK 1.1, 10 and 11.2; keys `may.ee1.*` (status `exploratory`); PLAN section 2, item 2 (expected verdict "not shown").

### SW-40 (CAVEAT, use the variant that LOCK 11.3 gives, only after the key is opened)
> Variant "not shown": EE2 (false positives and hallucination): not shown by the automated measures. With the human labels, the share of U (unsupported or wrong) was {{n:?}} [U share with documents, arms B to D, with exact 95 percent interval] with documents and {{n:?}} [U share in arm A, with exact 95 percent interval] in arm A, and the Fisher test gave {{n:?}} [two-sided Fisher exact p for U; the display holds "p ="].

> Variant "shown": EE2 (false positives and hallucination): shown for the review sample. With the human labels, the share of U was lower with documents ({{n:?}} [U share with documents]) than in arm A ({{n:?}} [U share in arm A]); the Fisher test gave {{n:?}} [Fisher exact p for U; the display holds "p ="]; and the majority labels also gave a lower share of U with documents ({{n:?}} [items with no majority, left out]).

Text that goes with both variants: "The automated measures cannot answer EE2. The no-match rate measures disagreement with a small answer key, and the count of names absent from the supplied documentation only sees names on the fact sheet."

Caveat to add: "The 60 items were not sized for this test, so its power is low, and "not shown" is not proof that there is no difference. The human labels come from one rater, who is also the author of the system."

Evidence: LOCK 7.5, 7.7, 7.8 and 11.3; PLAN section 2, item 2 (expected wording "not shown by automated measures, with the review result").

### SW-41 (CAVEAT, use the variant that LOCK 11.4 gives)
> Variant (a) and (b) hold: EE3, level 1 (use of documented names): shown for the use of documented names, on stories that were written to need the documents.

> Variant only (a) holds: EE3, level 1 (use of documented names): shown under the registered key only.

> Variant neither: EE3, level 1 (use of documented names): not shown.

If V4 is "not delivered", part (b) uses V2 and V3 only, and the verdict says so.

Caveat to add, with the variants (a) and (b) and only (a): "The same direction in all 6 cells; no single cell of 5 stories can pass a test; the two models share the stories." With each variant: "The scope is 15 stories that were written to need the documents, 3 projects and 2 models; {{n:?}} [stories with code E6] of them were marked E6 by the cross-check. The treatment is documentation with instructions to use and cite it. The outcome counts documented names, not correctness." Change the treatment sentence only if Study 2b gives "the documents carry most of the gain" (SW-46).

Note for the orchestrator: LOCK 11.4 says that the sentence "the same direction in all 6 cells" goes with each verdict. With the variant "neither", part (a) failed, so that sentence would be false. This file does not use it with "neither".

Evidence: LOCK 11.4 and 11.6; PLAN section 2, item 2.

### SW-42 (CAVEAT, use the variant that LOCK 11.5 gives, only after the key is opened)
> Variant "not shown": EE3, level 2 (correct project-specific requirements): not shown for correctness.

> Variant "shown": EE3, level 2 (correct project-specific requirements): shown for the review sample. With the human labels, the share of S was higher with documents ({{n:?}} [S share with documents]) than in arm A ({{n:?}} [S share in arm A]); the Fisher test for S gave {{n:?}} [Fisher exact p for S; the display holds "p ="]; and the majority labels agree.

Caveat to add: "The 60 items were not sized for this test, so its power is low, and "not shown" is not proof that there is no difference. The human labels come from one rater, who is also the author of the system."

Evidence: LOCK 7.8, 7.9 and 11.5.

---

## 7. Study 2b: documents and instructions

### SW-43 (SAFE, this describes the design; use the past tense only for the parts that ran)
> Study 2b asks a second question: did the documents make the models name documented settings, or did the instruction to cite them? It switches two things on and off, on the same 15 stories, the same stored passages and the same two models. Arm A gets neither, N1 gets the documents only (the prompt of arm A plus the passages in a plain block), I0 gets the "use and cite" instructions only (the prompt of arm B with the passages replaced by one fixed line), and B gets both. A and B are the registered arms. A and B also run one more time on the same night to check drift. Arm N0 (documents with each "cite" sentence removed, also from the system prompt) runs last and gives a strict lower limit. The arm N1 keeps the system prompt of arm A, which has a general citation rule (SW-24).

Evidence: PLAN section 6; LOCK 8.1.

### SW-44 (SAFE, use only after the run)
> Study 2b breaks the rule "no new inference after 6 November 2026". The audit of 14 November caused it, not the size of any result. It ran one time, and the thesis reports it whatever the result. Section 16 of the lab notebook registered it before the run, after the results of Study 2 were known.

Evidence: PLAN section 6 ("What the note must say"); LOCK 1.4 (h) and 8.6.

### SW-45 (SAFE)
> K1 is N1 minus A: the effect of the documents. K2 is B minus N1: the effect of the instructions. K1 plus K2 is the registered B minus A. Each is tested for each model on 15 stories with the exact Wilcoxon test. There are four tests, so each must give p below {{lit:0.0125}}. The share S is the mean of K1 divided by the mean of the registered B minus A, for each model, and both models must be in the same band.

Evidence: PLAN section 6; LOCK 8.2-8.3.

### SW-46 (SAFE, write exactly one variant, the one that LOCK 8.4 gives)
> Variant S of {{lit:0.70}} or more in both models, and K1 passes in both: "The documents carry most of the gain."

> Variant S below {{lit:0.40}} in both models, and K2 passes in both: "The instructions carry most of the gain; the documents were named mainly when the prompt demanded it."

> Variant each other case: "Mixed: the share S was {{n:?}} [S, gemma4:26b] under gemma4:26b and {{n:?}} [S, qwen3.8:27b] under qwen3.8:27b."

When the registered B minus A mean of a model is not above zero, use the sentence that section 16 of the lab notebook fixes.

Evidence: PLAN section 6 ("The sentences, fixed before the run"); LOCK 8.3-8.4 and 8.6.

### SW-47 (SAFE, conditional sentences)
> Always: "I0 minus A, a description with no test, was {{n:?}} [mean I0 minus A, gemma4:26b; the display holds "pp"] under gemma4:26b and {{n:?}} [mean I0 minus A, qwen3.8:27b; the display holds "pp"] under qwen3.8:27b." Add "The instructions alone produced almost no documented names." only if the mean I0 minus A is {{lit:5.0}} pp or less in both models.

> Drift: if the repeat of B differs from B by more than {{lit:8.0}} pp, or the repeat of A from A by more than {{lit:5.0}} pp, write: "For [model], the drift check failed, so the contrasts of that model are indicative."

Evidence: PLAN section 6; LOCK 8.4-8.5.

### SW-48 (SAFE, use only if the run did not start)
> Study 2b did not run. Section 16 of the lab notebook has a dated "not run" line. The thesis keeps the treatment name "documentation with instructions to use and cite it".

Evidence: PLAN section 6 (last paragraph).

---

## 8. The blinded review

### SW-49 (SAFE; the last sentence only after the AI raters ran)
> The blinded review has 60 requirements, sampled by project and arm from both models, with the seed {{lit:20261114}}. Each item of one story shows the same evidence: the story, the fact sheet with the corrections of codes E1 to E4, documentation excerpts for the fact-sheet identifiers, a table that says where a text search found each other code-like name, the system description that each generator received, and the source files of the story in the documentation folder. The fields id, category, priority and `source_references` are hidden; the form of `source_references` depends on the arm. The first sheet showed the documentation that each generator received, which revealed the arm, so it was rebuilt before the first label.

Last sentence, only if the files that were sent confirm it: "Only the review sheet and its evidence files went to the AI raters: requirements, stories, fact sheets and public documentation, with no name and no personal data."

Evidence: LOCK 1.4 (f), 7.1 and the change line of section 12; NB:1462-1464; PLAN finding 5 and section 8; SEALED/opus_study2_instrument.md (g).

### SW-50 (SAFE)
> The review has one human rater and two AI raters. The registered validation by 2 to 3 security professionals is "not delivered". The only human rater is the author, who also built the system, so the review can carry a self-review bias. AI raters are not human experts.

Evidence: PLAN section 8; LOCK 7.3 and 7.9; registered plan (`podcast-so-far/sources/registered-plan-2026-01-03.md:163, 227`).

### SW-51 (SAFE, use only after the events)
> The labels are S (supported and correct project-specific constraint), G (generic but correct) and U (unsupported or wrong). Their rules were fixed before the first label. The author labelled first, and his file was locked with a commit and a SHA-256 hash before an AI rater ran. Then Gemini 4 Argon and GPT labelled the same sheet with the same rules, two times each, with no file access; run 1 is the label of record. The key was opened one time, after all label files were locked. No rater joins the main result later.

Evidence: LOCK 7.2-7.4; PLAN section 8; `S2/review_v2/labelling_rules.md`.

### SW-52 (CAVEAT)
> With the human labels, the shares of S, G and U for each arm were {{n:?}} [shares of S, G and U for each arm, with exact Clopper-Pearson 95 percent intervals], with separate rows for the Gemma items and the Qwen items.

Caveat to add: "The 60 items were not sized for a test, so these shares are descriptive and their intervals are wide. Gemini and Gemma come from one company, so the Gemma rows stand apart."

Evidence: LOCK 7.5 and 7.8; `thesis/numbers/stats.py` (`clopper_pearson`).

### SW-53 (CAVEAT)
> Cohen's kappa was {{n:?}} [unweighted kappa, percentile bootstrap 95 percent interval and Landis and Koch band, for each pair of raters], and Fleiss' kappa for the three raters of record was {{n:?}} [Fleiss kappa, items with three valid labels].

Caveat to add: "Agreement between two AI raters, or between the author and an AI rater, is not agreement between human experts."

Evidence: LOCK 7.6; `thesis/numbers/stats.py` (`cohen_kappa`, `kappa_bootstrap`, `landis_koch`, `fleiss_kappa`).

### SW-54 (CAVEAT)
> The sheet hides the arm and the model of each item.

Caveat to add: "The review is blind to the arm label, not to the content. The human rater is the author of the system, and the text of a requirement can still hint at its arm: for example, a requirement can quote a documentation file, and arm C was told to cite a listed name in each requirement. Keycloak has no whole-corpus arm, so a Keycloak item cannot come from that arm."

Evidence: NB:1473-1478; SEALED/opus_study2_instrument.md (g); SEALED/risk_register.md R5.

---

## 9. The threat agent mapping step

### SW-55 (SAFE; the first three sentences only if the step was built, else use only the last sentence)
> The threat agent mapping step produces, for each user story, a short list of threat agents. Each entry has four fields from closed lists: the category of the agent, the access route, a capability level (three levels) and a relevance rank from 1 to 5. A second step, run by the other model family, links each entry to the requirements that address it. Before this step, the output format had a field for threats that no prompt filled; it is empty in all {{n:s2.count.requirements}} Study 2 requirements ({{n:?}} [Study 2 requirements with a threat mapping, from the field `n_threat_mappings`: 0]).

Evidence: PLAN section 7 and decision 2; SEALED/opus_examiner.md section 1 (threat mappings) and F10.

### SW-56 (SAFE, use only if the condition holds)
> The agent categories follow NIST SP 800-30, and the access routes follow CVSS.

Condition: use this sentence only if section 17 of the lab notebook records that a second model opened both standards. Else the thesis names no standard for the lists.

Evidence: PLAN section 7, condition 4.

### SW-57 (SAFE)
> The step is not a full threat model. It has no system diagram with trust boundaries, no threats for each element of a system, no designed response for each threat, no risk value and no check against real attacks. It is the narrow form of the registered item "threat category mapping".

Evidence: PLAN section 7 ("What it is not"); registered plan (`podcast-so-far/sources/registered-plan-2026-01-03.md:150`).

### SW-58 (SAFE, use only after the run)
> The step was added in the final week, after the main results were known. Section 17 of the lab notebook fixed its lists, thresholds and sentences before the run. The run had 90 threat calls (15 stories, 2 models, 3 repeats), 30 link calls and 15 control calls, which link the entries to the requirements of a different story. A threat call does not see the requirements, so it cannot copy them.

Evidence: PLAN section 7 ("The run", condition 2); LOCK 9.

### SW-59 (SAFE, write exactly one variant)
> Variant pass: "The threat agent mapping step is stable across repeats, and more specific to the story than a generic table."

> Variant failure: "The threat agent mapping step gives a generic list, not better than a checklist."

> Variant not built (the run did not start by Day 3 at 06:00): "The threat agent mapping step was not built. Threat modelling is not delivered, and the handover e-mail asks to drop the words from the title."

With the pass or the failure variant, add: "A failure is reported with the same weight as a pass. The author rated {{n:?}} [rated threat entries: 72, or 48 under the cut list] entries blind, and Gemini and GPT rated the same entries after his file was locked."

Evidence: PLAN section 7 (the sentences, the rated sample, the last paragraph); LOCK 9.

---

## 10. Limits and threats to validity

### SW-60 (SAFE)
> Study 2 ran locally on one computer (an Apple M4 Max) with Ollama {{n:s2.run.ollama_version}}. It used two model families (Qwen and Gemma) and three open-source projects with public documentation.

Do not say that the May matrix ran on the same hardware: the May records do not show it.

Evidence: NB:1490-1491; the six Study 2 manifests (fields `host`, `ollama.version`).

### SW-61 (SAFE)
> The registered validation by 2 to 3 security professionals is not delivered. These registered or planned items are also not delivered: the calibration of the {{lit:0.85}} match threshold, the content-quality judge over the Study 2 records, the renamed-identifier control, a replication on new stories, and a full threat model with a system diagram. Chapter 7 names them as future work.

Evidence: SEALED/risk_register.md section 2; PLAN sections 10 and 14; LOCK 1.4 (i) and 10.7.

### SW-62 (SAFE)
> The three runs of a story share the story and the passages, so they are repeats, not new cases. The unit of each test is the story, and each test is paired by story within one model.

Evidence: LOCK 5 ("Why") and 5.4; SEALED/study2.md A7.

### SW-63 (SAFE)
> The thesis groups the threats to validity in four kinds. Construct validity: the primary outcome counts copied documented names, and F1 compares AI output with an AI-written key. Internal validity: the arms differ in instructions as well as in documentation. External validity: an AI assistant wrote the stories so that they need the documents, from the same documentation that the retriever indexes. Conclusion validity: with 5 stories no project can pass {{lit:0.05}}, and the review has 60 items and one human rater.

Evidence: SEALED/science_claims.md section 5; SEALED/risk_register.md R11; LOCK 3.2, 4, 7.

---

## 11. Reproducibility

### SW-64 (SAFE)
> Each Study 2 manifest records the model digests, the prompt hashes, the SHA-256 hash of the dataset and the settings. The stored passages are in `retrieval_frozen.json`. No seed was sent to the models, so a run cannot be repeated bit for bit. Each number in the thesis comes from `thesis/numbers/numbers.json`, which a script makes from the raw records, and each p-value, interval, d_z and kappa comes from `thesis/numbers/stats.py`.

Evidence: LOCK 2.2-2.3; the six manifests (`ollama.digests`, `dataset_sha256`); SEALED/opus_study2_instrument.md (f).

### SW-65 (CAVEAT)
> On 14 November 2026, {{n:fact.tests.unit.passed}} fast unit tests passed in one run of the folder `tests/unit`, with {{n:fact.tests.unit.failed}} failures. The {{n:fact.tests.cli.passed}} CLI tests of that folder also passed in a run of their own. A dry run of the registered Study 2 script writes over its finished manifests, so that script is not edited and is not run again.

Do not copy "452 unit tests" from PLAN finding 7: the log gives {{n:fact.tests.unit.passed}} for the whole folder, and that count includes the CLI tests.

Caveat to add: "In the same check, `secreqgen --help` crashed and the retriever class still had a default threshold of {{n:fact.threshold.retriever_class_default}}. The thesis gives the state after the fixes T3 and T4 only from the logs in `thesis/evidence/`."

Evidence: PLAN finding 7 and section 11; `thesis/evidence/T1_T2_unit_tests_2026-11-14.log`; `coded_project/secreqgen/src/secreqgen/retrieval/retriever.py:108`.

---

## 12. The use of AI in the work

### SW-66 (SAFE, use only if the git history and the authorship log hold it)
> The AI drafted the text under my direction, and I reviewed it. Each AI draft and each of my changes is a separate commit, so the authorship log (Appendix I) shows what I changed.

Evidence: PLAN section 4.

### SW-67 (SAFE)
> AI systems produced much of the material under my direction: the code (with Claude Code), the lab notebook, the audit forensics, the ground truth of the 40 May stories, the five Mastodon probe stories, the ten Keycloak and Bitwarden stories with their fact sheets, the cross-check and the corrections of all 15 fact sheets, and the audit reports of the final week. The decisions are mine: the archive of raw outputs, the manual check that led to the audit, the threshold fix, the model roles, the design of Study 2 and the reviews. Two AI models, Gemini 4 Argon and GPT, are raters in the review.

Evidence: COR:6-8; MEM/project_study2_audit_2026-11-14.md ("George's answers"); PLAN decision 6.

### SW-68 (CAVEAT)
> No public rule of the university on generative AI was found. The regulation says that the text must be the product of the student's own understanding, and a plagiarism system checks the final text.

Caveat to add: "The e-mail to the secretariat asks whether an AI-use declaration is necessary." Use this entry only until the secretariat answers.

Evidence: PLAN finding 12 and decision 8.

---

## 13. The title and the scope

### SW-69 (SAFE)
> The cover keeps the registered title: "Automated Generation of Security Requirements and Threat Modelling using RAG and LLMs in the SSDLC". The abstract, Chapter 1 and Chapter 7 say which part of threat modelling the thesis delivers and what a full threat model needs beyond it. The handover e-mail offers the narrower title "Automated Generation of Security Requirements and Threat Agent Mapping using RAG and LLMs in the SSDLC" as an option.

Evidence: PLAN decision 2; registered plan (`podcast-so-far/sources/registered-plan-2026-01-03.md:6`).

### SW-70 (SAFE)
> The thesis is an evaluation of when project documentation changes what local models write in security requirements. It is not a new technique. Its scope is open-source projects with public documentation, local models, no full threat model and no panel of experts. Chapter 6 holds the results, and Chapter 7 holds the conclusions.

Evidence: `thesis/outline.md` section 1.2; COR:45; SEALED/risk_register.md section 3 ("RAG wins").
