# Science claim ledger and research questions (2026-11-14)

Paths. NB = /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/secreqgen/docs/RAG_ABLATION_LAB_NOTEBOOK.md.
COR = /Users/georgeg/Documents/Uni Docs/Thesis/podcast-so-far/corrections.md.
S2 = /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/study2.
CR = /Users/georgeg/Documents/Uni Docs/Thesis/presentation/chair_rulings.md.
I did not open review_key.json. I did not run any model.

## 0. What I checked myself (against the first-pass inventory)

- Study 2 table in NB 1478-1505 matches S2/analysis_2026-11-02.json (per-cell mean_diff, d_z, p for C-B, B-A, D-B) and the pooled file (gemma4 B-A: +0.489, d_z 1.83, p 6.1e-05, 15 of 15 stories). Command: python3 -I reading both JSON files.
- Cross-family F1: I read all 20 non-bug "winning" multi_run_report.json files. Per-story primary p below 0.05: 0 of 20. Per-run p below 0.05: 8 of 20. Per-run p below 0.0025 (Bonferroni for 20): 3 of 20 (bitwarden qwen3, gitlab gemma4, mattermost qwen3). This matches COR:21. The NB table at 730-751 is wrong in its prose (NB 755 says "3 STRONG +" and lists 4; NB 1 of 20 at 725 and 1073 is wrong).
- Note: the NB section 9 table (730-751) still shows the pre-fix Bitwarden rows (the "bug_pure_doc_only" cells, no code search). The path-fixed Bitwarden cells are in NB 897-902. Use those.
- Recall (my own calculation, not in any document): mean recall over the 20 winning cells is 0.070 without documents and 0.088 with RAG. RAG recall is higher in 14 of 20 cells. Mean precision is 0.040 and 0.039. These use the strict 0.85 match. Treat as exploratory.
- All 20 winning cells: run_001 has no retrieval context of 41 characters. Retrieval works after the fix.
- The Study 2 identifier "unsupported" count only covers identifiers that are on the fact sheet. Evidence: scripts/analyze_study2.py lines 47-48 (found() tests only the fact-sheet list) and 138-147. It cannot see a made-up identifier that is not on the fact sheet.
- metrics.py line 30 says hallucination_rate is "Fraction of generated that are made up". The code computes FP / total_generated, a no-match rate against 3 or 4 ground-truth items. The label is wrong (COR:40).
- Study 2 README (S2/README.md) says story texts "deliberately avoid the identifiers" and the identifiers are what "the docs establish". Mastodon fact sheets were "derived from ground_truth.json and the 11/12 vocabulary" (S2/mastodon/stories.json status field). Keycloak and Bitwarden status: DRAFT (line 5 of each stories.json).
- Review sheet: 60 items, label scheme S (supported and correct project-specific), G (generic but correct), U (unsupported or wrong). Both label CSVs have 60 empty rows (S2/review/labels_*.csv, header item,label,note).

## 1. Claim ledger

### C1. Every pre-19-May retrieval returned the 41-character fallback, so every earlier RAG result is void. Status: SAFE
- Evidence: 1,280 story-runs archived; 1,278 logged a retrieval; all 1,278 are "No relevant security documentation found." The other 2 (mastodon, gemma4, MT-US-001, runs 4 and 6) failed JSON parsing before saving. Cause: similarity_threshold 0.7, real top scores about 0.45 to 0.65.
- Sources: RAG_RETRIEVAL_AUDIT_2026-05-19.md:12-33 and 71-74; /Users/georgeg/Documents/Uni Docs/Thesis/presentation/council/recount-1278.md:3-6; COR:9-12.
- Use as: a methodological finding (a manipulation check failed silently). Never as a RAG result.

### C2. After the fix (threshold 0.4) retrieval returns content in every post-audit cell. Status: SAFE
- Evidence: I checked run_001 in all 20 winning cells: none has a 41-character context. The first pass gave lengths of 828 to 11,506 characters over 26 directories (INFERRED for the other 6).
- Source: command in /Users/georgeg/Documents/Uni Docs/Thesis/CLAUDE.md (retrieval check); config.py line 101 (similarity_threshold: float = 0.4).
- Caveat to say once: the run JSON does not store model or threshold; the model name comes from the folder name.

