# External examiner audit: claim ledger, hardest questions, one-week priorities

Seat: external examiner (security and data science). Date: 2026-11-14. Read-only audit.
I did not open `study2/review/review_key.json`. I quote no generated requirement text with its arm.
Abbreviations: NB = `coded_project/secreqgen/docs/RAG_ABLATION_LAB_NOTEBOOK.md`, HO = `coded_project/secreqgen/docs/HANDOFF.md`, S2 = `coded_project/real_test_cases/study2/`, SC = `coded_project/secreqgen/scripts/`. All paths are under `/Users/georgeg/Documents/Uni Docs/Thesis/`.

## 0. What I ran (all read-only)

| # | Command | What it showed |
|---|---|---|
| 1 | `python3 -I .../scratchpad/intel/recheck_study2.py` | Independent recomputation of the Study 2 primary outcome from `records.jsonl`, `retrieval_frozen.json`, `corpus_D.txt`, `stories.json`. Three variants: as registered (substring), word-boundary, word-boundary minus generic identifiers. Also identifier coverage of the frozen passages. |
| 2 | `python3 -I .../scratchpad/intel/invented_screen.py` | Open-vocabulary screen: identifier-shaped tokens in requirements that occur neither in the prompt, nor in the project docs, nor in the project repo (`grep -rIlF`). Counts per project and arm only. |
| 3 | Inline `python3 -I` over `*/results_compare_runs_winning_*_n10/run_comparison_*/multi_run_report.json` (20 cells, bug_pure excluded) | Recall, precision and the pipeline's "hallucination rate" per cell, both arms. |
| 4 | Inline `python3 -I` counting prompt markers per arm in all Study 2 records | Which arms carry the grounded-citation instructions. |
| 5 | Inline `python3 -I` counting `n_threat_mappings` and `asvs_category` over all Study 2 records | 0 threat mappings in 1,749 requirements. |
| 6 | `git -C coded_project/secreqgen log --date=iso -15`; `git diff 4ca9166 41c56d0 -- docs/RAG_ABLATION_LAB_NOTEBOOK.md scripts/analyze_study2.py`; `git diff 4ca9166 70805e2 -- scripts/run_study2.py` | Pre-registration commit time and what changed after it. |
| 7 | `sed`/`grep` reads of `SC/build_study2_review_sheet.py`, `SC/run_study2.py`, `SC/run_cross_family_winning_config.py`, `data/winning_prompts_idea21/*.txt`, `src/secreqgen/generation/prompts.py` | Review-sheet rendering, arm prompts, passage format. |

## 1. Recomputed numbers

| Quantity | Documented | Recomputed | Match |
|---|---|---|---|
| Study 2 cell means A/B/C/D, 6 cells (NB:1478-1485) | e.g. bitwarden gemma4 0.04/0.51/0.67/0.94 | identical in all 22 values | yes |
| C-B, B-A, D-B mean and d_z per cell (NB:1490-1497) | e.g. keycloak qwen3.8 C-B +0.15 d_z +0.98 | identical | yes |
| Pooled B-A sign pattern (NB:1504-1505) | 15+/0- both models, Wilcoxon p 0.0001 / 0.0006 | 15+/0- both; exact sign test p = 0.00006 both | yes (the two Wilcoxon p differ only by exact vs normal approximation) |
| Records | 330 generations, 1 retry | 331 lines = 330 + 1 retried error | yes |
| Pre-registration before the full run | NB:1380 "written before any run" | §14 committed 2026-11-02 00:35:45 (4ca9166); smoke fix 02:25:43; first manifest `started_at` 03:31:40; §14 body unchanged afterwards, only addendum and §15 added | yes |
| Threat mappings | "empty in every output" | 0 in 1,749 Study 2 requirements | yes |
| Fact-sheet identifiers present in the frozen passages (arm B) | not reported | mastodon 26/30 (87%); keycloak 30-31/66 (45-47%); bitwarden 22/71 (31%). Corpus D: mastodon 87%, bitwarden 100% | new |
| B-A, word-boundary and generic names removed | not reported | cell means +0.23 to +0.40; 28 of 30 model-story pairs positive, 2 ties, 0 negative | new: the main result is robust |
| Mastodon B-A without the 4 identifiers taken from the §12 pilot vocabulary | not reported | +0.40 (gemma4), +0.26 (qwen3.8); 3 positive, 2 ties per model | new |
| "Invented identifiers" | "≈ 0" (HO:18), "zero in every arm" for Mastodon (NB:1515-1517) | open screen, distinct tokens absent from docs and repo: mastodon A 14, B 1, C 4, D 4; keycloak A 3, B 6, C 7; bitwarden A 7, B 8, C 7, D 5 (crude screen, needs human check) | no: the documented figure only counts fact-sheet identifiers |
| Fictitious exemplar tokens copied into outputs | not reported | 0 in every arm and project | new, good |
| Code passages in arm B | `n_code_chunks_guess` = 0 for almost every story in `retrieval_frozen.json` | 3 to 5 of 8 passages per story are code files (header parse of `### [i] <file> >`) | field is wrong; code search did run |
| Cross-family recall, both arms (EE1 level) | fable examiner: "F1 0.000-0.150" | recall: no-docs 0.000-0.225, docs 0.037-0.147 | consistent |
| Cross-family pipeline "hallucination rate" (no-match rate) | not reported | docs arm higher in 14 of 20 cells; precision lower in 9 of 20 | new; a trap for EE2 |

