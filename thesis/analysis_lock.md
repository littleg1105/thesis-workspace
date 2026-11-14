# Analysis lock

*Fixed on Saturday 14 November 2026, before any results text and any review label.*

## 1. Status

1. Study 2 and the May matrix: this file fixes the reporting method AFTER their results were read, so it is not a pre-registration. For Study 2 (lab notebook section 14) it keeps the registered unit, outcome, aggregation, contrasts and order. It changes how p is computed. It adds sensitivity rows, descriptive tables and labels (sections 5 and 6). Point 4 lists each deviation from section 14.
2. The blinded review, Study 2b and the threat agent mapping step: this file comes BEFORE their data exist.
3. A method that this file does not name is "exploratory", and carries that word each time.
4. Deviations from section 14. The thesis lists each one as a deviation:
   a. p comes from the exact test of section 3, not from the scipy default that `analyze_study2.py` uses.
   b. No `format=json` option was sent (addendum of 3 November, recorded before results).
   c. The Keycloak and Bitwarden stories ran while their status was "DRAFT", not "FROZEN". The author could not check the fact sheets himself: AI models checked them (6.4). The key stays as run. The corrected key is a sensitivity row (6.4), and no story runs again.
   d. The arms differ in more than the project information: arms B, C and D also got instructions to use and cite the documentation. So the treatment is named "documentation with instructions to use and cite it" (11.4).
   e. The pooled tests (5.3) were added after the results were read.
   f. The review sheet does not show "the documentation the model was given". The review has two parts: one human rater and two artificial intelligence (AI) raters label the names of each requirement, and the two AI raters alone label its support. No second human reviewer labels (section 7).
   g. The registered name "unsupported" for names absent from the supplied documentation changes (4.6), so that it is not confused with the review label U.
   h. Study 2b and the threat agent mapping step break the rule "no new inference after Friday 6 Nov 2026". Their notebook sections (16 and 17) say so before the run.
   i. The content-quality judge is not delivered (10.7).

Why: a method chosen after you see the numbers can be the one that gives the best numbers.

## 2. The path of a number

1. Only post-audit data count: values from before 19 May 2026 measure prompt structure, not retrieval-augmented generation (RAG).
2. Precedence: raw records, then the analysis JSON (JavaScript Object Notation) files, then `thesis/numbers/numbers.json`, then a draft. A number reaches the text only as `{{n:KEY}}`, which the build script replaces with the "display" string of that key.
3. Each p-value, interval, d_z and kappa comes from `thesis/numbers/stats.py`. Do not cite the p-values stored in the Study 2 analysis JSON files or in any `multi_run_report.json`.

Why: those files use the defaults of the scipy library. With tied values or zero differences, those defaults silently use a normal approximation.

## 3. One test, effect sizes, rounding

1. Test: the exact two-sided Wilcoxon signed-rank test, `stats.wilcoxon_exact`. It drops zero differences and reduces n. Tied absolute values get their mean rank. Two values closer than 1e-9 count as equal, so a difference below 1e-9 is a zero. The p-value comes from all 2^n sign patterns, never from a normal approximation.
2. The smallest two-sided p is 2 / 2^n, where n is the number of non-zero differences (`n_used`): 0.0625 for 5, 0.0078 for 8, 0.0020 for 10, below 0.0001 for 15. A zero difference makes n smaller and the floor higher. So no single project of Study 2 can pass 0.05.
3. Never write "almost significant", "trend" or "marginal". When p equals `p_min`, write it with its meaning: "p = 0.0625, the smallest value that 5 stories can give". When a zero difference made n smaller, say so: "the smallest value that 4 non-zero differences can give".
4. Effect sizes: the mean paired difference in percentage points (pp: 100 times the difference of two rates); the count of positive, zero and negative differences; Cohen's d_z (`stats.cohen_dz`, zeros included), with the warning "not stable with 5 stories". No bootstrap intervals.
5. Round only in the display string. Rates and differences: pp, one decimal. p: four decimals, "p < 0.0001" below that. d_z and kappa: two decimals. When a function gives no value, write "not defined". When all differences are zero, `stats.wilcoxon_exact` gives p = 1: write "p = 1.0000, all differences are zero".