### C3. Giving the model the project documentation raises the share of requirements that cite documented project identifiers (B minus A). Status: CAVEAT
- Evidence: B-A positive in 6 of 6 cells, mean difference +0.30 to +0.54, d_z 1.05 to 1.81; in 30 of 30 model-by-story pairs. Per-cell p is 0.062 in every cell, which is the smallest p a two-sided Wilcoxon can give at n=5.
- Sources: NB 1478-1497, 1508-1514; S2/analysis_2026-11-02.json.
- Caveats: (a) The outcome is nearly mechanical. The stories avoid the identifiers and the identifiers come from the docs, so a model that reads the docs will cite them. The claim "documentation is used" is safe. The claim "the requirements are better" is not shown until the human review is done. (b) Keycloak and Bitwarden stories and fact sheets are AI-drafted and still DRAFT; they were run before George's review. (c) Mastodon fact sheets were built from the probe vocabulary, so they are not independent of the earlier probe. (d) n=5 stories per cell, two models, N=3 repeats at temperature 0.1.

### C4. Pooled over 15 stories, B minus A is positive for every story and both models (p 0.0001 and 0.0006). Status: CAVEAT
- Evidence: gemma4 15 of 15 positive, d_z 1.83, p 6.1e-05 (file) or 0.0001 (NB); qwen3.8 15 of 15, d_z 1.48, p 0.0006.
- Sources: NB 1499-1505; S2/analysis_pooled_exploratory_2026-11-02.json; HANDOFF.md:10-17.
- Caveat: exploratory; added after the per-project results were read (NB 1534-1535). Stories nest inside projects. Say "all 15 stories moved the same way" and do not lead with the p-value. HANDOFF writes "p <= 0.0006": fine.

### C5. Without documents, models cite almost no project-specific identifiers (arm A is 0.00 to 0.10). Status: CAVEAT
- Evidence: arm A 0.00 to 0.10 in six cells; the memorised identifiers are highest for Keycloak with qwen3.8 (0.47 distinct per story).
- Sources: NB 1478-1485, 1510-1514.
- Caveat: this is small, real contamination for the most popular project. Contamination is plausible, not defeated (COR:36). The renamed-identifier control was planned and never run.

### C6. Retrieval arms add about no invented identifiers. Status: CAVEAT (strong)
- Evidence: cited fact-sheet identifiers not found in the supplied docs: 0 to 0.27 per story in B, C and D; 0 in every Mastodon arm.
- Sources: NB 1515-1517; scripts/analyze_study2.py:47-48, 138-147.
- Caveat: only identifiers on the fact sheet are checked. This measures "memorised or guessed real identifiers", not fabrication. Never write "hallucination rate near zero". The honest wording is: "of the fact-sheet identifiers the models cited, almost all were in the documentation they were given". A real fabrication rate needs the open-vocabulary check (task T6) and the human U labels (T2).

### C7. Extract-then-cite (C) adds little over plain retrieval (B). Status: CAVEAT
- Evidence: C-B +0.06 to +0.16 in 5 of 6 cells (mastodon gemma4 is -0.04); no cell significant (smallest p 0.125); pooled p 0.32 (gemma4) and 0.056 (qwen3.8).
- Sources: NB 1491-1498, 1518-1521.
- Caveat: low power (n=5). Say "no reliable gain detected, small positive direction". Do not say "no effect". Arm C also adds instructions, not only a token list (CR item 1, last bullet). The pre-registered primary contrast gave a null; that is a finding (NB 1421).

### C8. Pasting the whole corpus beats retrieval only where the corpus is small. Status: CAVEAT
- Evidence: D-B Bitwarden +0.44 (gemma4) and +0.24 (qwen3.8), p 0.062; Mastodon -0.14 and -0.00; Keycloak skipped (about 132K tokens). Prompt tokens 4 to 10 times B (6.2K vs 57.9K Mastodon; 6.6K vs 28.4K Bitwarden). Latency 1.3 to 2 times (per-story times in the state brief: A 64 s, B 70 s, C 77 s, D 397 s are from a different accounting; NB 1525-1526 says 1.3 to 2 times).
- Sources: NB 1522-1526.
- Caveat: corpus size is confounded with project (two projects only). The "corpus size explains it" story is a hypothesis. Check the 64/70/77/397 s figures against the manifests before quoting them; NB 1527 gives 25 s and 55 s per story-arm per model and 1.3 to 2 times for D, which does not match 397 s.