## 2. Claim ledger by research question

### EE1 (recall comparable to documented requirements, judged against OWASP ASVS): NOT SHOWN

- Level: recall per cell is 0.000-0.225 (no-docs) and 0.037-0.147 (docs) in the 20-cell matrix (command 3). Per-story Wilcoxon: 0 of 20 cells significant (`podcast-so-far/corrections.md:21`; chair ruling R4, `presentation/chair_rulings.md:14`).
- Instrument: thresholded semantic match (0.85) against 3-4 ground-truth items scores a correct PKCE requirement at 0.806 as zero (`RAG_RETRIEVAL_AUDIT_2026-05-19.md:76-90`). The established finding is about the instrument, not about recall.
- ASVS: the outputs carry ASVS v4.0 category labels (system prompt line 2, `data/winning_prompts_idea21/system_prompt.txt`), but nothing checks coverage of ASVS requirements. The registered plan cites ASVS v5.0.
- Study 2 has no recall measure. The fact sheets carry `facts`, but no one has scored coverage of them.
- Honest answer: "Recall comparable to documented requirements was not reached and could not be measured fairly with the instrument I built. Both arms scored low. That null is a finding about the metric."

### EE2 (RAG reduces false positives and hallucination): NOT SHOWN

- The registered proxy works against the claim: the pipeline's "hallucination rate" (no match to any ground-truth item, `corrections.md:40`) is higher in the docs arm in 14 of 20 cells, and precision is lower in 9 of 20 (command 3). But the proxy measures disagreement with a small answer key, not invention, so it cannot answer EE2 either way.
- Study 2 "unsupported" is bounded by the fact sheet: `SC/analyze_study2.py:131-147` only searches for identifiers already on the sheet. It cannot see an invented name. The open screen (command 2) finds invented-looking names in every arm, including the documented arms (keycloak B 6, C 7; bitwarden B 8, C 7, D 5 distinct tokens). On Mastodon the no-docs arm invents most (A 14 vs B 1).
- Content judge: 92.2-100% relevant, uncalibrated (`corrections.md:34`). AI read of ~920 requirements: not human (`corrections.md:35`).
- Human review: not started. Both label files are empty (`S2/review/labels_george.csv`, 61 lines, all labels blank).
- Honest answer: "Not answered yet. The only correctness evidence is automated or AI-produced. Study 2's human review is the instrument for EE2."

### EE3 (implementation-specific requirements naming real technologies, constraints, configuration): ESTABLISHED for identifier use; SUGGESTIVE for useful specificity

- Established: B-A > 0 in 6 of 6 cells; 15 of 15 stories under each model; cell means A 0.00-0.10 vs B 0.30-0.61 (NB:1478-1497). Reproduced exactly. Robust to word-boundary matching and removal of generic names (28/30 positive, 2 ties, 0 negative). The §11 probe agrees on one project: 0.0/0.2 vs 7.2/6.6 distinct docs-only identifiers over five runs (NB:1330-1333).
- Established: memorised knowledge of these identifiers is small (arm A 0.00-0.10; arm A distinct citations 0-0.47 per story, NB:1482-1485).
- Suggestive: whole-corpus prompting helps where retrieval misses identifiers. Bitwarden passages hold 31% of sheet identifiers, the corpus 100%, and D-B is +0.24/+0.44; Mastodon passages already hold 87%, and D-B is 0/-0.14 (command 1).
- Not shown: that the identifiers are used correctly; that the effect is the documents and not the documents plus the instruction to cite them (section 4, Q7); generalisation beyond three popular open-source projects; independence of the stories from the author's AI assistant.
- Not shown: any benefit of extract-then-cite (C-B +0.06 to +0.16, nothing significant, NB:1518-1521).

### Other claims

- The retrieval audit (every pre-2026-05-19 retrieval returned the 41-char fallback): ESTABLISHED, with a reproducer and regression tests (`RAG_RETRIEVAL_AUDIT_2026-05-19.md:12-33`, `:184-190`). This is a real methodological contribution.
- "Two regimes" (generic vs docs-dependent): SUGGESTIVE. The docs-dependent half is now three projects. The generic half rests on an uncalibrated judge, an AI read, and F1 nulls; "the models already know" was ruled a hypothesis (`chair_rulings.md:21`).