Why: d_z divides the mean difference by the spread of the differences. With 5 values, one story can change the spread a lot.

## 4. Study 2 outcome, as `scripts/analyze_study2.py` computes it

Run it without `--json`, or with `--json` and a new path. Never write over `analysis_2026-11-02.json` or another existing file. Take the story values from its `per_story` field. The tests and effect sizes come from `stats.py` (2.3).

1. Keep the last line of `records.jsonl` for each (story, arm, run). Leave out error records.
2. Requirement text: `title`, `description`, `rationale`, `implementation_notes`, and each item of `acceptance_criteria` and `source_references`. The field `source_references` counts here, as registered, although the review sheet hides it (section 7).
3. Match: case-sensitive substring of each name in `fact_sheet.identifiers`. The `generic_terms` are not scored.
4. Subtract the identifiers found in `prompt_system` plus `prompt_user_non_doc` (system prompt, template, story, system context). The rest are "attributable".
5. A requirement scores 1 if it cites an attributable name, else 0. Record value: mean over its requirements. A record with no requirement has the value 0. Story value: mean over its successful runs. Cell rate: mean over stories.
6. "Supported": attributable names found in the documentation the model got (B: passages; C: token list plus passages; D: `corpus_D.txt`). The rest, and all of arm A, are "documented names absent from the supplied documentation", never "invented". The unit is the analyzer's: distinct names in one record (`distinct_supported`, `distinct_unsupported`), mean over runs, then mean over stories.
7. Errors, as registered: one retry; a second failure leaves an error record and a reduced number of runs. A story with no successful run in an arm leaves each contrast with that arm, for that model. Tables show for each arm: the number of records, the hard failures (error records after the retry), and the parse retries (for each record, the number of entries in `llm_calls` minus 1).
8. Keycloak arm D: "not run (corpus too large, as registered)".

Why: a name counts only if the prompt did not give it outside the documentation.

## 5. Study 2 contrasts

1. C minus B is primary. B minus A and D minus B are secondary. Each is paired by story within one model, for each project. Models are never pooled.
2. C minus B comes first everywhere. The three registered contrasts get no multiplicity adjustment.
3. Exploratory pooled test: one model, three projects together (15 stories; 10 for D minus B), same test. Report all three contrasts whatever the result, labelled "exploratory, added after the results were read". The two models share the stories, so their pooled tests are not two pieces of evidence.
4. Not used: pools across models, runs as units, names per requirement as an outcome.
5. Prompt tokens and seconds per story go beside D minus B. Corpus size explains no contrast: two corpora cannot show a cause.
6. Requirement counts, prompt and completion tokens, latency and JSON failure counts are descriptive, for each arm (registered secondary diagnostics).

Why: three runs of one story share the story and the passages, so runs as units make p too small (pseudo-replication).

## 6. Study 2 sensitivity rows and descriptive tables

A sensitivity row repeats the three contrasts per cell, in order, with the same test. It never replaces the registered row and gets no pooled test. Each row uses its match rule for all three searches of section 4: the requirement text, the non-documentation prompt and the supplied documentation.

