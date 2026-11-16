# Statistics and evaluation method: study guide (read-only pass, 14 Nov 2026)

Paths: NB = /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/secreqgen/docs/RAG_ABLATION_LAB_NOTEBOOK.md
SRC = /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/secreqgen/src/secreqgen/evaluation/
SCR = /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/secreqgen/scripts/
CORR = /Users/georgeg/Documents/Uni Docs/Thesis/podcast-so-far/corrections.md
RULE = /Users/georgeg/Documents/Uni Docs/Thesis/presentation/chair_rulings.md
Python for all re-computation: SCR/../.venv/bin/python (scipy 1.16.3). System python3 has no scipy.

## 0. What I re-computed myself (evidence)

1. Ran `PYTHONPATH=src .venv/bin/python scripts/analyze_study2.py` (read-only, no --json). All 18 per-cell contrasts (C-B, B-A, D-B) match NB section 15 (lines 1485 to 1495 area), for example Mastodon gemma4 C-B d_z -0.30 p 1.000, Bitwarden qwen3.8 D-B d_z +0.86 p 0.062. MATCH.
2. Pooled exploratory contrasts (my own script over study2/analysis_2026-11-02.json, per-story values, scipy Wilcoxon). gemma4 B-A: n 15, d_z 1.83, p 0.00006 (15+/0-). qwen3.8 B-A: d_z 1.48, p 0.00065. qwen3.8 C-B: d_z 0.63, p 0.0555 (11+/3-/1=). gemma4 C-B p 0.320. D-B p 0.275 and 0.123. All match NB section 15 (NB prints 0.0001 for 0.00006, which is rounding). MATCH.
3. Cross-family F1 (20 cells): I read every multi_run_report.json under real_test_cases/<project>/results_compare_runs_winning_*_n10 and counted. Per-story Wilcoxon p<0.05: 0 of 20 (smallest p 0.25). Per-run p<0.05: 8 of 20. Per-run p<=0.0025 (Bonferroni, 20 tests): 3 of 20 (Bitwarden qwen3, GitLab gemma4, Mattermost qwen3; all p=0.0020). This matches CORR line 22 and RULE item 4. It CONTRADICTS NB section 9 text "per-story reaches p<0.05 in only 1 of 20" (NB line 721 area).
4. The NB section 9 table (NB 698 to 864) has stale Bitwarden rows. Example: Bitwarden gemma4 table says per-run d_z -0.638, p 0.08; the JSON says d_z -1.055, p 0.0098. Bitwarden qwen3 table says F1 0.115 to 0.018, per-run d_z -3.856; JSON says 0.101 to 0.027, d_z -2.359, p 0.0020. Bitwarden qwen3.6 table says null d_z -0.216; JSON says d_z +0.479, p 0.125. Use the JSONs, not the table.
5. Called MetricsCalculator.calculate on a toy case (4 ground-truth items; 1 match, 2 partial, 2 no-match): TP 1, FP 2, FN 1, precision 0.333, recall 0.5, F1 0.4. A strict reading (partial = miss) would give precision 0.2, recall 0.25. So partial matches are removed from both denominators. See concept 7.
6. Small-n arithmetic (scipy and plain python): smallest two-sided exact Wilcoxon p is 2/2^n. n=4 0.125; n=5 0.0625; n=8 0.0078; n=10 0.00195; n=15 0.000061.
7. Running analyze_study2.py with system python3 (no scipy) silently switches to an exact sign test (SCR analyze_study2.py lines 82 to 103). Example: Mastodon qwen3.8 C-B p 0.375 (sign) against 0.438 (Wilcoxon). Always use .venv/bin/python.

## 1. Concept guide (16 concepts)

Order is by teaching sequence. Group A = tests and effect sizes (1 to 6). Group B = F1 layer (7, 8, 15). Group C = citation outcome, judge, humans (9 to 14, 16).

### Concept 1. The paired design
Plain explanation. Each user story is run in two conditions, for example without documents (A) and with RAG (B). We compare the two scores for the same story, so the unit is the difference. Pairing removes the story effect: an easy story is easy in both arms. It also lets small samples work, because we test only the differences. In this thesis one pair is one story. The pair value is the mean over the repeat runs of that story.
Where. SRC multi_run.py:312 per_story_paired_values (mean over runs per story, aligned by story id). SCR analyze_study2.py:161 to 176 (cell mean over runs) and :195 to 199 (diff per story).
Numbers. F1 matrix: 8 stories per project, so 8 pairs per cell. Study 2: 5 stories per project, so 5 pairs per cell (15 pooled).
Examiner question. Why did you use a paired test and not compare two group means?
Model answer. The same stories appear in both arms, so the two samples are not independent. A paired test uses the difference per story and removes story difficulty from the noise. An unpaired test would waste that information and lose power.