## 3. Findings

### F1 (CRITICAL, change 1): the review sheet reveals the arm of every item
`SC/build_study2_review_sheet.py:131-140` prints, per item: no documentation ("none"), the frozen passages, the passages headed "EXTRACTED TOKEN LIST GIVEN TO THE GENERATOR", or "the project's entire documentation set". These four renderings map one-to-one onto arms A, B, C, D. Line 122 still tells the reviewer "Which system produced each item is hidden". The §14 promise "blinded to arm and model" (NB:1424-1426) therefore fails for arm, and the reviewer is also the author. The labels are empty, so the fix is cheap.
Action: rebuild the sheet before anyone labels. Show the same evidence for every item (story, fact sheet facts, and the full project docs or the relevant `source_files`), hide the identifier list or show it for all, drop the token-list header, use a new seed, record the change in NB §15 as a dated deviation before labelling. Then George and one colleague label all 60. Report κ, per-arm S/G/U with 95% intervals (about 15 items per arm, so intervals near ±25 points), and say it is descriptive.
Hours: author 5 (1 rebuild and check, 3 labelling, 1 analysis); colleague 2-3; machine 0.

### F2 (CRITICAL, change 2): "about zero invented identifiers" is an artefact of the instrument
`SC/analyze_study2.py:47-48, 131-147`: `unsupported = attributable - in_docs`, where `attributable` is drawn only from the fact-sheet list. A name the model invents is never counted. HO:17-18 and NB:1515-1517 present the result as a hallucination finding. My open screen finds 1-14 distinct invented-looking tokens per project and arm, documented arms included. Some hits are generic constants, so the screen needs a human pass, but "≈ 0" cannot stand. Note also prefix entries in fact sheets (`OIDC_` at `S2/mastodon/stories.json:132`, `${vault.` and `bootstrap-admin` in keycloak): any invented name with that prefix counts as a supported citation; 22 keycloak requirements in B and C are counted only through such prefixes.
Action: add an open-vocabulary screen (regex per project, check against docs corpus and repo with `grep -rF`), report counts per arm as an exploratory secondary, and reword the claim to "no fact-sheet identifier was cited from documentation that did not contain it". Optionally hand-check the pooled invented list (about 60 tokens).
Hours: author 3, machine 0.2.

### F3 (MAJOR, change 3): the headline is a secondary contrast; the primary was untestable at n = 5
§14 makes C-B primary (NB:1413-1415). With five stories per cell, a two-sided Wilcoxon cannot go below 0.0625 (NB:1488), so no per-cell contrast could ever pass 0.05: the pre-registered test was unpassable by design. The pooled analysis was added after the per-project results were read (NB:1534-1535). HO:15-18 gives "pooled 15/15 stories positive, p ≤ 0.0006" with no "exploratory" label. The brief's "all 30 story pairs" counts 15 stories twice. The defence is real but must be stated: B-A was pre-specified with a directional prediction "B-A > 0 in every project" (NB:1419-1420), and the prediction was met in 6 of 6 cells. Do not mine C-B: under my generic-removed variant, pooled C-B for gemma4 reaches a sign-test p of 0.02, which is exactly the forking path to avoid.
Action: in Chapter 6, lead with "pre-registered primary C-B: no reliable benefit"; then "pre-specified secondary B-A: prediction met in 6/6 cells, d_z 1.05-1.81"; then the pooled sign test labelled exploratory. Say "15 stories, each positive under both models".
Hours: author 1.5 (in writing).

### F4 (MAJOR): B-A measures documentation plus an instruction to cite it, and its direction is nearly guaranteed
Command 4: all 91 arm-B records, 90 C and 60 D carry "Project Security Documentation (CRITICAL - You MUST use this)", "Prioritize requirements that are supported by the Project Security Documentation" and the GROUNDED-CITATION block "EVERY requirement MUST cite AT LEAST ONE token from that list" (`data/winning_prompts_idea21/rag_user_prompt.txt:144-170`). No arm-A record does. So arm B is not the cross-family "RAG" arm, and B-A is "documents plus a mandate to cite them" vs neither. Also, arm A cannot cite names it has never seen unless memorised, so B-A > 0 is near-tautological. Chair ruling R1 already says the arms differ "in the project information and the instructions that refer to it" (`chair_rulings.md:8`), but HO:15 says "Documentation access raises".
Action: name the treatment "documentation with instructions to use it" everywhere; argue the value from magnitudes (memorised base rate 0-0.10; 39-70% of documented-arm requirements still cite nothing documented; retrieval coverage 31-47% on two projects). Do not run a new arm this week.
Hours: author 1.