1. V1: section 4 with a case-insensitive match.
2. V2, whole token: where the identifier starts with a character of `[A-Za-z0-9_-]`, no such character may stand just before it. Where it ends with such a character, no such character may stand just after it. One exception: an identifier that ends in `_` (only `OIDC_`) gets no check at its end, so it stays a prefix.
3. V3: V2, with the 35 names in `thesis/numbers/sensitivity_generic_names.json` removed from the identifier lists. An AI auditor wrote the list after the results were known; the thesis prints it and says so.
4. V4, corrected key: section 4 (registered match) with the corrected identifier lists. The corrections come from a cross-check on 14 November 2026: GPT-6 Astra and Gemini 4 Argon checked the 10 Keycloak and Bitwarden stories at the request of the author; then two Claude verifiers and a Claude arbiter checked all 15 stories against the documentation (`study2/story_check/crosscheck_2026-11-14.json`). The author approves the list as a whole. He did not verify its technical content. The key changes are in `study2/story_check/key_changes_v4.json`, committed with its SHA-256 hash (a file fingerprint) before V4 is computed. The codes are the error codes of the story checklist: E1 and E2 remove the named identifier; E3 adds the named generic term to the identifiers; E4 to E6 do not change the key. All 15 stories can change. No correction is undone. No story runs again (a deviation from section 15 (b)). The as-run key stays primary. If the author has not approved the list when the sensitivity rows are computed, V4 is "not delivered".
5. Coverage table (no test): for each project and model, the identifiers found in the arm B passages of their story (registered match), as a count over the 5 stories and as a share of all fact-sheet identifiers of the 5 stories. The same for `corpus_D.txt` where arm D ran. Also the stories with no identifier in their passages.
6. Open screen (an upper bound, no test): the code-like names that `scripts/study2_names.py` (function `extract_names`) finds in the shown text of each requirement (function `requirement_text`, so without `source_references`). A name is "not found" when `ProjectSources.lookup(name, story_id, use_frozen=True)` gives "not found", and the whole name is also not in the non-documentation prompt of its record. That function searches the `*.md` files of the documentation folder, the stored passages of that story (both models), and the tracked files and file names of the source repository. It is case-sensitive and also tries the name without leading dashes. Count distinct "not found" names for each project, model and arm. After the label lock, the author marks each pooled name (arm and model hidden) as invented, generic or real. It is not a hallucination rate. The same module makes the table of names in the review sheet.

Why: a substring match finds `strict` inside `restricted`. The stricter rows show if a result depends on such hits.

## 7. The blinded review (two parts)