### Concept 2. Wilcoxon signed-rank test
Plain explanation. Take the paired differences. Drop zeros. Rank the absolute sizes from smallest to largest. Add up the ranks of the positive differences (W+) and of the negative ones (W-). The test statistic is the smaller sum. If the arms were equal, the signs would be random, so a very small sum is rare. It makes no normal-curve assumption, which suits F1 values that sit near zero. It uses sizes only through ranks, so one wild story cannot dominate.
Where. SRC multi_run.py:150 paired_test_with_sensitivity (primary Wilcoxon, t-test as sensitivity, Shapiro-Wilk on differences). SCR analyze_study2.py:74 to 103 (zeros dropped before the test, line 85).
Numbers. Cross-family per-story: 0 of 20 cells at p<0.05. Study 2 C-B primary: p from 0.125 to 1.00 in six cells.
Examiner question. Why Wilcoxon and not a t-test?
Model answer. The scores are bounded, skewed and based on few stories, so I did not want to assume a normal shape. Wilcoxon was fixed as primary in advance and the t-test is only a check. I did not switch tests after seeing results.

### Concept 3. The smallest possible p-value with n pairs
Plain explanation. With n non-zero pairs there are 2^n equally likely sign patterns under "no effect". The most extreme result is all pairs positive (or all negative). Two-sided, that gives p = 2 / 2^n. So n=5 gives 0.0625, n=8 gives 0.0078, n=10 gives 0.00195. With n=5 no result can ever reach p<0.05, however large the effect. A p of 0.0625 at n=5 means "all five stories went the same way". It does not mean "almost significant".
Where. NB:1485 area note "p = 0.062 is the smallest value attainable at n = 5". NB section 9 text on 8 stories "p~0.008". NB section 11 table (qwen3 p_run 0.0625, N=5 runs). My check: section 0 item 6.
Numbers. Study 2 B-A: 6 of 6 cells at 0.0625, the floor. D-B Bitwarden both models 0.0625 (floor). Cross-family per-run p 0.0020 means 10 of 10 runs agreed.
Examiner question. Your B-A p-values are all 0.062. Is the effect not significant?
Model answer. With five stories the smallest possible p-value is 0.0625, so no cell can pass 0.05 by design. Every story in every cell moved the same way, which is the strongest result n=5 can give. I report the effect size and the sign count, and I pool the 15 stories as an exploratory check.

### Concept 4. Cohen's d_z
Plain explanation. d_z is the mean of the paired differences divided by the standard deviation of the differences. It says how many "difference standard deviations" the average shift is. It is not the same as d between two groups. Rough labels: 0.2 small, 0.5 medium, 0.8 large. It is large when the shift is consistent, even if the shift is small in raw units. With n=5 it is very noisy.
Where. SRC multi_run.py:113 cohens_d_z_paired; label function :96 area (_interpret_d_z; extra "negligible" below 0.2). SCR analyze_study2.py:79 (same formula, includes zero differences).
Numbers. Study 2 B-A d_z 1.05 to 1.81 (all six cells). C-B d_z -0.30 to +0.98. Pooled gemma4 B-A d_z 1.83.
Hand check. Differences 0.10, -0.04, 0.20, 0.06, 0.15: mean 0.094, sd 0.0915, d_z 1.03.
Examiner question. Is d_z of 1.8 plausible, and what does it mean?
Model answer. It means the average gain is 1.8 times the spread of the story-to-story gains, so almost every story gained about the same amount. It is large because the gains are consistent, and because the no-documents arm sits near zero. With five stories the estimate is noisy, so I do not quote it alone.

### Concept 5. Story units against run units, and pseudo-replication
Plain explanation. A "run" repeats the same stories with the same model and settings. At temperature 0.1 the repeats are almost the same text. So 10 runs are not 10 independent cases. Treating each run as a case (per-run test) makes the sample look larger than it is. That is pseudo-replication. The story is the independent unit, because it is a different input. Our primary test therefore has n = number of stories, not number of runs.
Where. SRC multi_run.py:422 _per_run_paired_values and :486 (per-run F1 test, "sensitivity axis"); :312 per-story (primary). RULE item 4. CORR line 22.
Numbers. 20 cells. Per-story (n=8): 0 significant. Per-run (n=10): 8 significant unadjusted, 3 after Bonferroni. Study 2 avoids the problem by averaging the 3 runs first (SCR analyze_study2.py:161 to 176).
Examiner question. Your per-run test found 8 significant cells. Why do you not lead with it?
Model answer. The ten runs are near-copies at low temperature, so they are not independent cases and the p-values are too small. The per-story test uses the eight different stories, which are the real independent units, and it found nothing. Switching to the per-run test after the per-story test came out null would be choosing the outcome after seeing it.