### F5 (MAJOR, change 4): the outcome is defined by AI-drafted DRAFT fact sheets that mix generic and project names
Keycloak and Bitwarden are still `DRAFT` (`S2/keycloak/stories.json:5`, `S2/bitwarden/stories.json:5`). The identifiers include standard names a model knows without the project: WebAuthn terms `rpId`, `userHandle`, `allowCredentials`, `residentKey`, `prf` (`S2/bitwarden/stories.json:120`), ASP.NET Core `AuthorizeAsync`, `NotFoundException` (`:57`), "Command Query Separation", "primitive obsession" (`:152`), and `strict`, `non-strict`, `BCFIPS` (`S2/keycloak/stories.json:150`). Substring `strict` would match "restrict"; I checked and no requirement is counted only through it. Mastodon is marked FROZEN but its sheets were "derived from ground_truth.json and the §11/§12 vocabulary" (`S2/mastodon/stories.json:5`), and §12 lists `CAS_LOGIN_URL`, `ONE_CLICK_SSO_LOGIN`, `AUTHORIZED_FETCH`, `DISALLOW_UNAUTHENTICATED_API_ACCESS` as tokens the May idea-21 RAG outputs introduced (NB:1236-1242). So "fact sheet written before generation" (`S2/README.md:6`) is not true for Mastodon. Without those four, 2 of 5 Mastodon stories tie. Good news: B-A survives every variant (section 1).
Action: George reviews the ten draft stories against the docs; freeze them; do not edit identifier lists to chase results. Report the registered result plus one pre-declared sensitivity (word-boundary, generic names removed, list published). Note: a fact-sheet edit needs only a re-run of the analyzer, not of generation; only a change to story text needs new generations, and that would break the 6 Nov freeze.
Hours: author 3, machine 0.

### F6 (MAJOR): "whole corpus beats retrieval only on the smallest corpus" confuses corpus size with retrieval coverage
NB:1522-1526 attributes D-B to corpus size, from two corpora. My recount: Bitwarden passages hold 31% of the sheet identifiers and the corpus 100%; Mastodon passages already hold 87%, the same as the corpus. The idea-19 interleave gives 3-5 of the 8 slots to code passages (header parse in command 7; interleave at `SC/run_cross_family_winning_config.py:268-276`), which halves the document budget. The `n_code_chunks_guess` field in every `retrieval_frozen.json` says 0 because `SC/run_study2.py:309` looks for "code" in metadata that only holds `agent_source`. A reader will think code search failed again.
Action: reword to "pasting the corpus helped where the retrieved passages missed most of the documented identifiers"; report the coverage table; fix or footnote the field.
Hours: author 1.

### F7 (CRITICAL): no thesis text exists, and the week is mostly writing
No `thesis/` folder exists at the workspace root (command: `ls`); the master plan's first draft of 9 Nov is not on disk (`podcast-so-far/sources/where-things-stand-2026-11-12.md:21`). Registered deliverables Π1.1 literature review, Π2.1 background, Π5.1 thesis and Π5.2 user guide are missing (`where-things-stand-2026-11-12.md:33`). A committee grades the document, not the notebook.
Action: write first, in this order: Ch 6 results (Study 2 first), Ch 4-5 architecture and implementation (from code), Ch 1 and 7, Ch 2-3 background and related work (with a real search, 15-25 references). Use the notebook as raw data, never as prose.
Hours: author about 35-40.

### F8 (MAJOR, change 5): answer EE1 and EE2 with numbers, and say "not shown"
EE1 and EE2 are the registered questions the evidence does not answer. The deck answers EE1 only as a contrast (`presentation/council/final-fable-examiner.md:43`). Section 2 gives the honest answers and the numbers (recall 0.000-0.225; no-match rate higher with docs in 14/20 cells; human review pending). If the review finishes, EE2 becomes "documented-arm requirements were labelled S/G/U at x/y/z vs the no-docs arm", which is the first real EE2 answer.
Action: one results subsection per research question with a verdict word (not shown / not shown / established for identifier use), and a registered-vs-delivered table.
Hours: author 2.

### F9 (INFO): not worth doing this week
- The renamed-identifier control (`MASTER_PLAN_2026-11-02.md:28`). Arm A at 0-0.10 already shows the names do not come from memory; the control tests faithfulness, which the human review covers; it breaks the 6 Nov freeze.
- Any new arm, model, or N. More runs do not fix construct validity, and every new run reopens the freeze.
- The content judge over Study 2 records and κ for the retrieval-judge worksheet. Both are uncalibrated proxies; they add a number an examiner will discount.
- F1 on the five Mastodon Study 2 stories. F1 is secondary and phrasing-bound.
- A threat-modelling demo. A half-day demo with no evaluation invites "so evaluate it".
- More deck polish. The deck exists; the thesis does not.
- Re-mining C-B or D-B with new variants.

