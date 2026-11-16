# Risk register for a one-week finish (written 2026-11-14)

Scope: what can stop the author finishing the thesis in 7 full-time days, how an examiner would attack the result, and what to do about each risk.
"Day 1" means the first working day of the week. All paths are under `/Users/georgeg/Documents/Uni Docs/Thesis/` unless they start with `/`.
Mark meaning: SEEN = I read it or ran a read-only command. INFERRED = I did not see it myself.

## 0. Checks I ran myself (read-only)

| Check | Result | Evidence |
|---|---|---|
| Root repo has no remote | SEEN. 0 remotes, 3 commits | `git remote -v` printed nothing; `git rev-list --count HEAD` = 3 |
| Size of what must be saved | SEEN. 7.5 GB folder, 600 MB git pack, no tracked file over 4.2 MB | `du -sh .`; `git count-objects -vH`; `git ls-files -z \| xargs -0 stat -f '%z %N' \| sort -rn \| head` |
| Podcast folder is large and untracked | SEEN. 1.8 GB, listed as untracked in git status | `du -sh podcast-so-far`; it has its own git repo (per the brief) |
| No Time Machine | SEEN. "No destinations configured" | `tmutil destinationinfo` |
| iCloud sync of Documents | INFERRED, UNCLEAR. `~/Library/Mobile Documents/com~apple~CloudDocs/Documents` is a symlink to `/Users/georgeg/Documents`. This does not prove the folder is synced. Check System Settings, iCloud Drive, Desktop and Documents | `ls ~/Library/Mobile\ Documents/com~apple~CloudDocs` |
| Disk | SEEN. 48 GiB free of 926 GiB | `df -h /` |
| Ollama models | SEEN. llama3:8b, gemma4:26b, qwen3.8:27b | `ollama list` |
| Both review label files are empty | SEEN. 60 rows each, 0 labels | python csv count on `coded_project/real_test_cases/study2/review/labels_*.csv`. I did not open `review_key.json` |
| Two Study 2 story files are DRAFT | SEEN. Line 5 of keycloak and bitwarden `stories.json` | `grep -n '"status"' .../study2/*/stories.json` |
| Mastodon fact sheets come from the old probe vocabulary | SEEN. Status line says "fact sheets derived from ground_truth.json and the §11/§12 vocabulary" | `coded_project/real_test_cases/study2/mastodon/stories.json:5` |
| The 1,278 gap is already explained | SEEN. Two gemma4 JSON parse failures (MT-US-001, runs 4 and 6) | `presentation/council/recount-1278.md:5-7` |
| Unit test suite state | NOT CHECKED. CLAUDE.md says 437 passed, 5 failed, 1 collection error as of 2026-10-25. The code repo was changed later (commit 41c56d0). I cannot run pytest without writing a cache into the workspace | `coded_project/secreqgen/CLAUDE.md` (root CLAUDE.md "Commands") |

The state brief matches the disk. I found no contradiction.

## 1. Risk register (15 risks)

Likelihood is that the risk happens during the week. Day is the latest day by which the mitigation must be done.