### Concept 6. Bonferroni correction
Plain explanation. If you run many tests, some pass by luck. At 0.05, one in twenty null tests passes. Bonferroni divides the threshold by the number of tests: 0.05 / 20 = 0.0025. It is simple and strict. It also shows a floor problem: with 8 stories the smallest per-story p is 0.0078, above 0.0025, so no per-story cell could ever pass.
Where. RULE items 4 and 16 (deck marker "o"). CORR line 22. NB section 14 (NB 1380 to 1457) says no adjustment for Study 2 because three contrasts are named in advance.
Numbers. Per-run: 8 cells under 0.05, 3 under 0.0025 (all p=0.0020, ten of ten runs agree). Study 2 pooled: 0.00006 and 0.00065 survive even a 18-test correction (0.0028). C-B qwen3.8 pooled 0.0555 does not.
Examiner question. Why no correction in Study 2?
Model answer. The pre-registration named three contrasts per cell in advance and reported them per project, with no pooling in the primary analysis. In the 20-cell F1 matrix I did correct, for 20 tests. I also say plainly that the pooled test was added after I saw the per-cell results, so it is exploratory.

### Concept 7. Precision, recall, F1 with semantic matching (0.85 and 0.70)
Plain explanation. Each generated requirement is turned into an embedding (all-mpnet-base-v2) from "title. description". It is compared by cosine with each ground-truth item. Greedy rule: in generated order, pair with the best unused ground-truth item. Score >= 0.85 is a match (true positive). 0.70 to 0.85 is partial. Below 0.70 is no match (false positive). Precision = TP/(TP+FP). Recall = TP/(TP+FN). F1 is the harmonic mean. Two quirks: partial matches use up a ground-truth item but count in neither TP nor FP nor FN, so they shrink both denominators and lift P and R (my toy check: recall 0.5, not 0.25). And greedy matching depends on the order the model wrote the requirements.
Where. SRC semantic_matcher.py:188 to 195 (classify), :251 to 297 (greedy), :301 to 306 (text = title + description). SRC metrics.py:176 to 210 (counts), :206 to 207 (precision, recall, F1), :200 FN excludes partial.
Numbers. Cross-family F1 means sit between 0.000 and 0.156. CORR line 40: "hallucination rate" is the share of generated requirements with best similarity below 0.70.
Examiner question. How is a generated requirement counted as correct?
Model answer. It is correct if its embedding is at least 0.85 cosine-similar to one unused ground-truth item. Between 0.70 and 0.85 it is a partial match, which is not a hit but is also not counted as an error. I treat F1 as a measure of wording similarity to a small answer key, not as correctness.

### Concept 8. Why F1 against 3 to 4 ground-truth items measures phrasing
Plain explanation. Each story has 3 or 4 answer items. Recall can only take the values 0, 0.25, 0.5, 0.75, 1 (with 4 items). A model writes 4 to 6 requirements. One lucky wording match moves F1 a lot, and a correct requirement phrased differently scores zero. The key lists only some valid requirements, so a correct extra requirement counts as a false positive. The matcher also compares sentence meaning at the topic level, so a general "use Argon2id" and a specific "set memory to 19 MiB" may score alike or not, depending on wording. This is why F1 is secondary.
Where. SRC metrics.py:160 to 210. NB section 9 (NB 698 to 864), text on "low dynamic range regime where small phrasing-style mismatches dominate". RULE item 1 (template and worked-example confound; one example matches Bitwarden ground truth word for word).
Numbers. Toy: 1 match out of 5 generated vs 3 key items gives P 0.20, R 0.33, F1 0.25. One more match gives 0.40. Cross-family baseline F1 range 0.000 to 0.156; Bitwarden qwen3 F1 0.101 to 0.027 per the JSON.
Examiner question. Why is a low F1 not a bad result?
Model answer. The answer key has three or four items and the match depends on wording, so a good requirement in other words scores zero. F1 mostly measures how close the phrasing is to my key. That is why I added the citation outcome and a human review.