1. Sample: 60 requirements, stratified by project and arm, both models. New sheet, seed 20261114, new key. Items are grouped by story, in random order. The fields id, category, priority and `source_references` are hidden, because the form of `source_references` depends on the arm. The review has two parts on the same 60 items.
2. Part 1, the names. Each item has a table of the code-like names in its own text (`study2/review_v2/names_sheet.md`). The builder makes the table from the text of that item, the fact sheet with its corrections, a text search in the documentation folder, the system description and the repository, and a class for each name (name of the product, standard name, not a name). The table shows for each name its kind, if the search found it, and if the story or the system description contains it. It does not show where the search found a name, because some arms received passages of the repository. Labels, after the five steps of the rules: P (one or more names of the product are left, and the search found each of them), N (one or more of the names that are left were not found), G (no name of the product is left). "Not found" means that the local documentation folder and the local repository do not contain the name. It does not prove that the name is invented. Rules: `study2/review_v2/names_rules.md`. Raters: one human rater (the author) and two artificial intelligence (AI) raters, Gemini 4 Argon and GPT.
3. Part 2, the support. Each item of one story shows the same evidence: the story, the fact sheet with the corrections of codes E1 to E4 (6.4), documentation excerpts for the fact-sheet identifiers, a table that says where a text search found each other code-like name, the system description that each generator received, and the source files of the story. Labels: S (supported and correct project-specific constraint), G (generic but correct), U (unsupported or wrong). Rules: `study2/review_v2/labelling_rules.md`. Raters: the two AI raters only. No human rater labels part 2. Three adversarial checks on 14 November 2026 showed that this label needs knowledge of the three products, and the author does not have it.
4. The rules of both parts are fixed before the first label. The human file of part 1 is locked (commit plus SHA-256) before an AI rater runs. Each AI rater runs each part two times, with no file access (plan section 8): run 1 is its label of record, run 2 only gives self-agreement. The model name, the date and the exact instruction text are recorded. All nine label files are locked before the key is opened, one time. No rater joins the main result later. Labels from a later human rater go only into an appendix, as an addendum.
5. A call to an AI rater that returns no answer is sent again, three more times at most. An answer that gives no valid label for an item is "missing" (written as X): count it, and leave that item out of each statistic with that rater. X is never a label: a pair of raters uses the items where both labels are valid, and a majority label needs two equal valid labels. No rater runs again to get a different label. The human file has 60 valid labels.
6. Part 1, primary result: the shares of P, N and G for each arm under the HUMAN labels, with exact Clopper-Pearson 95% intervals (`stats.clopper_pearson`). The denominator is the number of items of that arm. The same for "with documents" (B, C, D) against arm A. Separate rows for Gemma and Qwen items, because Gemini and Gemma come from one company. Rows for each project and AI rater rates are descriptive.
7. Part 1, agreement for each pair of raters: raw agreement, unweighted Cohen's kappa (`stats.cohen_kappa`), its percentile bootstrap 95% interval (`stats.kappa_bootstrap`, 10,000 resamples, seed 20261114; the number of resamples with no defined kappa is reported) and its Landis and Koch band (`stats.landis_koch`). The same for run 1 against run 2 of each AI rater. Fleiss' kappa (`stats.fleiss_kappa`) for the three raters of record, on items with three valid labels. Majority label (a sensitivity row): the label that 2 or 3 of the three labels of record give. Count items with "no majority" and leave them out of the majority rows.
8. Part 1, script label (a description): the letter that the rules give when step 2 of the rules removes no row. Code computes it from the tables. It is reported for each arm, with its raw agreement with the human label. Also reported for each arm, as a description: the number of rows with the kind "name of the product" that are not in the story or the system description, and the share of these rows that the search did not find (a rate for each name, because an item with more names has more chances of one that is not found).
9. Part 1, two tests, fixed in advance: `stats.fisher_exact_2x2(a, b, c, d)`, two-sided, human labels; a and b = N and other items with documents, c and d = the same in arm A. The same for P.
10. Part 2, result: for each AI rater, the shares of S, G and U for each arm, with the same intervals, and for "with documents" against arm A, with rows for Gemma and Qwen items. Agreement between the two AI raters: raw agreement, kappa, its interval and band. The same for run 1 against run 2 of each. A row "both agree": the items where the two labels of record are equal. Four tests, fixed in advance: for each AI rater, the Fisher test for U and the Fisher test for S, as in point 9.
11. The 60 items were not sized for these tests, so they have low power: a verdict "not shown" is not proof that there is no difference, and the text says so. Labels never change after the lock, and nobody resolves a disagreement by discussion. No other test.
12. Wording: part 1 has "one human rater and two AI raters". Part 2 has "two AI raters and no human rater", and each sentence about a result of part 2 says that no human expert checked these labels. The registered validation by two human reviewers is "not delivered".

Why: kappa removes the agreement that two raters get by chance.

## 8. Study 2b (plan section 6, without change)

1. A 2 by 2 table on the same 15 stories, passages and models: A (neither), N1 (documents only), I0 ("use and cite" instructions only), B (both). A and B are the registered arms. N1 is the prompt of arm A plus the stored passages in a plain block. I0 is the prompt of arm B with the passages replaced by one fixed line. N0 runs last: documents with each "cite" sentence removed, also from the system prompt. It gives a strict lower limit. A and B run again on the same night to check drift.
2. K1 = N1 minus A (the effect of the documents). K2 = B minus N1 (the effect of the instructions). K1 plus K2 is the registered B minus A. For each model: 15 stories, the test of section 3. This pool of three projects is registered before the data exist, so it is not exploratory. Four tests, so each must pass 0.0125. A contrast "passes" when its mean is above zero and p is below 0.0125.
3. The share S = mean K1 / mean registered B minus A, for each model. The bands are: 0.70 or more; 0.40 to below 0.70; below 0.40. Both models must be in the same band.
4. S of 0.70 or more and K1 passes in both models: "the documents carry most of the gain". S below 0.40 and K2 passes in both models: "the instructions carry most of the gain; the documents were named mainly when the prompt demanded it". Otherwise "mixed", with both shares. I0 minus A and N0 are descriptive. Mean I0 minus A of 0.05 (5.0 pp) or less in both models: "the instructions alone produced almost no documented names".
5. If repeat B differs from B by more than 0.08 (8.0 pp), or repeat A from A by more than 0.05 (5.0 pp), that model's contrasts are "indicative".
6. The run stops after five hours; only complete arms count. Lab notebook section 16 registers it before the run, with the statements of plan section 6. It must also fix: how drift is measured; what a "complete arm" is; and the sentence when a model's registered B minus A mean is not above zero.