### C9. On the 8 generic stories per project, F1 shows no consistent RAG advantage. Status: CAVEAT
- Evidence: per-story Wilcoxon (primary): 0 of 20 cells significant. Per-run (sensitivity only): 8 of 20 at p<0.05, 4 higher with RAG and 4 lower; 3 survive Bonferroni. Mean recall 0.070 vs 0.088 (my calculation).
- Sources: COR:19-23; my read of the 20 multi_run_report.json files; NB 730-751, 897-902.
- Caveats: F1 measures phrasing against 3 or 4 ground-truth items at match 0.85 (0.70 to 0.85 scores zero, RAG_RETRIEVAL_AUDIT 76-90). The May documented-arm template also had extra instructions and 3 worked examples, one equal to a Bitwarden ground-truth item (CR item 1). More retrieved content can lower F1 through the precision penalty (NB 904-909). Per-run repeats are near-identical at temperature 0.1, so they are not independent cases (CR item 4). The ground-truth author of the 40 May stories is not confirmed (final-chair-decisions checklist item 5).

### C10. On five Mastodon stories that need the project docs, no-doc runs cite 0 docs-only identifiers and RAG runs cite 5 to 7. Status: CAVEAT
- Evidence: Codex recount over 5 runs: 0.0 / 0.2 (baseline) vs 7.2 / 6.6 (RAG), qwen3 / qwen3.6. Retrieval brought 24 CAS variables; the model cited about 8.
- Sources: NB 1042-1052, 1330-1333; CR item 1 (19 counted strings; none in shared templates; strings a story names are excluded).
- Caveats: five hand-made stories (written by the AI assistant from the ingested corpus, NB 1097-1100); two models; N=5; the same five stories are Study 2's Mastodon cells, so Study 2 is a re-run on new models and not an independent replication for Mastodon. Cite the Codex recount, not the 5 to 7 first-run numbers.

### C11. Idea 21 (extract-then-cite) lifted citation density by 16 and 18 points and utilisation to 76.6 and 89.6 percent. Status: DO_NOT_CITE
- Why: the prompts contained the probe's answer vocabulary, and the baseline arm lost its worked examples. Withdrawn at the 25 Oct council.
- Sources: NB 1312-1333; COR:17; HANDOFF.md:23-36 (the later HANDOFF text at "CURRENT STATE 2026-05-25" still calls it the headline contribution; that text is superseded).
- Same status: all pre-audit F1, d_z and verdicts (Path A N=20, the qwen3.6 sub-test, the 16-cell matrix, December and January logs), the "hallucination rates of 55 to 86 percent", and the "+100%" improvement figures (COR:12-16, 40-41).

### C12. The generated requirements are correct and high quality (judge 97 to 100 percent relevant; manual read found zero bad requirements). Status: DO_NOT_CITE as proof of correctness
- Why: the judge (llama3:8b) was never calibrated against humans; Codex recounts 92.2 to 100 percent. The 30-pair kappa worksheet calibrates a different judge (the retrieval judge) and was never scored. The "manual deep read" of about 920 requirements was done by the AI assistant. No human has checked one requirement yet. The read also made an RFC 9106 error.
- Sources: NB 872-879, 1336-1340; COR:35, 39; CR item 3.
- Safe use: "an automated screen put both arms near ceiling (0.922 to 1.000); this shows the screen cannot tell the arms apart, not that the requirements are correct".

### Never say (extra, not in the 12)
- "Zero-shot". Say "no-documentation baseline with the same worked examples and system context" (CR item 13).
- "The arms differ only in the documentation" for May runs (CR item 1). For Study 2 say "the arms share the system prompt, examples and budget and differ in the project information and the instructions that refer to it".
- "PBKDF2 600,000 iterations" or "Argon2id 19 MiB, 2, 1" as evidence of documentation use or of unaided knowledge. Both come from the shared worked example. The Argon2id values are from the OWASP Password Storage Cheat Sheet, not RFC 9106 (CR items 1, 3, 12).
- "RAG improves recall" or "RAG reduces hallucination" (no valid evidence either way yet).
- "Contamination is defeated or excluded".
- "The tool does threat modelling". The schema has threat_mappings, formatter.py prints it, no prompt asks for it.
- "Pre-registered" without "written in the lab notebook and committed before any full run, not an external registry" (COR:42).
- "Reproduced". Say "repeatable"; the May model builds cannot be recovered (COR:37).
- "Chapter 7" for results. The registered plan has results in Chapter 6.