| ID | Risk | Likelihood | Impact | Cheapest mitigation | Latest day |
|---|---|---|---|---|---|
| R1 | The whole workspace exists in one copy: no root remote, no Time Machine, iCloud status unknown. May work and Study 2 outputs are untracked or local | MEDIUM | Catastrophic. All text, outputs and the review sheet gone | Create a private GitHub repo and push the root repo. Copy the untracked outputs and `podcast-so-far` to an external disk. Then repeat the push at the end of each day | 1 |
| R2 | No thesis text exists. The 2-week plan of 2 Nov produced no draft. The 25 Oct council estimated 6 to 8 weeks to a draft | HIGH | Fatal. Nothing to submit | Write in a fixed order (Ch 4, 5, 6.1 to 6.3 first, because the material exists). AI drafts, author reviews. Hold to the lean page targets in `MASTER_PLAN_2026-11-02.md:63-71` (about 62 pages). Pre-agree the shrink rule: Ch 2 to 4 pages and Ch 3 to 3 pages (stop rule at `MASTER_PLAN_2026-11-02.md:93`) | Draft v1 by day 5 |
| R3 | The title promises threat modelling. The tool does not do it. The `threat_mappings` field exists (`src/secreqgen/output/formatter.py:198`) but no prompt asks for it | HIGH | Major. First examiner question | Write an explicit scope-out paragraph in Ch 1, Ch 7 and the ledger. Put a title-amendment request in the single final email. Do not offer a demo unless it has been run (`presentation/council/final-fable-examiner.md:55`). Silence is ruled out (`MASTER_PLAN_2026-11-02.md:80`) | Decide day 2. Text done day 5 |
| R4 | Expert validation by 2 to 3 security professionals was registered (`podcast-so-far/sources/registered-plan-2026-01-03.md:163`). Only a 60-item review exists, with 0 labels and no named second reviewer | HIGH | Major. ΕΕ2 has no human evidence | Name the colleague on day 1 and book 2 hours for day 3 or 4. Fall back to one reviewer and say so (`RAG_ABLATION_LAB_NOTEBOOK.md:1436`, notebook §14 "Human validation"). State plainly that this review does not replace the registered expert validation (examiner Q9, `final-fable-examiner.md:98`) | Name by day 1. Labels by day 4 |
| R5 | The review is weak as a blind: the author reviews his own system, and the arm is sometimes inferable. Fact sheets for the 10 new stories were drafted by the AI from the same docs the retriever reads. Mastodon fact sheets come from the old probe vocabulary | MEDIUM | Medium. Examiner calls the validation circular | Use the three labels fixed in §14. Judge each item against the source docs, not against a feeling. Do not open `review_key.json` until both sheets are finished. Report single-reviewer limits and any inferable arms. Say "identifier citation" for the primary outcome and use the labels for correctness | 4 |
| R6 | The Keycloak and Bitwarden stories are still DRAFT. If review changes a story or fact sheet, its cells must be re-run (notebook §15, "Deviations", line 1530-1533). If the 60-item sheet was built from the old records, any re-run changes the sample, so labels made too early are void | MEDIUM | High. Wasted review hours or an inconsistent dataset | Review the 10 stories against the docs on day 1 or 2, BEFORE any labelling. If nothing changes, set status to FROZEN with a date and say it ran as drafted. If something changes, re-run only those stories, rebuild the sheet, then label. Re-justify the new freeze date in the notebook, because the 6 Nov rule is past | 2 (decision). 3 (any re-run done) |
| R7 | The registered "hallucination rate" is not what the pipeline computes. The pipeline field is a no-match rate against 3 to 4 ground-truth items (`podcast-so-far/corrections.md:40`). ΕΕ2 promised fewer false positives and hallucinations | HIGH | Major. ΕΕ2 looks unanswered | Rename it "ground-truth no-match rate" in the text. Answer ΕΕ2 with: unsupported identifiers per story (0 to 0.27 in the retrieval arms, notebook §15 reading 2, line 1515), the human "unsupported or wrong" label, and per-story precision tests. Compute the precision tests from the existing reports first, because the examiner did not check they exist (`final-fable-examiner.md:43`) | 4 |
| R8 | AI-assisted authorship is not fully disclosed or confirmed. Open facts: who curated the 40 stories and their ground truth; whether the department has an AI-use declaration rule; the deck still has brackets on both (`final-fable-compliance.md:19,23`). The thesis text itself will be mostly AI-drafted | MEDIUM | High. Academic integrity finding | George confirms the three facts on day 1. Put a "Who did what" statement in the front matter, built from `podcast-so-far/corrections.md:6-8` and the produced-by and verified-by table (backup slide B10). George rewrites the abstract, Ch 1 and Ch 7 in his own words | 2 (facts). 5 (statement) |
| R9 | Void or confounded claims leak into the new text. AI drafters will read superseded files: `docs/thesis_status_report.md`, `docs/log.md`, the NotebookLM folder, HANDOFF below line 347, and the HANDOFF 2026-05-25 section that calls idea 21 "the headline" (`podcast-so-far/corrections.md:17,46`) | HIGH | Major. One pre-audit number in the text breaks trust in all of it | Give every drafting agent a source whitelist and the never-say list (section 3 below). Run a grep gate over the draft after each chapter. Check every number against the notebook table it came from | Before drafting (day 1). Final gate day 6 |
| R10 | Statistics are over-read. n = 5 stories per cell, so the smallest possible Wilcoxon p is 0.0625. The pooled analysis was added after the per-project results were read. "Pre-registered" is a self-registration (`corrections.md:42`). Cells are not independent across models | MEDIUM | Medium | Report the pre-registered reading: direction and d_z across six cells (examiner Q8, `final-fable-examiner.md:96`). Label the pooled result "exploratory". Never write "significant" for a single cell. Show the p-floor in the table | 5 |
| R11 | Construct and external validity. The primary outcome counts identifier use, not correctness. Stories were chosen to need the docs, so the "two regimes" claim is partly circular (examiner Q10, line 100). Contamination is plausible: arm A cites memorised identifiers (Keycloak with qwen3.8, 0.47 per story) | MEDIUM | Medium | Use a threats-to-validity layout: construct, internal, external, conclusion (examiner edit 16, line 136). Write "evidence toward two regimes", not "established". Name the May template confound under internal validity | 5 |
| R12 | No literature review or background chapter exists. Π1.1 and Π2.1 were never delivered. A found-by-AI bibliography may contain citations that do not exist | HIGH | Major | A 2-hour search in Scopus, IEEE Xplore and ACM with fixed search strings. Cite only papers the author has opened or whose DOI resolves. Spend the lowest page budget here if time is short | 3 (search). 5 (text) |
| R13 | Technical fragility. `_ingest_project()` wipes the shared `data/vectordb`, so two scripts at once destroy each other (root CLAUDE.md, "Architecture"). The new models run on Ollama's MLX runner, which rejects JSON mode (notebook §14 addendum). Both models together use 46 GB of 48 GB memory. A silent 41-character retrieval can come back | MEDIUM | Medium | Run one script at a time. Do not upgrade Ollama or pull models during the week, because the manifests pin digests. Quit LM Studio and heavy apps first. Run the 41-character check before reading any new result. Re-run only what R6 forces | 1 (rules). Then every run |
| R14 | Human limits. Seven full days after months away. About 62 pages of AI-drafted text to check. Review fatigue leads to missed errors | HIGH | High | Cap reading at about 4 hours a day. Review chapters in the order an examiner reads them: Ch 6, Ch 1, Ch 7. Use the podcast and a one-page claims sheet for re-learning on day 1. Stop work at a fixed hour every day. Keep day 7 for buffer and send | 1 |
| R15 | Time goes to deck, podcast and demos before the thesis text exists. The deck has 5 BLOCKER bracket items and many `[__]` Study 2 placeholders (`final-fable-compliance.md:19-23`) | MEDIUM | Medium | Do deck work only after Ch 6 numbers are fixed (day 6 and 7). Make one small demo: replay arm A against arm B for one story from stored records. Do not run a threat-modelling demo unless slack remains | 6 |