## 9. The threat agent mapping step

The six checks of plan section 7 stay as written: structure (a wrong value is invalid, never replaced), stability, story fit, model agreement, link control (one-half limit), and 72 entries rated blind by the author, then by Gemini and GPT (48 entries if the cut list of plan section 14 applies). The two sentences stay as written: a pass is "stable across repeats, and more specific to the story than a generic table"; a failure is "a generic list, not better than a checklist". A failure has the same weight as a pass.

Lab notebook section 17 must fix before the run: the closed lists and sources; the measures and thresholds for stability and story fit; the agreement measure; how links are counted; the generic table and sample seed; how the 9 rated stories are chosen; which checks the pass sentence needs. Ratings follow 7.4, 7.5 and 7.7.

## 10. The May matrix (4 models by 5 projects)

1. Data: the 20 folders `real_test_cases/<project>/results_compare_runs_winning_<model>_n10/`, not `_bug_pure_doc_only`. Each has one `run_comparison_<ts>/` folder. First run the 41-character check on each raw run. A cell where one or more story-runs have a `retrieval_context` of 41 characters is a "retrieval failure" and leaves the summary.
2. Unit: the story, 8 per cell. Story value: the mean over 10 runs of the per-story F1 score (harmonic mean of precision and recall), recall and precision (`baseline_metrics` and `rag_metrics` in each raw run), as the pipeline computes them (match 0.85, partial 0.70). A story-run without the metrics of both arms is left out of both arms, and the table gives the number of runs used.
3. Primary: per-story F1, RAG minus zero-shot, with the test and effect sizes of section 3, for each cell. The same for per-story recall and per-story precision. No pooled test.
4. Per-run tests are not evidence: runs are not independent samples of stories. They appear only in an appendix, labelled "per run, not independent".
5. Summary: the count of cells with each sign of the mean difference and with p below 0.05. No Bonferroni level (0.05 divided by the number of tests): the floor for 8 stories is above 0.05 / 20.
6. Each F1 table says that AI wrote the ground truth (3 to 4 items per story), so F1 compares AI output with an AI-written key. The field `hallucination_rate` is the "no-match rate".
7. Semantic F1 on the five Mastodon Study 2 stories (registered secondary, key `mastodon_adversarial/ground_truth.json`) is descriptive and follows section 5, or is "not delivered". A dated line in section 12 says which, before any value is computed. Without that line it is "not delivered". The content-quality judge is "not delivered".

## 11. Verdict rules

