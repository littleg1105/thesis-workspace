# Defence deck and question preparation: state, work to finish, 20 hard questions

Date of reading: Saturday 14 November 2026. All paths below are under "/Users/georgeg/Documents/Uni Docs/Thesis" unless stated. Nothing in the workspace was changed. I did not run render.py (it writes into the workspace). I did not open review_key.json.

## 1. Verdict in five lines

1. The deck is built and internally consistent: 30 slides (20 main, 10 backup), all asides match the script, no layout issue in the last render report (presentation/deck/render/report.json: 30 slides, 0 issues).
2. The deck still tells the audience that Study 2 has not been reported. It was run and analysed on 2 Nov (notebook section 15, lines 1458 to 1541). So the deck is now OUT OF DATE, not only incomplete. Slides 16 and 18 and the Q&A answers 14, 15, 16 still carry placeholders or "pending" wording that section 15 can fill today.
3. Several lines on the slides and in the script are now false or stale (listed in section 3 below): "no output record has been read", "the runs are under the protocol you just saw", "no new inference after 6 Nov 2026", "planned: 6 Nov inference freeze, 9 Nov draft v1, 13 Nov package".
4. Two claims in notebook section 15 disagree with the analysis file. The latency ratio for arm D is 1.35 to 2.9 times, not "1.3 to 2 times" (section 3, item 7).
5. The deck cannot be called finished until three author-owned things happen: the Keycloak and Bitwarden stories are reviewed and frozen, the blinded human review is done (both label files are empty), and the title and threat-modelling decision is made. The deck has a pending-state fallback for all three, so it can be presented even if they slip, but the answer to EE2 stays "pending".

## 2. State of the deck (evidence)