### Concept 9. The LLM judge and why it must be calibrated
Plain explanation. An LLM judge (llama3:8b here) reads a story and a requirement and says relevant, partial or irrelevant. It is fast and it ignores wording. But it is a measuring instrument that nobody has checked against humans. Calibration means comparing its labels with human labels on the same items and reporting agreement (kappa). Without that, "97 percent relevant" can be the judge being generous. A ceiling (both arms near 100 percent) also means the instrument cannot separate arms.
Where. SCR judge_content_quality.py:48 to 63 (prompt), :79 (judge_one), :101 (relevance = relevant + 0.5 partial), :109 to 126 (paired_d_z; the p-value code is dead and returns None), :153 (run_001 only). NB section 4 lines 95 to 117 (judge is for retrieval chunks and later for requirements). NB 1304 to 1379 (the 30-pair kappa worksheet labels story-and-chunk relevance, not requirement quality).
Numbers. Judge scored 92.2 to 100 percent relevant (Codex recount; older docs say 97 to 100) for both arms. Kappa never scored. The judge prompt does not show the retrieved documents, so it cannot judge "supported".
Examiner question. How do you know the judge is right?
Model answer. I do not, and I say so. The judge has not been checked against humans, so I use it only to show that both arms are at ceiling on generic stories. The blinded human review of 60 requirements is the first human check of correctness.

### Concept 10. Cohen's kappa
Plain explanation. Kappa measures agreement between two raters after removing the agreement expected by chance. kappa = (po - pe) / (1 - pe). po is the observed share of matching labels. pe is the chance share, from each rater's label rates. 0 means chance level. About 0.6 is "substantial". It drops when one label dominates, even if raw agreement is high.
Where. SCR score_judge_calibration.py:69 cohens_kappa (works on a confusion matrix; parse_worksheet at :39 reads the retrieval worksheet, so it needs a small adapter for the review CSVs). Review files: study2/review/labels_george.csv and labels_colleague.csv, 60 rows each, label column empty (checked: header "item,label,note").
Numbers. Planned: 60 items, labels S / G / U (NB 1380 to 1457). Worked example: table [[20,5,0],[4,18,3],[1,2,7]] gives n 60, po 0.75, pe 0.375, kappa 0.60. Two-label case [[40,5],[5,10]]: po 0.83, pe 0.625, kappa 0.556.
Examiner question. Why use kappa and not percent agreement?
Model answer. Two raters will agree by chance some of the time, especially if one label is common. Kappa subtracts that chance agreement. With 60 items and three labels I will report kappa with the raw agreement and the label counts.

### Concept 11. Pre-registration
Plain explanation. You write the question, design, outcome and tests before you see results. This stops you picking the test or outcome that looks best. Here it means "written in the lab notebook and committed to git before any full run". It is not a formal external registry. Deviations are logged with a date. The JSON-mode change (no format option) was recorded as an addendum.
Where. NB 1380 to 1457 (section 14). CORR line 42. RULE item 5.
Numbers. Three named contrasts: C-B primary, B-A and D-B secondary. Study 2: 330 generations, N=3. One JSON parse failure, retried once as specified.
Examiner question. Is this a real pre-registration?
Model answer. It is a time-stamped plan in my lab notebook, committed to git before the full run. It is not an external registry, and I call it that. The pooled analysis and the changes after the run are labelled exploratory or as deviations.

### Concept 12. The outcome "fraction of requirements that cite a documented identifier"
Plain explanation. Each story has a fact sheet of identifiers from the docs (config keys, option names). For each requirement: 1 if it cites at least one fact-sheet identifier that is not in the non-documentation part of the prompt (system prompt, template, story, system context), else 0. Average per record, then over runs, then over stories. "Supported" means the cited identifier is in the docs the model was given. "Unsupported" means it is not (invented or memorised). The outcome measures documentation use, not correctness.
Where. SCR analyze_study2.py:47 (case-sensitive substring), :133 (prompt_given), :140 to 147 (attributable, supported, unsupported), :144 (binary per requirement), :161 to 176 (average).
Numbers. Arm A 0.00 to 0.10, arm B 0.30 to 0.61, C 0.40 to 0.71, D 0.30 to 0.94 (NB 1470 area table). Unsupported identifiers in B/C/D: 0 to 0.27 per story.
Examiner question. A cited identifier does not make a requirement correct. What does your outcome show?
Model answer. It shows that the model used project-specific facts that came from the documentation and not from the prompt. It does not show the requirement is correct. Correctness is the job of the human review, which is still open.