### F10 (MAJOR): the title promises threat modelling the tool does not do
Registered title: "Automated Generation of Security Requirements and Threat Modelling using RAG and LLMs in the SSDLC" (`podcast-so-far/sources/registered-plan-2026-01-03.md:16-17`); implementation promised "threat category mapping" (`:150`). The schema has `threat_mappings`; no prompt asks for it; 0 in 1,749 Study 2 requirements (command 5). The master plan rules out silence (`MASTER_PLAN_2026-11-02.md:80`).
Recommendation: ask in the handover email for the title to drop "and Threat Modelling" (for example "Automated Generation of Security Requirements using RAG and LLMs in the SSDLC: an evaluation of documentation grounding"). If the title cannot change, keep it and add a clear scope section in Ch 1 and Ch 7: what threat modelling would mean here (STRIDE or ASVS-to-threat mapping per requirement), why it was scoped out (the evaluation problem consumed the project after the audit), and that the schema field exists unused. Do not build a demo.
Hours: author 1.

### F11 (MAJOR): the promised expert validation by 2-3 security professionals is not delivered
Registered: "Expert validation δείγματος (2-3 security professionals)" (`registered-plan-2026-01-03.md:163`) and §6.6 "Expert Validation" (`:227`). Delivered: nothing yet. The colleague is unnamed (`where-things-stand-2026-11-12.md:18`).
Recommendation: do not call the Study 2 review "expert validation" unless the second rater is a practising security professional. Get one external rater with security experience for 2-3 hours (60 items). Report it as "two-rater correctness check (author + one security professional), κ = ...". In the plan-vs-delivery table mark expert validation "partially delivered: one external rater, 60 items". If no one is available, report single-rater, state the self-review bias, and mark it "not delivered". Never imply 2-3 experts.
Hours: author 1 to organise; external rater 2-3.

### F12 (MAJOR): over-stated claims about Study 2 in the current documents
1. HO:15-17 "Documentation access raises the share...": the treatment is documents plus citation mandate (F4).
2. HO:17 "pooled 15/15 stories positive, p ≤ 0.0006": exploratory, post hoc, not labelled (F3).
3. HO:18 "with ≈ 0 invented identifiers" and NB:1515-1517 "Hallucinated identifiers are rare... in Mastodon it is zero in every arm": fact-sheet-bounded (F2).
4. HO:19 and NB:1522-1526 "beats retrieval only on the smallest corpus... depends on corpus size": two corpora; coverage explains it (F6).
5. NB:1508 "Documentation access is the effect (ΕΕ3)": EE3 asks about implementation-specific requirements; identifier presence is a necessary, not sufficient, proxy.
6. NB:1511-1514 "the contamination signal, small but real": arm A's "unsup" are real, memorised names; calling them contamination is a hypothesis.
7. `S2/README.md:6` and `presentation/master_outline.md:79` "fact sheet written before generation": not for Mastodon (F5).
8. `SC/build_study2_review_sheet.py:122` "Which system produced each item is hidden": false (F1).
9. The brief's "all 30 story pairs": 15 stories × 2 models, not 30 independent units.
10. NB:1393 and manifests "B: frozen idea-19 passages, idea-15 exemplars": arm B uses the idea-21 template with citation instructions, not the idea-15 RAG template of the cross-family matrix, so Study 2's B is not the same "RAG" that Chapter 6's F1 matrix tests.

### F13 (MAJOR): over-stated claims surviving in older "current" documents
1. HO:44-143, the 2026-05-25 "CURRENT STATE" block: "the headline methodology contribution" for idea 21 (HO:156), "reliably grounds" and "makes that benefit reliably reproducible" (HO:118-125), "97-100% relevant" (HO:135, recount 92.2-100), "zero bad reqs" from "Manual deep read (Claude)" (HO:136), "the RAG pipeline reliably produces high-quality, project-grounded requirements" (HO:141-143). All superseded but still headed "read this section".
2. NB:1051-1061 "unambiguous evidence... base LLMs do not have these specific Mastodon env vars": one project, five AI-written stories, identifier use only.
3. NB:1024-1025 "with N=10 the d_z=+2.11 would clear easily": post hoc power reasoning.
4. NB:726-727 and HO:335 "1/20 cells reaches per-story p<0.05": the table has no per-story p below 0.22 (`corrections.md:21`); NB:758-761 bullet counts mislabelled ("3 STRONG +: ... (4 cells)").
5. NB:933 "exactly the RFC 9106 parameters": OWASP cheat-sheet minimum, and supplied by the shared exemplar (`chair_rulings.md:11-13, 21`).
6. NB:940-941 "The headroom for RAG to help is zero" for Keycloak: a null F1 is not zero headroom; Study 2 Keycloak B-A is +0.49/+0.54.
7. `presentation/master_outline.md:7` "Given only generic examples, local LLMs already write defensible..." and `:36` "the models already know the textbook answer": contradicted by ruling R12/R13 (`chair_rulings.md:21-22`).
8. `master_outline.md:89` "keyword expansion harmful", "BM25 strongest single idea": single-run ablation, never re-run on enriched corpora (`master_outline.md:93` B4).
9. HO:333 "The adversarial probe sidesteps this [contamination]": the rulings ban "defeats contamination" (`master_outline.md:97`).
Action: put a dated "SUPERSEDED" banner on HO:44 and stop citing HO below line 21 in the thesis.
Hours: author 0.5.