Two more facts the author must know, because the answer decides several risks:
- The department's deadline and extension status are unknown. The registered date was week 24, about June 2026 (`registered-plan-2026-01-03.md:10`). The deck ledger shows this as "not established". Check the department website or the secretary's office (not the supervisor) on day 1. INFERRED that the secretary is allowed. Mark it as an open question.
- The university template and the rules for the Greek abstract are not seen in the files I read. Check on day 1.

## 2. Registered promises against delivery

Source of the promises: `podcast-so-far/sources/registered-plan-2026-01-03.md` (lines 6 to 11 and the Greek text). Source of the status: `podcast-so-far/sources/where-things-stand-2026-11-12.md:26-33`, plus my checks in section 0.

| Promise (registered 3 Jan 2026) | Delivered? | How to handle it honestly in the text |
|---|---|---|
| Title: "...Security Requirements and Threat Modelling using RAG and LLMs in the SSDLC" (line 6) | Threat modelling NOT delivered | Say in Ch 1, Ch 7 and the summary: "The extension to threat modelling was scoped out. The schema has a `threat_mappings` field that no prompt fills. Reason: time and the need for a controlled design." Ask in the final email to amend the title. Never imply the tool maps threats |
| Plan item: "threat category mapping" in implementation (Greek text, line 150) | NOT delivered | Same paragraph. Name it future work |
| ΕΕ1: recall comparable to documented requirements, judged against OWASP ASVS | Measured, result weak | Give the level, not only the contrast: both arms low, cell mean F1 about 0.000 to 0.150 (from `final-fable-examiner.md:82`, INFERRED, verify in `multi_run_report.json` before use). Say: not comparable under a thresholded semantic match. F1 against 3 to 4 items measures phrasing. Also say that ground truth was curated from project docs, so ASVS is the output category frame (INFERRED from examiner line 33) |
| ΕΕ2: RAG reduces false positives and hallucination | PARTIAL | Say the pipeline "hallucination rate" is a no-match rate. Report unsupported identifiers per story (0 to 0.27) and the human review once done. If review is not done, write "pending" and say why |
| ΕΕ3: more implementation-specific requirements | Delivered, strongest result | Study 2: B minus A is positive in all 6 cells (d_z 1.0 to 1.8, notebook §15 line 1487 onward). State: identifier use, not correctness. Per-cell p cannot go below 0.0625 |
| Obj 1: theoretical study of RAG, LLMs and requirements engineering | NOT delivered (no text) | Write Ch 2. Keep it short and honest. Do not fake depth |
| Obj 2: CLI tool with RAG | Delivered. Code repo pushed. README is short | Describe it as built. Note the winning configuration lives in `scripts/`, not `src/` (root CLAUDE.md) |
| Obj 3: zero-shot baseline | Delivered, but it is a no-documentation baseline | Never write "zero-shot". It carries the project system context (`corrections.md:31`) |
| Obj 4: 40+ stories with ground truth (25 Juice Shop plus 15 synthetic) | Replaced. 40 stories over 5 real projects with ground truth, plus 15 Study 2 stories with fact sheets | State that Juice Shop was replaced and why (real documentation). Confirm who curated the ground truth before writing (R8) |
| Obj 5: P, R, F1 and statistical comparison | Delivered | Per-story Wilcoxon primary (0 of 20 cells). Per-run is a sensitivity analysis |
| Obj 6: reproducible evaluation methodology | PARTIAL | Say repeatable is not valid. Say the May model builds cannot be recovered. Study 2 manifests pin digests and prompt hashes |
| Models: Llama 3 8B and Mistral 7B | Replaced by newer families. llama3:8b kept only as judge | Say so in one sentence and give the reason: the registered models were superseded |
| Calibration of the 0.85 similarity threshold | NOT seen. I found no calibration of 0.85 in the notebook (`grep -n -i calibrat RAG_ABLATION_LAB_NOTEBOOK.md` shows only judge kappa mentions) | List as a limitation. Do not claim calibration. INFERRED: not done |
| Expert validation by 2 to 3 professionals | NOT delivered. Blinded review of 60 items by George and one colleague is pending | Describe it as a smaller substitute, not as the registered step |
| Π1.1 literature review (week 4), Π2.1 background (week 6) | NOT delivered | Write Ch 2 and Ch 3 now (R12). Say nothing about the old dates unless asked |
| Π4.1 evaluation report (week 18) | Raw material only (lab notebook, HANDOFF) | Ch 6 is the report |
| Π5.1 thesis, Π5.2 user guide (week 24) | NOT delivered | Write them this week. The user guide can be an expanded README |
| Π5.3 GitHub repository | Delivered, short README | Expand the README |
| Presentation (plan 3.5) | Deck exists, with placeholders | Fill `[__]` after Ch 6 numbers are fixed (R15) |
| Week 24 deadline (about June 2026) | Passed | Do not discuss in the thesis text. Keep it in the email and the ledger backup slide (examiner edit 10, line 124) |