1. C minus B: no cell can pass 0.05, so the verdict is "inconclusive" whatever the values.
2. EE1 (research question 1, recall). The registered question asks "to what degree", and gives no level for "comparable". So the answer has two fixed parts. (a) A description, always reported: the mean per-story recall of the RAG arm and of the zero-shot arm for each of the 20 May cells, and, for each arm and for the difference, the lowest and the highest cell value. (b) One claim: "RAG gives a higher recall than zero-shot" is "shown" only if the mean per-story recall difference (RAG minus zero-shot) is above zero with p below 0.05 (section 3) in 11 or more of the 20 cells. A cell that left the summary (10.1) counts as a cell that does not pass. Otherwise "not shown". The thesis says that this rule was set after the May values were read, that an AI wrote the ground truth, and that no measure checks coverage of the Open Worldwide Application Security Project (OWASP) Application Security Verification Standard (ASVS).
3. EE2 (hallucination) has two fixed parts, and the verdict gives both. (a) Invented names (part 1 of the review): "shown" needs a lower N rate with documents than in arm A (human labels), p below 0.05 in the Fisher test for N of 7.9, and a lower N rate with documents also under the majority labels (items with no majority left out). Otherwise "not shown". (b) Unsupported or wrong statements (part 2, AI raters only): "shown by two AI raters" needs, for each of the two AI raters, a lower U rate with documents than in arm A and p below 0.05 in the Fisher test for U of 7.10. Otherwise "not shown". The no-match rate and the unsupported counts do not enter the verdict.
4. EE3, level 1 (use of documented names): (a) mean B minus A above zero in each of the 6 cells, registered key, as section 14 predicted; (b) the same under V2, V3 and V4. If V4 is "not delivered" (6.4), part (b) uses V2 and V3, and the verdict says so. Both: "shown for the use of documented names, on stories that were written to need the documents". Only (a): "shown under the registered key only". Else "not shown". A verdict "shown" (in both forms) also says: "the same direction in all 6 cells; no single cell of 5 stories can pass a test; the two models share the stories". The treatment is "documentation with instructions to use and cite it", unless Study 2b gives "the documents carry most of the gain".
5. EE3, level 2 (correct project-specific requirements; part 2, AI raters only): "shown by two AI raters" needs, for each of the two AI raters, a higher S rate with documents than in arm A and p below 0.05 in the Fisher test for S of 7.10. Otherwise "not shown for correctness". The P rate of part 1 is reported beside the level 1 verdict as a description. It does not change that verdict.
6. No pooled exploratory p enters a verdict. Each Study 2 verdict names its scope: 15 stories that were written to need the documents, 3 projects, 2 models. It also gives the number of stories that the cross-check marked with code E6 (a good answer is possible with no documents).

## 12. Change control

1. This file is committed in `thesis/` with its SHA-256 before the first review label. An Opus agent drafted it, a second Opus agent attacked and repaired it, and the orchestrator model closed the points that were left open.
2. A change after the commit is a dated line below, with its reason, committed before the result that it affects is read. Otherwise the change is "exploratory".

Changes:

- 14 November 2026 (the commit gives the time), before any review label and before any results text. Section 3, point 5: a tie in rounding follows the Python format function: an exact half goes to the even digit (6.25 shows as 6.2). Reason: the scoring tool and the numbers builder use that function, and one rule must hold for all three. No result was read to make this choice.
- 14 November 2026 (the commit gives the time), before any review label. Section 7, point 1: the evidence of a story also holds the system description that each generator received and the source files of the story in the documentation folder. The label order of the written rules is: not a usable security requirement gives U; a wrong or unsupported project-specific claim gives U; a supported project-specific claim gives S; each other case gives G. A claim with no name of the product that the evidence neither supports nor contradicts is "unchecked" and does not decide the label. Reason: a second adversarial review of the sheet found that text from the system description looked "not found", and that several rules gave no clear label. No label existed.
- 14 November 2026 (the commit gives the time), before any review label and before any results text. Section 11, point 4: the sentence about the direction in all 6 cells goes only with a verdict "shown". Reason: with the verdict "not shown" that sentence is false. The checker of the wording files found this.
- 14 November 2026 (the commit gives the time), before any review label. Section 7 and section 11, points 3 and 5: the review is now in two parts. Part 1 (labels P, N, G for the names of each requirement) has one human rater and two AI raters. Part 2 (labels S, G, U) has the two AI raters only. Reason: a third adversarial check tested the rules for S, G and U on 20 of the 60 items: 10 items got no clear label, the time for a careful junior engineer was 8 to 11 hours, and several decisions needed knowledge of the products. The author had said the same about the check of the fact sheets. He chose this design on 14 November ("Both. I will do it, and the models will do it."). No label existed.
- 14 November 2026 (the commit gives the time), before any review label. Section 7, points 2 and 8: the table of names shows only "found" or "not found", not the place of a find; the label N is defined as "not found in the local documentation folder and the local repository"; a rate for each name is added as a description. Reason: a fourth adversarial check found that the place of a find could hint at the arm, and that an item with more names has more chances of the label N. No label existed.