| Fact | Evidence |
|---|---|
| 30 slide ids, 20 main plus 10 backup, 6 sections | presentation/deck/project/deck.json lines 8 to 24 |
| study2-results.html has 81 "[__]" fields; human-review.html 1 (kappa); instruments.html 1; cover.html 1 "[defence date]"; 27 files none | grep -oF "[__]" per file (first pass, re-checked for instruments, human-review, cover) |
| Chip on slide 16 reads "Pending" (lowercase in HTML, upper case by CSS) | study2-results.html, near the diagnostics row |
| Script has a 13-item "Before the defence" list | script_final.md lines 46 to 63 |
| Spoken budget: 2,436 words pending = 18:44; 2,527 words with S16 and S17 completed = 19:26, over the 2,450 ceiling (R21) | script_final.md lines 11 to 13 and 22 to 44; chair_rulings.md line 39 |
| All 30 PNGs in presentation/deck/render/ are older than their slide source (PNG 2 Nov 08:10, sources 09:24 to 10:04) | python mtime comparison I ran; report.json is from the old render |
| presentation/deck/ is untracked in git; the root repo has no remote, so the deck exists in one copy (plus the published private artifact https://claude.ai/artifact/M1NRiPjmfgFnPfuKhGnbis and a Docs rehearsal link, from memory file reference_defence_deck.md, INFERRED still live) | git status in the task header; memory index |
| Human review: 60 items exist in the sheet (60 "### Requirement to label" blocks), two empty label files, 0 labels filled in each | coded_project/real_test_cases/study2/review/review_sheet.md; labels_george.csv and labels_colleague.csv (awk count of non-empty label cells = 0) |
| Keycloak and Bitwarden stories still "DRAFT 2026-11-02, frozen only after George's review" | coded_project/real_test_cases/study2/keycloak/stories.json line 5; bitwarden/stories.json line 5 |
| Q&A heading says "Twenty questions" but there are 22 | script_final.md lines 544 and 546 to 615 |
| Em-dashes remain in 9 slide files (b1 has 13) and 57 lines of the script. Your global rule bans them in new writing. Replace them when editing | grep -c on slides and script |

What is finished: every slide except 16, 17, 18, and the three small items (cover date, S17 kappa, S10 field). The 18-slide non-Study-2 story (audit, F1 null, regimes, probe) is fully scripted, fact-checked by four model seats on 2 Nov, and has backups B1 to B10.

What is open on the slides:

- S01 cover: "[defence date]" (defence date unknown).
- S10 instruments: one "[__]" chip (the human review row) that waits for the review.
- S16 study2-results: whole table, D minus B line, diagnostics row, chip, headline, aside.
- S17 human-review: the kappa field and all bar segments (the bars are empty tracks).
- S18 answers: EE2 and EE3 lines say "pending" for Study 2 and the human review.
- S15 study2, B9 b9-study2, B10 b10-plan: text that was true on 2 Nov and is false now (section 3).
- S19 ledger: "pilot ... results pending" row and "smaller internal review pending".

## 3. Where slides or script disagree with the final Study 2 results (section 15) or with today's facts

1. S16 aside and script (script_final.md "Script (pending)" under heading 16, line about 233): "The runs are under the protocol you just saw. Results are not reported until the specified analysis is available." The runs finished and the analysis exists (notebook line 1458: run 2026-11-02 02:25 to 06:51; analysis_2026-11-02.json). Replace with the completed script.
2. B9 text and script (script_final.md B9 card 3, "no output record has been read"): false now. Results were read, and a pooled analysis was added after the per-project results were read (notebook section 15 "Deviations", line 1530, item c). Add that deviation to B9 and say it is exploratory.
3. Q15 (script_final.md line 592): "No output record is read before the specified analysis." False now for the same reason. Reword: "the per-project analysis was specified first; one pooled analysis was added afterwards and is labelled exploratory."
4. S15 and B9 and S15 aside: "no new inference after 6 Nov 2026". The date is past. The Keycloak and Bitwarden stories were run while still DRAFT (notebook line 1530, item b). State the true sequence instead: run 2 Nov on draft stories; if review changes a story, that story's cells are re-run and the slide is updated.
5. B10 timeline (script_final.md lines 530 to 531; b10-plan.html): "planned: 6 Nov inference freeze, 9 Nov draft v1, 13 Nov package". None of the later items happened (no thesis text exists, per the brief). Replace with the real dated state, or delete the future dates.
6. B9 prediction line: "D minus B similar citation at 10 times or more prompt tokens". Result: not similar. Bitwarden D beats B by +24 and +44 points at 4.3 times the tokens; Mastodon is equal or worse at 9.3 times. The prediction half-failed and must be reported as such (notebook lines 1522 to 1527).
7. Notebook line 1525 to 1526 says "latency only 1.3 to 2 times". From presentation of analysis_2026-11-02.json (latency_s per arm): Mastodon gemma4 B 21.0 s to D 60.6 s (2.9 times), Mastodon qwen3.8 53.7 to 93.9 (1.75), Bitwarden gemma4 23.9 to 39.1 (1.64), Bitwarden qwen3.8 58.5 to 78.9 (1.35). The range is 1.35 to 2.9 times. Use the analysis file, not the notebook sentence. Also the brief says arm D took about 397 s per story; the analysis file shows 39 to 94 s per story-run for D. I could not reconcile this (INFERRED: 397 s may be wall time per story including three runs and model reload). Check before quoting any time.
8. B9 reporting strip says "JSON failures: separate audit". Notebook line 1458 to 1470 gives it: 1 parse failure, Keycloak, gemma4, KC-S2-003, arm B, run 2 (invalid backslash escape in a placeholder), succeeded on the single retry. Errored records: 0 in all three projects (analysis file, n_errors 0). Successful runs: 330 of 330 (120 + 90 + 120 records).
9. S18 EE3 card says "Study 2 primary C minus B: pending, secondary B minus A: pending". Fill from section 15 (values below). EE3 headline "STRONGEST" is supported more strongly now, but only as identifier use.
10. Wilcoxon floor. Every B minus A cell has p = 0.0625 (the smallest value possible at n = 5, notebook line 1488). So NO single cell is significant at 0.05, including the strongest effect. The slide footnote already states the floor. The talk must say "direction in 6 of 6 cells and 30 of 30 model-story pairs, d_z 1.05 to 1.81; the test cannot go below 0.0625 at five stories". The pooled p of 0.0001 and 0.0006 is exploratory and added after reading (lines 1499 to 1506); never lead with it.

## 4. Values for each placeholder (all from the notebook, with the line)

Source tables: primary outcome by arm, notebook lines 1472 to 1485; pre-registered contrasts, lines 1487 to 1498; pooled exploratory, lines 1499 to 1506; reading, lines 1507 to 1529; deviations, line 1530; to-do, line 1538. Non-zero counts and latency and token numbers are in coded_project/real_test_cases/study2/analysis_2026-11-02.json (I parsed it; cells "n_nonzero", "latency_s", "prompt_tokens").

S16 table (fraction of requirements citing a fact-sheet identifier; mean over 3 runs, then 5 stories). Columns A / B / C / D, then C minus B (pp, d_z, p, non-zero n), then B minus A:

| Cell | A | B | C | D | C minus B | B minus A |
|---|---|---|---|---|---|---|
| mastodon, qwen3.8:27b | 0.00 | 0.30 | 0.40 | 0.30 | +10 pp, d_z +0.58, p 0.44, n 5 | +30 pp, d_z +1.05, p 0.0625, n 5 |
| mastodon, gemma4:26b | 0.00 | 0.46 | 0.43 | 0.32 | -4 pp, d_z -0.30, p 1.00, n 5 | +46 pp, d_z +1.58, p 0.0625, n 5 |
| keycloak, qwen3.8:27b | 0.07 | 0.56 | 0.71 | n/a | +15 pp, d_z +0.98, p 0.125, n 4 | +49 pp, d_z +1.68, p 0.0625, n 5 |
| keycloak, gemma4:26b | 0.03 | 0.56 | 0.63 | n/a | +6 pp, d_z +0.38, p 0.44, n 5 | +54 pp, d_z +1.75, p 0.0625, n 5 |
| bitwarden, qwen3.8:27b | 0.10 | 0.61 | 0.67 | 0.85 | +6 pp, d_z +0.31, p 0.63, n 5 | +51 pp, d_z +1.60, p 0.0625, n 5 |
| bitwarden, gemma4:26b | 0.04 | 0.51 | 0.67 | 0.94 | +16 pp, d_z +0.62, p 0.25, n 5 | +47 pp, d_z +1.81, p 0.0625, n 5 |

Headline values (the template asks for ranges, never pooled means): C minus B ranges from -4 to +16 pp, positive in 5 of 6 cells, no cell significant, added benefit "not detected at n = 5". B minus A ranges from +30 to +54 pp, positive in 6 of 6.

D minus B line (four cells, no Keycloak): -14 pp (mastodon gemma4), 0 (mastodon qwen3.8), +44 pp (bitwarden gemma4), +24 pp (bitwarden qwen3.8). Final-call prompt tokens, B to D: 6.2K to 57.9K, 5.9K to 55.2K, 6.6K to 28.4K, 6.4K to 27.5K, which is 4.3 to 9.3 times. Seconds per story, B to D: 21.0 to 60.6, 53.7 to 93.9, 23.9 to 39.1, 58.5 to 78.9, which is 1.35 to 2.9 times.

Diagnostics row: unsupported identifiers (mean distinct per story, notebook lines 1480 to 1485): B 0 to 0.20, C 0 to 0.27, D 0 in all four cells. Errored records 0. Successful runs 330 of 330. Say these are fact-sheet identifiers absent from the supplied context, not a hallucination rate.

S18: EE3 line becomes "Study 2 primary C minus B: -4 to +16 pp, not detected at n = 5. Secondary B minus A: +30 to +54 pp, 6 of 6 cells." EE2 stays "pending" until the human review is labelled.

S15 and S16 aside: add one clause that the A arm cites 0.00 to 0.10 identifiers, with the highest unsupported (memorised) count 0.47 per story for Keycloak with qwen3.8 (notebook line 1513 to 1514). That is the contamination signal and it answers Q9.

S17 and S10: nothing can be filled until the 60 items are labelled. Nothing exists in the label files today.

Word budget. Completed S16 is 144 words and S17 completed 100. Total 2,527 words, 19:26, over the 2,450 ceiling and too close to the 20:00 limit. Cut about 100 words: S16 completed script to about 100 words (about -44), S11 185 to about 165, S10 170 to about 150, S15 162 to about 145. Also Q&A heading: "Twenty questions" should read "Twenty-two".

## 5. Ordered work to finish the deck

Hours for the author are focused hours. "AI" hours are drafting and checking time of the assistant, run unattended where possible. The defence date is unknown, so every step is written to work on any date.

1. AUTHOR, 2.0 h (gate for everything else): review the 10 new Keycloak and Bitwarden stories and fact sheets against the docs, then set status to "FROZEN <date>" in coded_project/real_test_cases/study2/keycloak/stories.json and bitwarden/stories.json (line 5 of each). If a story or fact sheet changes, that story's cells must be re-run (one story, 2 models, 4 arms, 3 runs is about 24 generations, about 25 minutes). If the review is skipped, the slides must keep "Keycloak, Bitwarden pending my review" and say the cells ran on draft stories.
2. AI, 2.0 h: fill S16 from the values in section 4. Edit presentation/deck/project/slides/study2-results.html (81 fields, headline, D minus B line, diagnostics, chip "Pending" to "Completed" using the DEVIATION chip style). Switch the aside to the completed script. Mirror every change in presentation/script_final.md (rule R22) and the revision log. Cut the spoken text to the budget (section 4, last paragraph).
3. AI, 1.5 h: fix the stale statements in section 3 (S15 aside, B9, B10, Q14, Q15, Q16, Q&A heading). Add to B9: deviation (c) the pooled exploratory analysis; the 1 JSON failure retried; the failed half of the D prediction; a four-row D minus B table if it fits (chair D08). Fill Q16's "[__]" with the D minus B facts above. Remove the em-dashes in any line you touch.
4. AI, 1.0 h: update S18 (EE3 line), S19 (pilot row: "arm C re-test: not detected at n = 5"; keep expert validation NOT DELIVERED), S20 (add "Study 2: documentation raised citation in 6 of 6 cells; extraction added no detectable benefit"). Check the S20 closing line still holds.
5. AUTHOR, 1.0 h: decide and record the Before-the-defence items that only you can settle: title and threat-modelling handling (item 13, and B7's two options; do not offer a demo that does not exist), ground-truth author of the 40 May stories, selection criteria for the five projects and four models (Q22), two or three closest prior works (Q21), AI-use declaration rule, deadline or extension status, whether to run the renamed-identifier control, defence date. Give the answers to the AI in one message so it can update the cover, Q19 to Q22, B7, B10 and S20 together.
6. AUTHOR (3.0 h) plus second reviewer (3.0 h, not counted as author hours): label the 60 items in review_sheet.md into labels_george.csv and labels_colleague.csv (columns item,label,note; labels S, G, U). Do not open review_key.json until both files are complete. Do it before reading any arm summary again, so the blinding holds. If no colleague is named, label alone and state the single-reviewer limit on S17 (the slide has the CAVEAT variant ready).
7. MACHINE plus AI, 1.0 h: after the labels exist, join them with review_key.json (the AI does this; the author does not need to see arms until the join) and compute per-arm rates and kappa. Fill S17 bars, S10's field, S18 EE2, B5, B9. Add the rule: "supported and correct" rates reported per project, D only on the two projects that have it.
8. MACHINE, optional (COULD), about 0.7 h: renamed-identifier control (about 40 generations, notebook plan; Study 2 ran about 330 generations in 4 h 25 m, so about 40 minutes). Run it alone; never run two experiment scripts at once because each wipes data/vectordb. If it is not run, keep "a renamed-identifier control" under Next on S20 (script_final.md line 59) and Q9's "not run" wording.
9. AI, 0.5 h machine: re-render all 30 slides with `python3 presentation/deck/render.py presentation/deck/project/slides presentation/deck/render` (needs network for Google Fonts; do it from a terminal where writing into the workspace is allowed). All 30 PNGs are stale. Read presentation/deck/render/report.json and fix every issue (below-safe-area, font under 24 px, overlaps). Then view the PNGs for S15, S16, S17, S18, B9, B10.
10. AI, 0.5 h: republish the private artifact (https://claude.ai/artifact/M1NRiPjmfgFnPfuKhGnbis) with root presentation/deck and file project/deck.json; update the Docs rehearsal doc (escape "[__]" as "[\_\_]" if any remain). Export PDF and PPTX from the published deck (the Slides artifact type can export both). Also make an offline PDF with headless Chrome from the rendered pages, because the slides load Google Fonts and the room may have no network.
11. AUTHOR, 0.5 h: open the exported PDF and the PPTX on the machine you will present from, with Wi-Fi off. Check fonts, Greek title, the dark slide 7 fade, and that speaker notes (the asides) are present. Copy the PDF to a USB stick and to a second cloud location.
12. AUTHOR, 4.5 h: three timed full rehearsals of the 20-minute talk with a stopwatch (3 x 20 min = 1 h, plus 1 h reading the script aloud first, plus 2.5 h of fixes). Targets: S04 by 2:15, S10 by 7:45, S15 by 12:25, S19 by 17:00, end by 18:50. Rehearse the S06 to S07 two-second silence. Use the compression valves in script_final.md line 20 if late.
13. AUTHOR, 3.0 h: Q&A drill. Answer the 20 questions in section 7 out loud, 90 seconds each, with the backup slide open. Write the one sentence about what the supervisor knew and when (script_final.md line 40: "Prepared, not scripted"; it is not written yet). Ask the AI to play examiner for the six questions marked NO GOOD ANSWER YET.
14. AI, 0.3 h plus AUTHOR 0.2 h: back up. presentation/deck is untracked and the root repo has no remote. Commit presentation/ to the root repo and copy the whole presentation folder to a second disk and to cloud storage. Commit only on the author's say.

Totals. Author: about 18 h (2.0 + 1.0 + 3.0 + 0.5 + 4.5 + 3.0 + 0.2 + 2 for checking the AI edits and the fills in steps 2 to 4 and 7). Second reviewer: 3 h. AI drafting and checking: about 8.5 h. Machine runs: about 1.5 h unattended. A demo recording, if wanted (user asked for "demos"): see risk 7; 1.5 h more for the author and 0.5 h for the AI.

## 6. Speaker notes and demo

- Speaker notes already exist: each slide's `<aside>` holds the spoken script and was checked identical to the script (script_final.md line 910 "Final checker log"). After editing, re-check identity (rule R22).
- No demo exists. The B7 demo slot is only to be restored if a demonstration is run (script_final.md line 61). A safe demo is a pre-recorded 90 second screen capture of one Mastodon probe story (for example MT-ADV-001, the CAS single sign-on story) run with arm A and arm B (about 21 to 54 s per generation, analysis file), shown on S14 or as a backup. Do not run it live. Record only after the Ollama models load (they are installed: qwen3.8:27b, gemma4:26b). Never run it while another experiment runs.

## 7. The 20 hardest questions, short answers, and evidence

Marker: OK = a good answer exists. THIN = answer exists but has a gap. NO GOOD ANSWER YET = needs author work first.

1. **Your title promises threat modelling. Where is it?** THIN.
   Answer: Not delivered. The schema field `threat_mappings` exists, but no prompt requests it. The ledger and B7 say so. I will ask whether the title can be amended; if not, the abstract states the scope-out.
   Evidence: script_final.md line 546 (Q1), B7 line 436; presentation/deck/project/slides/b7-threat.html; ledger.html. Gap: the title decision is not made and the department was not asked (checklist item 13, line 61).

2. **Every RAG number before 19 May was empty. Why trust anything after?** OK.
   Answer: One threshold, 0.7, rejected every passage. Fix is one line plus seven tests. Eight of eight Keycloak retrievals now return real passages (cosine 0.48 to 0.62). Every run now archives its retrieval payload.
   Evidence: script_final.md line 549 (Q2); HANDOFF.md line 317 (0.4, "DO NOT raise back to 0.7"); coded_project/secreqgen/docs/RAG_RETRIEVAL_AUDIT_2026-05-19.md.

3. **You lowered the threshold after seeing data. Was 0.4 tuned?** OK.
   Answer: Yes, set from observed top hits (0.586, 0.489, 0.451). No held-out set. It is a gate, not an outcome.
   Evidence: script_final.md line 552 (Q3); HANDOFF.md lines 317 and 362.

4. **Zero of twenty per story, eight of twenty per run: are eight stories enough? Multiple comparisons?** OK.
   Answer: Per-story is primary: 0 of 20. Per-run treats repeats at temperature 0.1 as cases, so it is a sensitivity check; 3 survive Bonferroni at 0.0025.
   Evidence: script_final.md line 556 (Q4); chair_rulings.md line 14 (R4); notebook line 851.

5. **Your May arms differed in instructions and examples too. Is F1 confounded?** OK.
   Answer: Yes, disclosed on 2 Nov by diffing templates. The documented arm had an instruction block and three worked examples, one verbatim from Bitwarden ground truth. F1 is secondary. The probe counts are untouched: none of the 19 strings is in the shared templates.
   Evidence: chair_rulings.md lines 5 to 9 (R1); script_final.md line 559 (Q5).

6. **In Study 2 no single cell is significant, even B minus A. What did you show?** OK, but say it first. NEW question, not in the script.
   Answer: With five stories per cell the smallest possible p is 0.0625. So I read direction and size: B minus A is positive in 6 of 6 cells and 30 of 30 model-story pairs, d_z 1.05 to 1.81. A pooled analysis (p 0.0001 and 0.0006) was added after reading and is exploratory only.
   Evidence: notebook lines 1487 to 1506 and 1508 to 1514; analysis_2026-11-02.json.

7. **Is extract-then-cite (C minus B) useless? Your May pilot said it helped.** OK.
   Answer: The May lift came from leaked prompts and a drifted baseline (withdrawn). In the clean test C minus B ranges from -4 to +16 pp, positive in 5 of 6 cells, none significant (pooled exploratory p 0.32 and 0.056). So: no added benefit detected at n = 5, not "equivalent".
   Evidence: notebook lines 1518 to 1521; script_final.md lines 586 (Q13) and 589 (Q14).

8. **Why retrieve at all? Whole-corpus prompting beat your RAG on Bitwarden.** THIN (uncomfortable). NEW framing.
   Answer: On Bitwarden (about 22 to 28K tokens) arm D cites 24 to 44 pp more documented identifiers than B, at 4.3 times the tokens and 1.35 to 1.64 times the seconds. On Mastodon (about 55K tokens) D is equal or worse (-14 and 0 pp). So retrieval is not shown to be better where the corpus fits in context. The design says D does not isolate retrieval alone (no code evidence; larger window). Claim made: documentation access matters, not that retrieval beats pasting. My pre-written prediction (D similar to B) failed on Bitwarden.
   Evidence: notebook lines 1522 to 1527; analysis file (latency_s, prompt_tokens); script_final.md line 595 (Q16) still has "[__]". The thesis title says RAG; the author should decide how to frame this.

9. **You ran Keycloak and Bitwarden before freezing the stories. Isn't that a breach of your own rule?** NO GOOD ANSWER YET.
   Answer when ready: Disclosed as deviation (b); Mastodon stories were frozen with matching hashes before launch; the review is now done on [date]; changed stories were re-run. Today the review has not been done.
   Evidence: notebook line 1530 (deviations); stories.json line 5 of both files; script_final.md line 592 (Q15), checklist item 3 (line 51).

10. **Identifier use is not correctness. Where is the evidence that the requirements are right?** NO GOOD ANSWER YET.
   Answer when ready: The blinded human review of 60 items, rates per arm and kappa. Today both label files are empty, so ΕΕ2 is "pending" and only the identifier result is claimed.
   Evidence: study2/review/labels_george.csv and labels_colleague.csv (0 labels); script_final.md lines 238 to 251 (S17); notebook line 1538.

11. **Your judge is an 8B model and your "manual read" was an AI. Any human validation?** THIN.
   Answer: Before Study 2, none. The judge scored 92.2 to 100 percent for both arms (a ceiling, uncalibrated). The AI read got RFC 9106 wrong, so it is labelled CAVEAT. The human review is the first human check, if completed.
   Evidence: script_final.md line 565 (Q7); chair_rulings.md lines 11 to 13 (R3); B5. Gap: the kappa worksheet for the retrieval judge was never labelled (script line 565).

12. **These models have read these projects' documentation. Isn't your baseline already RAG?** THIN.
   Answer: Plausible for generic mechanisms, not established. In Study 2 arm A cites 0.00 to 0.10 documented identifiers, highest unsupported count 0.47 per story (Keycloak, qwen3.8): small but real contamination. A renamed-identifier control would test this and was not run.
   Evidence: notebook lines 1508 to 1514; script_final.md lines 571 to 574 (Q9). Gap: control not run (checklist item 10).

13. **A silent failure gave you two weeks of p below 0.01. How many more are there? Why 1,278 and not 1,280?** OK.
   Answer: I cannot claim none. Five episodes, each found by reading raw payloads. 1,280 story-runs; 1,278 logged a retrieval, all the fallback; two missing are gemma4 JSON-parse failures (Mastodon, MT-US-001, runs 4 and 6).
   Evidence: script_final.md line 582 (Q12); presentation/council/recount-1278.md; chair_rulings.md line 38 (R20).

14. **Is the 0.85 match threshold and the partial-match rule sound? Why no sensitivity run?** THIN.
   Answer: Greedy one-to-one matching; PARTIAL (0.70 to 0.85) earns no true positive but consumes the reference item. The audit suggested a sweep near 0.75. Not run because 0.85 and 0.70 were locked. F1 is secondary for this reason.
   Evidence: script_final.md line 575 (Q10); chair_rulings.md line 10 (R2, PKCE pair 0.806).

15. **Your frozen retriever keeps a component your own ablation showed harmful.** THIN.
   Answer: Yes. Removing keyword expansion raised top-1 hits from 7 to 14 of 40; BM25 with fusion scored 15 of 40. I froze one contract for May, the probe and Study 2. Effect unknown; BM25 without expansion is "next".
   Evidence: script_final.md line 598 (Q17); notebook lines 209 to 230. The ablation is single-run and pre-enrichment.

16. **Stories were drafted from the corpora they test, by an AI, and the projects are popular. How general is this?** THIN.
   Answer: It is a selected regime (docs-dependent stories); base rate in real backlogs unknown. Three projects, two models, five stories per cell, fact sheets written before generation, prompt subtraction. Limits are on S20 (construct, internal, external, conclusion).
   Evidence: script_final.md line 568 (Q8); close.html; notebook line 1387.

17. **How much did you do and how much did the AI do? Who wrote the 40 ground-truth sets? What does the university's AI rule say?** NO GOOD ANSWER YET for two parts.
   Answer: Two lists in Q19 and B10. Missing: who authored the 40 May stories and ground truth, and the department's AI-use declaration.
   Evidence: script_final.md line 604 (Q19) and checklist items 5 and 8 (lines 53 and 56).

18. **How does this relate to prior work?** NO GOOD ANSWER YET.
   Answer when ready: an evaluation study of when project documentation helps, not a new technique; names the two or three closest works. No work is named in the deck, and no thesis chapter text exists.
   Evidence: script_final.md line 611 (Q21), checklist item 7 (line 54); chair decisions row A09 (council/final-chair-decisions.md).

19. **Where are the hallucination rate, the expert validators and the June deadline? What did your supervisor know?** NO GOOD ANSWER YET for two parts.
   Answer: Not delivered as registered; the ledger says so. Deadline or extension status is not established by the record. The supervisor sentence is "prepared, not scripted" and is not written.
   Evidence: script_final.md line 608 (Q20); script_final.md line 40; checklist item 9 (line 57).

20. **Does an ASVS tag mean compliance? Your proposal cites v5, the schema emits v4.** OK.
   Answer: No. A label is a topical mapping from the v4 chapters V1 to V14, not a compliance verdict. The ledger says "category labels, not a validated v5 assessment".
   Evidence: script_final.md line 601 (Q18); B7 line 436.

## 8. What the author must rehearse (learning items)

- The 20-minute structure: I The question (S01 to S05), II The audit (S06 to S09), III What documentation changes (S10 to S14), IV The controlled test (S15 to S17), V Accounting (S18 to S20). Clock checkpoints: S04 2:15, S10 7:45, S15 12:25, S19 17:00, end by 18:50 (script_final.md lines 11 to 13).
- The three takeaways (script_final.md lines 7 to 9): two regimes, not "RAG wins"; repeatable is not valid; measure the claim, not a proxy.
- The audit story as the centre: S06 shows the table as it looked on the morning of 19 May; S07 is two seconds of silence, then "41 characters, 1,278 of 1,278". Do not read the sixteen-digit similarity aloud.
- The two thresholds: retrieval cosine 0.7 to 0.4, versus F1 match 0.85 and partial 0.70.
- The honest limits in own words: F1 is a thresholded semantic-match score; judges are not human-calibrated; stories were drafted from the corpora; five stories per cell means p cannot go below 0.0625; the pooled analysis is exploratory; arm C extractor is the other model.
- Authorship wording: "I" only for decisions (raw-output request, retractions, threshold fix, model roles, corpus-equity call, study design, reviews); "with my AI research assistant" for the rest (chair_rulings.md line 16, R6).
- Banned phrases: "zero-shot" for the baseline, "unaided", "differ only in the documentation", "promoted", "null" for F1, "equivalent". Use "not detected at n = 5".

## 9. Risks (what an examiner can attack)

1. The deck says Study 2 is "pending" although it ran on 2 Nov. A committee member who sees the notebook will ask why the results are missing. Fix by tasks 2 to 4.
2. The human review is empty. Without it ΕΕ2 stays unanswered, and "identifier use is not correctness" remains the main limit. The deck has pending and single-reviewer fallbacks; use them honestly.
3. The Keycloak and Bitwarden stories ran while DRAFT and were AI-drafted; 10 of 15 stories are not human-reviewed. If review changes a story, cells must be re-run.
4. No cell in Study 2 can be significant at n = 5. A critic will read "6 of 6 positive" as weak. The 30 of 30 pairs and d_z range help; the pooled p is post hoc.
5. Arm D beat B on Bitwarden, against the thesis's RAG framing, and the pre-written D prediction failed. Prepare to say it plainly.
6. The threat-modelling promise in the registered title is unsettled; offering a demo that does not exist would look like negotiation (examiner note, council/final-fable-examiner.md line 56).
7. A live demo is a risk (model loading, vector store). Use a recording.
8. Spoken length: completed S16 and S17 push the talk to 19:26 of a 20:00 limit. Cut about 100 words or the talk will overrun.
9. Single copy: presentation/deck is untracked and the root repo has no remote.
10. Fonts load from Google Fonts. Without network the room may show fallback fonts. Use the PDF.
11. The notebook sentence "latency only 1.3 to 2 times" and the line "The model already knows" (notebook line 933, pre-R3 wording) are wrong or stale; do not quote them.
12. The defence date is unknown, so the cover shows "[defence date]" and the "by the defence" gating cannot be evaluated.

## 10. Open questions for the author

1. What is the defence date, and is there a deadline or extension?
2. Will you review and freeze the 10 Keycloak and Bitwarden stories, and when?
3. Who is the second reviewer, and when can he or she start?
4. Do you want to amend the title, or state the scope-out?
5. Who wrote the ground truth for the 40 May stories?
6. Do you want a recorded demo, and of which story?