## 3. The "never say" list

Rule for the AI drafters: if a sentence uses a left-hand item, replace it with the right-hand wording or delete it.

| Never say | Why it is void or confounded | Say instead |
|---|---|---|
| Any F1, d_z or verdict from before 19 May as a RAG result (pilots of 3 and 4 May, Path A, the qwen3.6 sub-test, the first cross-family matrix, Dec and Jan runs) | Retrieval returned the 41-character fallback in every run (`corrections.md:10-14`) | "Pre-audit result. The retriever returned its fallback sentence, so this measures prompt differences, not documentation." Use it only to tell the audit story |
| The idea 21 lift of +16 and +18 points, or "extract-then-cite is the headline contribution" | Prompts held the probe answers and the baseline lost its worked examples (`corrections.md:17`; `council-of-agents/synthesis-2026-10-25.md:36-39`) | "A May pilot was withdrawn because its prompts leaked the answers. Study 2 arm C re-tests it: C minus B is +0.06 to +0.16 and not significant." |
| "zero-shot baseline" | It carries the project system context (`corrections.md:31`) | "no-documentation baseline" |
| "pre-registered" on its own | It is a notebook entry committed before the run (`corrections.md:42`) | "self-registered in lab notebook section 14 and committed before the full run; not an external registry" |
| "The per-run Wilcoxon is primary" or "1 of 20 cells significant" | The chair ruled per-story primary. The notebook count is wrong (`corrections.md:21-23`) | "Per-story test: 0 of 20 cells significant. Per-run test (a sensitivity analysis, repeats are not independent): 8 of 20 unadjusted, 3 after Bonferroni." |
| "hallucination rate" for the pipeline field | It is a no-match rate against a small answer key (`corrections.md:40`) | "ground-truth no-match rate". For invention use "unsupported identifiers" |
| "The manual deep read of 920 requirements validated quality" | The AI did the read. No human checked one requirement (`corrections.md:35`) | "An AI-assisted read by Claude. The blinded human review is the first human correctness check." Only write this last sentence after the review is done |
| "The judge found 97 to 100 percent relevant" | Recount gives 92.2 to 100. The judge was never calibrated (`corrections.md:34`) | "92.2 to 100 percent by an uncalibrated llama3:8b judge" |
| "The design defeats training-data contamination" | Plausible, not established (`corrections.md:36`). Arm A cited memorised identifiers | "Contamination is a plausible explanation and cannot be excluded. Arm A shows some memorisation (Keycloak with qwen3.8, 0.47 unsupported identifiers per story)." |
| "Argon2id 19 MiB from RFC 9106" or "PBKDF2 600,000 shows the model used the docs" | It is the OWASP cheat sheet minimum, and the shared example supplied it (`corrections.md:29,28`) | Do not use these as evidence. If mentioned, name OWASP and the shared example |
| "Documentation significantly improved ..." for a single Study 2 cell | At n = 5 the smallest p is 0.0625 | "In all 6 cells the effect points the same way (d_z 1.0 to 1.8). No single cell can be called significant at n = 5." Mark the pooled test "exploratory, added after the per-project results" |
| "The requirements are more correct / higher quality" | Study 2 measures identifier use. Correctness is pending | "cite more documented identifiers". Add "correctness is assessed by the human review" only when it exists |
| "Two regimes are established" | One-project hypothesis (examiner, `final-fable-examiner.md:59`) | "evidence toward two regimes" |
| "The retriever keeps a known-harmful keyword expansion" | Its effect in this configuration is unknown (examiner edit 11) | "an expansion that the single-run ablation disfavoured; its effect in the frozen configuration was not measured" |
| "Blinded review" with no qualifier | The arm is sometimes inferable and the author is a reviewer | "arm-masked review; the arm is sometimes inferable from the evidence shown" |
| "Repeatable, therefore valid" or "reproducible" for the May runs | The May model builds cannot be recovered | "repeatable under the same pipeline; repeatable is not the same as valid" |
| "The audit counted 1,278 and cannot explain the gap" | It is explained: two gemma4 JSON parse failures (`presentation/council/recount-1278.md:5-7`) | "1,280 story-runs, 1,278 logged a retrieval and all 1,278 were the fallback. In the other two, gemma4 output failed JSON parsing before the record was saved." |
| "about 30 hours" for the May matrix | Timers add to about 42 hours (`corrections.md:24`) | "about 42 hours" |
| "+100 percent" improvement from a zero baseline | The code caps the figure (`corrections.md:41`) | Report absolute F1 values |
| "The Keycloak and Bitwarden stories are frozen" or "written by me" | They are DRAFT, and the AI drafted them (`corrections.md:7`; line 5 of both `stories.json`) | Until George flips status: "drafted by the AI assistant from the documentation, reviewed by the author on [date]". Say they ran as drafted if no edits were needed |
| "Expert validation was carried out" | It was not | "A smaller review by the author and one colleague replaces it" |
| "The tool performs threat modelling" | It does not | Use the scope-out wording from section 2 |
| "Chapter 7 holds the results" | In the registered plan results are Chapter 6 (`corrections.md:45`) | "Chapter 6 (Evaluation and results)" |
| "RAG wins" or "a new technique" | The thesis claim is narrower (`synthesis-2026-10-25.md:13`) | "an evaluation of when project documentation helps the specificity of generated security requirements" |
| "RAG retrieves from documentation" only | The pipeline also greps project source code | "documentation and code" |