### Concept 13. Pooled tests against per-cell tests
Plain explanation. A per-cell test has 5 stories, so its smallest p is 0.0625. Pooling the three projects gives 15 stories per model and a smallest p of 0.00006. The pool has more power, but it assumes the 15 stories are exchangeable, hides project differences, and here was added after seeing the cell results. The two models share the same stories, so their two pooled tests are not independent.
Where. NB 1498 to 1503 (pooled table, "Exploratory, not pre-registered"). Reproduced in section 0 item 2.
Numbers. B-A pooled: gemma4 p 0.00006, qwen3.8 p 0.00065 (15 of 15 stories positive). C-B pooled: p 0.32 and 0.056. D-B pooled (n=10): p 0.28 and 0.12.
Examiner question. Why trust the pooled p-value when per-cell ones are not significant?
Model answer. Per-cell tests cannot reach 0.05 with five stories, so non-significance there is a design limit. The pooled test uses 15 stories and every one moved the same way. I label it exploratory, because I added it after seeing the cells.

### Concept 14. Repeatable against valid
Plain explanation. Repeatable: the same pipeline gives the same numbers again. Valid: the number measures what you claim. The broken retrieval was perfectly repeatable and measured nothing about RAG. A metric can be stable and still measure the wrong thing, like phrasing similarity. Validity needs a check against something independent (humans, a known-answer test, a control).
Where. CORR line 37. NB sections 9 and 10 (NB 698 to 994). Retrieval audit (every retrieval returned the 41-character fallback).
Numbers. 1,280 story-runs expected, 1,278 logged, all fallback. Cross-family per-run verdicts replicated, but F1 validity is open.
Examiner question. Your May results replicated. Why are they not enough?
Model answer. Replication shows the pipeline is stable. It does not show the score measures documentation benefit. The audit proved a fully repeatable pipeline can have a broken input. I now rely on a citation outcome and on human review.

### Concept 15. Two thresholds, hallucination rate, capped improvement
Plain explanation. The retrieval threshold (cosine similarity of query to passage) was 0.7 and is now 0.4. The F1 match threshold (generated to answer key) is 0.85, partial 0.70. They are different knobs in different places. "Hallucination rate" in the code is the share of generated requirements below 0.70 against every key item: disagreement with the key, not invention. The printed percent improvement is capped at +100 when the baseline is zero.
Where. SRC metrics.py:93 to 97 (_percentage_change cap), :210 (hallucination rate). config.py:101 (0.4). CORR lines 39 to 41. RULE item 8.
Numbers. Retrieval 0.7 to 0.4. Real top matches scored about 0.45 to 0.65 (CORR line 8 area). Early "hallucination" 55 to 86 percent.
Examiner question. Your hallucination rate was 70 percent. Did the model invent things?
Model answer. No. The rate counts requirements that do not resemble any item in a small answer key. Many were correct. For invention I use unsupported identifiers, which were 0 to 0.27 per story in the retrieval arms.