### F14 (MINOR): date slips and record hygiene an examiner will spot
NB:1445 "Addendum 2026-11-03" for an event on 2 Nov (`corrections.md:43`); HO:9 heading "2026-11-03"; NB:1458 "retry 07:0x"; `n_code_chunks_guess` (F6); notebook §9 time "about 30 hours" vs archived ~42 h (`corrections.md:24`). Fix in an errata line, not by rewriting history.
Hours: author 0.5.

### F15 (INFO): what is solid and should be said with confidence
The Study 2 numbers reproduce exactly from raw records. Pre-registration was committed 1 h 50 min before the first full cell and its body never changed. No fictitious exemplar token leaked into any output. Retrieval delivered content in every story (no story with zero fact-sheet identifiers in the passages). B-A survives word-boundary matching and generic-name removal in 28 of 30 pairs with no negatives. The audit postmortem is a model of honest reporting.

### F16 (MAJOR): the human review cannot carry per-arm claims alone
60 items over 11 project-by-arm strata (`SC/build_study2_review_sheet.py:64-73`) gives 5-6 items per stratum and about 15 per arm. A per-arm difference of 20 points will not be distinguishable. Pre-registered as descriptive in effect, it should be reported that way: the share of U labels pooled over documented arms vs arm A, with intervals, and κ.
Action: report as descriptive with intervals; do not test per project.
Hours: 0 extra (inside F1).

## 4. The 15 hardest questions, ranked by danger

**Q1 (HIGH).** "Your pre-registered primary contrast, C minus B, is null, and with five stories per cell it could never reach 0.05. Your headline is a secondary contrast and a pooled test added after you saw the results. Why is this not outcome switching?"
- Follow-up: "Then why did you pre-register a test that could not pass?"
- Best honest answer: "C-B was primary because it re-tested the one result I had withdrawn. It is reported first, as null. B-A was pre-specified with a direction, 'B-A > 0 in every project', before the run, and that prediction held in all six cells. The per-cell floor was a design error I report; the pooled sign test is labelled exploratory. I do not claim more than direction and size."
- Evidence: NB:1412-1422, NB:1488, NB:1530-1535; git 4ca9166 at 00:35:45.
- Gap: no pre-specified pooled or sign rule; Chapter 6 text that orders the contrasts honestly.

**Q2 (HIGH).** "Arm A never saw the documentation. Of course it cannot cite names that exist only there. Isn't B minus A true by construction? What did you learn?"
- Follow-up: "Name one result that could have come out otherwise."
- Best honest answer: "The direction was nearly certain; the sizes were not. Memorised knowledge of these names was small, 0 to 0.10. Even with documentation, 39 to 70 percent of requirements cite nothing documented. Retrieval put only a third to a half of the documented names in front of the model on Keycloak and Bitwarden, and pasting the whole Bitwarden corpus closed that gap. Those could have come out otherwise."
- Evidence: NB:1478-1485; recheck coverage table (section 1).
- Gap: human-judged usefulness; coverage numbers are not yet in the notebook.

**Q3 (HIGH).** "You call the review blinded. Each item shows the reviewer either no documentation, passages, a token list, or the whole corpus. And the reviewer is you. In what sense is it blind?"
- Follow-up: "Who is the second reviewer, and are they a security professional?"
- Best honest answer (after F1 is done): "The first sheet revealed the arm through the evidence shown. I rebuilt it before labelling so every item shows the same evidence, recorded the change, and a second rater with security experience labelled independently; κ is x."
- Evidence: `SC/build_study2_review_sheet.py:122, 131-140`; NB:1424-1429.
- Gap: the rebuild, the second rater, the labels.

**Q4 (HIGH).** "You report about zero invented identifiers. Your counter only looks for names already on your fact sheet. How could it ever see an invented one?"
- Follow-up: "So what is your hallucination rate?"
- Best honest answer: "It could not. The correct statement is that no fact-sheet name was credited to documentation that lacked it. An open screen against the docs and the source repository finds a small number of invented-looking names in every arm, including the documented ones; the human labels give the rate."
- Evidence: `SC/analyze_study2.py:131-147`; command 2 counts.
- Gap: the screen in the thesis, a human pass over its list.