Numbers to verify before use (INFERRED from the examiner file, not seen in result files): F1 cell means 0.000 to 0.150; per-story precision tests 0 of 20.

## 4. Minimum viable package, and the order to cut

### Minimum viable package (ship this if the week goes badly)
1. One thesis PDF in the university template, about 45 to 50 pages. Ch 1 (3 pp), Ch 2 (4 pp), Ch 3 (3 pp), Ch 4 (6 pp), Ch 5 (5 pp), Ch 6 (15 pp), Ch 7 (4 pp), plus a Greek title page and abstract.
2. Ch 6 contains: the dataset, the method including the 19 May audit, the ablation as a short summary, the F1 matrix as a secondary result (per-story primary), and Study 2 with the honest reading (B minus A positive in all 6 cells; C minus B small; D minus B mixed).
3. A "Registered plan against delivery" table in Ch 7 (section 2 of this file).
4. A threats-to-validity section and a "Who did what" authorship statement.
5. Human review: either completed by George alone (single-reviewer limit stated) or written as "not done" with the reason. Do not pretend.
6. Both repos pushed (the root repo needs a remote). README expanded to a short user guide.
7. A one-page summary and the one email.

### Order of cutting (cut the first item first)
1. Threat-modelling demo. Never offer it unless it exists.
2. Renamed-identifier control (already the first allowed cut, `MASTER_PLAN_2026-11-02.md:28`).
3. Deck polish, extra figures beyond 3, the podcast, any new demo beyond one A versus B replay.
4. F1 on the 5 Mastodon stories (secondary, notebook §15 "Still to do").
5. Content judge over Study 2 (secondary, notebook §14). Say it was not run.
6. Ch 3 down to 2 to 3 pages, Ch 2 down to 4 pages, user guide down to a README section (stop rule line 93).
7. The second reviewer. Use one reviewer and say so.
8. The re-run of changed stories. If review changes only wording, mark "ran as drafted". If it changes a fact sheet, drop that story from the report and say so (this changes n, so state it).