## 2. Research questions: what can be said now

### EE1 recall (OWASP ASVS frame)
- Honest answer today: the thesis cannot say that RAG reaches recall "comparable to documented requirements". The only recall data is the May matrix. Mean strict recall is 0.07 (no documents) and 0.088 (RAG) over 20 cells, and per-story tests are null in 20 of 20 cells. Low absolute recall mostly reflects phrasing and tiny ground truths (3 or 4 items per story at match 0.85). I did not find any analysis of recall by ASVS category (INFERRED: not checked in code).
- Evidence: my read of the 20 multi_run_report.json files; COR:19-23; RAG_RETRIEVAL_AUDIT 76-90.
- Missing: any recall measure that is not phrasing. A fact-coverage measure (what share of a story's documented facts a requirement set covers) would be closer, but needs human or judged labels.
- One week can add: (1) F1 and recall on the 5 Mastodon stories for the four arms (registered secondary, NB 1431-1434); (2) the same 20 May cells re-scored with the 0.70 threshold as a sensitivity check (reuses raw runs); (3) fact coverage from the human review if the S labels allow it. Be explicit that EE1 is answered as "inconclusive and partly a measurement limit", not "yes".

### EE2 false positives and hallucination
- Honest answer today: not answered. The pipeline's hallucination field is a no-match rate against a small answer key (metrics.py:30 is mislabelled). Study 2's unsupported-identifier count is a narrow proxy (fact-sheet identifiers only): 0 to 0.27 per story in the documented arms. The registered promise was "reduces false positives and hallucination compared with zero-shot"; the thesis has no valid precision measure.
- Evidence: scripts/analyze_study2.py:47-48, 138-147; NB 1515-1517; COR:40.
- Missing: the blinded human review (first human check of correctness in the thesis); the open-vocabulary fabrication check.
- One week can add: (1) complete the 60-item review and report per-arm S, G, U rates with Wilson intervals (about 5 items per project-by-arm cell, so about 15 to 20 per arm: intervals will be wide, about plus or minus 0.2; INFERRED from NB 1424-1429, not from the key); (2) the open-vocabulary identifier audit (task T6) for a real fabrication rate on all 330 records, no model needed; (3) state the one-reviewer limitation or add a second reviewer and report kappa.

### EE3 specificity (real technologies, constraints, configuration)
- Honest answer today: this is the strongest part. Documentation access moves the share of requirements that cite documented identifiers from about 0 to 0.30 to 0.61 in every cell, and all 15 stories move the same way. Extract-then-cite adds little. Whole corpus helps only on the smallest corpus tested.
- Evidence: NB 1478-1526; S2/analysis_*.json.
- Missing: (1) proof that the cited identifiers are used correctly (human S labels); (2) contamination control (renamed identifiers); (3) frozen Keycloak and Bitwarden stories; (4) a check that the measure is not driven by a few short or generic identifiers.
- One week can add: all four of those. Safe headline wording: "Documentation access makes models cite the project's own configuration names; whether the requirements are correct is judged in the blinded review."

## 3. Tasks (also returned in structured form)

Order: freeze stories first (T1), then label (T2). Run machine jobs while the author labels. Never run two experiment scripts at once: each re-ingest wipes the shared data/vectordb.

## 4. Learning list: see structured output (12 items)

## 5. Validity threats an examiner will raise
1. Circular primary outcome (identifiers come from the docs; stories avoid them).
2. AI-authored stories and fact sheets; Keycloak and Bitwarden unreviewed; Mastodon fact sheets built from probe vocabulary.
3. No validated correctness: judge uncalibrated, deep read by AI, human review not done, one or two reviewers, about 15 to 20 items per arm.
4. Contamination: arm A is not unaided memory; control not run; Keycloak arm A shows memorised identifiers.
5. Power and independence: n=5 per cell (p floor 0.0625), two models, N=3 near-identical repeats, three projects, all open-source with public docs.
6. Confounded arms: May template differences; Study 2 arm C adds instructions; "baseline" carries system context and examples.
7. The registered title and RQ1 and RQ2 are not delivered (threat modelling absent; recall and hallucination measures invalid).
8. Process drift: JSON-mode change (GGUF to nvfp4), stories run as DRAFT, pooled test added post hoc, the model builds of May cannot be recovered, five idle months, a long chain of AI-written documents later found wrong (the audit, the template confound, the RFC error).