**Q5 (HIGH).** "EE2 asks whether RAG reduces false positives and hallucination. Your pipeline's own hallucination rate went up with RAG in 14 of 20 cells. Explain."
- Follow-up: "Then what evidence do you have for EE2 at all?"
- Best honest answer: "That field is the share of requirements matching no item of a three-to-four-item answer key; extra correct requirements raise it. It is not a hallucination measure, so it cannot answer EE2 either way. EE2 is not answered by the automated evidence; the human review is the measure, and it is [pending / result]."
- Evidence: `corrections.md:40`; command 3; NB:1424-1429.
- Gap: completed human review.

**Q6 (HIGH).** "The title promises threat modelling. Show me one threat model your tool produced."
- Follow-up: "Why should we not judge the thesis against its registered title?"
- Best honest answer: "None exists. The schema has a threat_mappings field; no prompt asks for it; it is empty in all 1,749 Study 2 requirements. After the audit, the evaluation problem took the project. I have asked for the title to drop threat modelling, and Chapter 7 states it as unfinished work with a concrete design."
- Evidence: `registered-plan-2026-01-03.md:16-17, 150`; command 5.
- Gap: title request or scope paragraph.

**Q7 (HIGH).** "Who wrote the Keycloak and Bitwarden stories and fact sheets? They define your outcome, they are marked DRAFT, and they contain WebAuthn spec names, ASP.NET Core method names and the word 'strict'."
- Follow-up: "Did you edit them after you saw the results?"
- Best honest answer: "My AI assistant drafted them from the documentation; I reviewed and froze them on [date], with no edits after the results except [logged list]. Some identifiers are generic. With word-boundary matching and a published list of generic names removed, B minus A stays positive in 28 of 30 model-story pairs, no negatives, cell means 0.23 to 0.40."
- Evidence: `S2/keycloak/stories.json:5,150`; `S2/bitwarden/stories.json:5,57,120,152`; command 1.
- Gap: George's review and freeze; the sensitivity in the thesis.

**Q8 (HIGH).** "How do you know a cited identifier is used correctly? A requirement that tells you to set CAS_DISABLE_SSL_VERIFICATION scores the same as one that forbids it."
- Follow-up: "So what does your primary outcome measure in security terms?"
- Best honest answer: "It measures whether the requirement names a real documented setting, not whether the advice is right. That is necessary for EE3, not sufficient. The S/G/U label checks correctness."
- Evidence: `SC/analyze_study2.py:17-21, 139-144`.
- Gap: human labels.

**Q9 (MEDIUM).** "Arm B's prompt says the model MUST reference the documentation and cite tokens by exact name. Arm A is not told that. Is your effect the documents or the instruction?"
- Follow-up: "Why not a documents-without-instructions arm?"
- Best honest answer: "The treatment is the package, documents plus an instruction to use them; I name it that way. The instruction alone cannot produce real names: arm A's system prompt also carries the citation rule and it cites almost none. Separating the two is future work."
- Evidence: `data/winning_prompts_idea21/rag_user_prompt.txt:144-170`, `system_prompt.txt` (GROUNDED CITATION RULE); command 4; `chair_rulings.md:8`.
- Gap: no instruction-free docs arm.

**Q10 (MEDIUM).** "EE1 asks for recall comparable to documented requirements, judged against ASVS. What recall did you reach?"
- Follow-up: "Is a null on an instrument you call broken a result?"
- Best honest answer: "Low in both arms: 0.000 to 0.225 without documents, 0.037 to 0.147 with them, no significant per-story difference in 20 cells. A correct PKCE requirement scores 0.806 and counts as zero, so the number bounds the matcher more than the models. EE1 is not shown."
- Evidence: command 3; `RAG_RETRIEVAL_AUDIT_2026-05-19.md:76-90`; `corrections.md:21`.
- Gap: no ASVS coverage measure; no human recall check.

**Q11 (MEDIUM).** "For two weeks a pipeline that retrieved nothing produced significant p-values. Why should we trust anything since? What stops a silent failure in Study 2?"
- Follow-up: "Your own frozen file says zero code chunks per story. Did code search fail again?"
- Best honest answer: "Study 2 freezes and stores every passage, so anyone can check them: every story has real passages containing documented names, 3 to 5 of 8 are code. The zero is a mislabelled diagnostic field. Prompt-leakage tests, manifests with digests, and the rule 'read raw outputs before numbers' caught four later failures."
- Evidence: `S2/*/results/*/retrieval_frozen.json`; `SC/run_study2.py:309`; NB:1356-1365.
- Gap: footnote the field; no test that fails on the fallback.

**Q12 (MEDIUM).** "Your Mastodon stories were written by your AI assistant from the corpus, and their fact sheets include names taken from a May RAG pilot's outputs. Isn't the Mastodon outcome tilted toward the documented arm?"
- Follow-up: "Then is Mastodon a replication or a re-use?"
- Best honest answer: "Re-use, on new models. The four pilot-derived names are real documented settings; without them B minus A stays positive on Mastodon (+0.40 and +0.26), with two stories tied. Keycloak and Bitwarden are the independent cases."
- Evidence: `S2/mastodon/stories.json:5`; NB:1097-1100, 1236-1242; command 1 variant.
- Gap: independently written stories (future work).