### Never cut
Push and backup (R1). Reading all new text against the never-say list (R9). The audit story in Ch 6. The threat-modelling paragraph. The authorship statement. The limitations. The summary and email.

## 5. Suggested deadline grid (latest day per mitigation)

| Day | Gate |
|---|---|
| 1 | Root repo pushed and external copy made. Facts confirmed (authorship of 40 stories, department AI rule, template, deadline). Reviewer named. Never-say gate written. Re-learning block done. Run rules fixed (one script at a time, no upgrades) |
| 2 | 10 DRAFT stories reviewed and either FROZEN or listed for re-run. Threat-modelling decision made. Ch 4, 5 drafted by AI |
| 3 | Any re-run finished. Literature search done. Ch 6.1 to 6.3 drafted |
| 4 | Blinded labels done (George, then colleague). Precision tests, judge and figures run. κ computed after labels. `review_key.json` opened only now |
| 5 | Ch 2, 3, 6.4 to 6.6, 7, 1, abstract drafted. Authorship statement and threats-to-validity in |
| 6 | Full read, number check, never-say grep. Deck placeholders filled |
| 7 | Final PDF, summary, README, pushes, email. Buffer |

## 6. Evidence index

- Registered promises: `podcast-so-far/sources/registered-plan-2026-01-03.md:6-11, 150, 163`.
- Open items on 12 Nov and the delivery ledger: `podcast-so-far/sources/where-things-stand-2026-11-12.md:17-24, 27-33`.
- Corrections that override other files: `podcast-so-far/corrections.md:6-8, 10-17, 21-24, 28-29, 31-37, 40-46`.
- Council ruling, scope and horizon: `council-of-agents/synthesis-2026-10-25.md:13, 36-43, 51, 58-79`.
- Master plan decisions, stop rules, cuts: `MASTER_PLAN_2026-11-02.md:77-82, 86-99`.
- Examiner questions and edits: `presentation/council/final-fable-examiner.md:17, 43, 55, 70, 76, 82-100, 124-136, 148`.
- Compliance blockers: `presentation/council/final-fable-compliance.md:19-23`.
- Study 2 design, deviations and still to do: `coded_project/secreqgen/docs/RAG_ABLATION_LAB_NOTEBOOK.md:1380-1457` (§14), `:1458-1540` (§15), especially `:1412, :1424, :1436, :1515, :1530-1533, :1538`.
- Draft status lines: `coded_project/real_test_cases/study2/keycloak/stories.json:5`, `.../bitwarden/stories.json:5`.