### Concept 16. Construct validity and uncertainty at small n
Plain explanation. B minus A is positive partly by design: the fact sheet comes from the docs and the story avoids the identifiers, so arm A cannot easily cite them. The result says models do not know these identifiers and RAG surfaces them. It does not say the requirements are better. Small samples need intervals. A rate of 12 of 16 has a 95 percent Wilson interval of about 51 to 90 percent. Matching is case-sensitive substring, so a short identifier like "strict" can match "restricted".
Where. SCR analyze_study2.py:47 to 48. Identifier lists in study2/*/stories.json (short ids: strict, prf, kcadm, OIDC_). build_study2_review_sheet.py:64 to 100 (stratified sample).
Numbers. Review: 60 items over 11 project-arm strata, about 5 to 6 each, about 16 per arm (D about 11). Wilson interval for 12/16 is 0.51 to 0.90. Keycloak and Bitwarden stories still DRAFT. Mastodon fact sheet was derived partly from the section 11 and 12 vocabulary.
Examiner question. Is B minus A not obvious?
Model answer. Partly yes, and I say that. The new fact is the size and consistency: models without docs cited almost none (0.00 to 0.10), and invented identifiers were rare with docs (0 to 0.27 per story). Whether the requirements are correct is tested by the blinded review.

## 2. Findings (weak, inconsistent or easy to mis-state)

F1. NB section 9 contradicts its own table and the JSONs: "1 of 20" per-story (true value 0); bullets say "3 STRONG +" then list 4 cells, "4 STRONG -" then list 3, "8 reach STRONG" (7 listed; 8 only after the Bitwarden correction); Bitwarden rows stale. Use CORR line 22 and RULE item 4. Status CAVEAT (do not copy NB table).
F2. Per-run tests are pseudo-replicated. Lead with per-story: 0 of 20. Per-run is a sensitivity check: 8 of 20 raw, 3 of 20 after Bonferroni. SAFE if worded this way.
F3. Study 2 cannot reach p<0.05 per cell (floor 0.0625 at n=5). Say "all five stories agree", give d_z and sign counts. Pooled p (0.00006, 0.00065) is exploratory. CAVEAT.
F4. Study 2 numbers re-computed: 18 of 18 contrasts and the pooled table match the notebook. DONE.
F5. analyze_study2.py falls back silently to a sign test without scipy. Different p (0.375 against 0.438). Run with .venv. CAVEAT.
F6. Partial matches leave both denominators, so P and R rise. "Partial scores zero" is imprecise. Greedy matching depends on output order. CAVEAT.
F7. Citation outcome: B-A is partly by construction; substring matching can give false hits ("strict" in "restricted"); Keycloak and Bitwarden are DRAFT; Mastodon identifiers partly came from the pilot vocabulary. CAVEAT.
F8. Human review not done (both label files empty, 60 rows each). Per-arm rates have wide intervals (about 16 items per arm). The sheet shows a "Documentation given to the generator" panel whose content differs by arm type, which may let a reviewer infer the arm class. Consider hiding it for the first pass. NOT_DONE.
F9. Content judge (llama3:8b): run_001 only, ceiling 92.2 to 100 percent, never calibrated, prompt lacks docs, p-value code dead. DO_NOT_CITE as evidence of quality.
F10. Section 11 probe: "unambiguous evidence" over-claims. It used run_001 only (SCR analyze_adversarial_probe.py:55 to 56), N=5 gives the p floor 0.0625, term list is author-chosen, stories were written by the AI assistant from the corpus. The claim "with N=10 it would clear easily" holds only if all 10 runs agree and ignores run dependence. CAVEAT.
F11. Multiplicity: Study 2 says no adjustment (3 named contrasts), but there are 18 cell tests. Only the pooled B-A survives a correction. INFO.
F12. Deck Study 2 values are "[__]" but the analysis exists, so they can be filled now from analysis_2026-11-02.json. NOT_DONE.

## 3. Exercises (do on paper first, then check with python)

E1 Wilcoxon by hand. Differences: +0.10, -0.04, +0.20, +0.06, +0.15. Rank absolute values (0.04=1, 0.06=2, 0.10=3, 0.15=4, 0.20=5). W- = 1, W+ = 14. Exact two-sided p: subsets with sum <=1 are {} and {1}, so 2 of 32 one-sided, 4/32 = 0.125 two-sided. Check: scipy.stats.wilcoxon gives statistic 1.0, p 0.125. Then flip -0.04 to +0.04: p becomes 0.0625.
E2 d_z. From E1: mean 0.094, sample sd 0.0915, d_z 1.03. Then recompute using ddof=0 and see why ddof=1 matters.
E3 Kappa. Table rows rater 1 (S,G,U), columns rater 2: [[20,5,0],[4,18,3],[1,2,7]]. po=45/60=0.75. Row sums 25,25,10; column sums 25,25,10; pe=(625+625+100)/3600=0.375. kappa=0.60. Then try [[40,5],[5,10]].
E4 p floor. Write 2/2^n for n=3..15 and mark which are below 0.05 (n>=6) and below 0.0025 (n>=10).
E5 F1 toy. 4 key items, 5 generated: 1 match, 2 partial, 2 no match. Compute P, R, F1 with partial as miss and with the code's rule. Compare with MetricsCalculator (0.333, 0.5, 0.4).
E6 Wilson interval for 12 of 16 and 8 of 16. Explain why arm comparisons at n about 16 are weak.
E7 Open one raw run JSON and count the 41-character check from CLAUDE.md to confirm retrieval is live in Study 2 frozen retrieval files.

## 4. Study plan (author hours)

Group A (concepts 1 to 6): 3.0 h reading plus E1, E2, E4 (1.0 h). Group B (7, 8, 15): 2.0 h plus E5. Group C (9 to 14, 16): 3.0 h plus E3, E6. Reproduce numbers with the commands in section 0 (0.5 h). Mock examiner drill with the 16 questions (1.5 h). Total about 11 h of focused time.