**Q13 (MEDIUM).** "How much of this work is yours? Code, notebook, stories, fact sheets, audit forensics and reads were produced by AI."
- Follow-up: "Explain from memory why the threshold 0.7 returned nothing."
- Best honest answer: "The decisions are mine: archive raw outputs, the audit request, the threshold fix, model roles, corpus equity, the Study 2 design, the reviews. Code and drafts were produced with my AI assistant under my direction, declared in the thesis. Cosine scores on this corpus sit at 0.45 to 0.65, so a 0.7 bar admitted nothing and the retriever returned its fallback silently."
- Evidence: `corrections.md:6-8, 11`; `chair_rulings.md:16`.
- Gap: a written AI-use declaration; rehearsal.

**Q14 (LOW).** "You conclude whole-corpus prompting beats retrieval only on small corpora. You have two corpora."
- Follow-up: "So what is the mechanism?"
- Best honest answer: "Coverage, not size: the Bitwarden passages held 31 percent of the documented names and the corpus all of them; on Mastodon the passages already held 87 percent and pasting everything added nothing. Half the retrieval slots go to code, which halves the document budget."
- Evidence: command 1 coverage; NB:1522-1526.
- Gap: a third corpus.

**Q15 (LOW).** "Your models changed between studies, the JSON mode changed mid-protocol, and N is 3 at temperature 0.1. Are the repeats informative?"
- Follow-up: "Would Study 2 replicate on the May models?"
- Best honest answer: "The repeats are not independent cases; the unit is the story, and every test is paired by story. The JSON change was logged before any result and applied to all arms; one parse failure in 330. The May builds cannot be recovered; the stored prompts and digests let anyone re-run Study 2 on current builds."
- Evidence: NB:1445-1454, 1460-1465; manifests `ollama.digests`.
- Gap: none that matters this week.

## 5. The five changes that most improve defensibility in one week (with F7 writing as the frame)

| Rank | Change | Finding | Author h | Other h |
|---|---|---|---|---|
| 1 | Rebuild the review sheet with uniform evidence, then two-rater labelling | F1, F11, F16 | 5 | rater 2-3 |
| 2 | Open invented-identifier screen + pre-declared sensitivity; reword hallucination claim | F2, F5 | 3 | machine 0.2 |
| 3 | Order the contrasts honestly; label pooled as exploratory; name the treatment | F3, F4, F12 | 2.5 | 0 |
| 4 | Review and freeze the 10 draft stories without chasing results | F5 | 3 | 0 |
| 5 | EE1/EE2 verdicts with numbers; registered-vs-delivered table; title request | F8, F10 | 3 | 0 |

Total about 16.5 author hours, leaving about 35-40 for writing (F7).

## 6. Verdict

A fair committee would accept this as an evaluation-methodology MSc: a working local pipeline for generating security requirements, a well-documented case of a silent retrieval failure and the checks it led to, and one pre-specified experiment showing that giving local models a project's documentation, with instructions to use it, makes them name real documented configuration in 30 to 61 percent of requirements where they otherwise name almost none. The same experiment shows that an extract-then-cite add-on gives no reliable gain and that pasting the whole corpus helps only where retrieval misses the documented names. EE1 and EE2 must be reported as not shown, and threat modelling and expert validation as not delivered or partly delivered. If the week goes badly (no complete text, an unblinded or missing human review, or the HANDOFF wording copied into the thesis), the risk is a borderline grade or a return for major revisions, because the committee would see a lab notebook under a title it does not match, with its strongest numbers over-stated.

## 7. Safe wording for the first minute

1. "I built SecReqGen, a local pipeline that writes security requirements from user stories, and I evaluated when a project's own documentation changes what local models write."
2. "On fifteen stories whose correct answer depends on documented configuration, giving the models the documentation with instructions to use it raised the share of requirements that name a documented project identifier from at most 0.10 to between 0.30 and 0.61, in all six project-model cells and for every story under both models."
3. "Without the documentation the models almost never produced those names, so what they had memorised about them was small."
4. "An extract-then-cite step on top of the same passages added a small difference that was not reliable, and pasting the whole corpus helped on Bitwarden, where the retrieved passages held only about a third of the documented names, but not on Mastodon."
5. "These results count identifier use, not correctness; recall against documented requirements and a reduction in hallucination were not shown with the instruments I had, and the human correctness check is reported separately."
6. "The project also documents a retrieval bug that silently returned nothing for two weeks while the statistics looked significant, and the checks that have caught every silent failure since."
