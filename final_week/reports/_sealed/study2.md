# Study 2: design, results, and what is left

Author of this report: Study 2 analyst agent. Date: 2026-11-14. Read-only pass. I did not open review_key.json. I do not state which arm any review item came from.

Paths used (short names):
- NB = /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/secreqgen/docs/RAG_ABLATION_LAB_NOTEBOOK.md
- S2 = /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/study2
- SC = /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/secreqgen/scripts
- Run every script from /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/secreqgen with PYTHONPATH=src and .venv/bin/python.

---

## Part A. The design in plain language

### A1. The question
Study 2 asks one narrow question (NB:1382-1387). Take stories whose right answer depends on project-specific, documented configuration. If the model reads the project documentation, does it name the documented settings in its requirements? And does an extra "extract then cite" step add anything once the passages are fixed?

This is EE3 (specificity). It is only a weak test of EE2 (false positives) and it does not test EE1 (recall) at all, except for the optional F1 on five Mastodon stories.

### A2. What a fact sheet is
A fact sheet is a small answer key written for each story BEFORE any generation (S2/README.md:5-19). It has four lists:
- identifiers: names the docs establish for this story. Examples are config keys, CLI options, class names. These are the automatic scoring list. Matching is case-sensitive substring matching.
- generic_terms: standard names (RFC headers, algorithm names). A model can write these from memory. They are NOT scored. They are kept for the human reviewers.
- facts: the documented behaviours a correct requirement may rely on. This is the reviewers' reference sheet.
- source_files: where in the docs the facts come from.

Counts (I read each stories.json): 15 stories, 4 to 6 acceptance criteria each. Identifiers per story range from 3 (Mastodon 002, 004) to 19 (Keycloak 005, Bitwarden 001). Evidence: python3 -I read of the three stories.json files.

The story text is written to avoid the identifiers (README:18-19). That is true for the 10 new stories. It is only partly true for Mastodon (see A8 and finding F7).

### A3. What each arm receives
All four arms use the same system prompt, the same few-shot exemplars and the same 4 to 6 requirement budget. The prompt files are in data/winning_prompts_idea21/ (system_prompt.txt, zero_shot_user_prompt.txt, rag_user_prompt.txt). Arms differ only in the project information (NB:1390-1396; SC/run_study2.py:81-86).

| Arm | Gets | How |
|---|---|---|
| A | No project documents | zero-shot template. Story, acceptance criteria and system_context.yaml only. |
| B | Frozen RAG passages | Idea-19 retrieval: dense top-5 over the chunked docs, cross-encoder rerank of 30 candidates, plus a code-search agent that writes 3 grep patterns and greps the real source repo. Result is max 8 chunks. |
| C | The same frozen passages as B, plus a token list | Idea-21 Stage A: an extractor model lists identifier tokens found in the passages. Tokens not found verbatim in the passages are dropped. The generator then must cite them. |
| D | The whole documentation corpus | Rag template, but the "retrieved context" is the entire docs text. Needs a larger window (num_ctx 98,304). Run only where the corpus fits: Mastodon about 50K tokens, Bitwarden about 22K. Keycloak is about 132K tokens and is skipped (run_study2.py:227-233; manifests record the reason). |

Settings common to all arms: temperature 0.1, max_tokens 4096, num_ctx 16,384 for A/B/C, similarity_threshold 0.4, top_k 5, all-mpnet-base-v2, cross-encoder/ms-marco-MiniLM-L-6-v2 (from all six manifest.json files).

Models: generators are qwen3.8:27b and gemma4:26b. The code agent and extractor are the OTHER model (run_study2.py:76-79). That keeps roles in different families. Note: the project CLAUDE.md says the agent is mistral-small3.2. That rule is for the May runs. Study 2 does not use mistral.

### A4. What "frozen retrieval" means
Retrieval is run once per (project, generator model, story). The exact text is saved in retrieval_frozen.json (run_study2.py:283-320). Arms B and C then reuse that same text for every repeat (FrozenRetriever, run_study2.py:126-155).

Why: retrieval has randomness (an LLM writes the grep patterns). If B and C each did their own retrieval, a C minus B difference could come from different passages and not from the extraction step. Freezing makes C minus B isolate the extraction step.

Consequence you must know: the frozen text differs between the gemma folder and the qwen folder, because a different agent model wrote the grep patterns. All 15 context hashes differ (inventory fact 5). So compare arms only inside one model. The pre-registration says the same (NB:1416-1417: no pooling across models).

### A5. What the primary outcome counts
For each generated requirement: score 1 if its text cites at least one fact-sheet identifier that was NOT already in the non-documentation part of the prompt. Else 0. Then:
1. mean over requirements gives one number per (model, story, arm, run);
2. mean over the 3 runs gives one number per (model, story, arm);
3. mean over the 5 stories gives the cell value in the table.

Which text is searched: title, description, rationale, implementation_notes, acceptance_criteria and source_references (analyze_study2.py:37-44). The match is case-sensitive substring (analyze_study2.py:47-48).

Also reported: "supported" = distinct attributable identifiers that occur in the documentation the model was given; "unsupported" = attributable identifiers NOT in that documentation. For arm A nothing is supplied, so every attributable identifier is "unsupported" by definition, and it measures memorised or guessed names (analyze_study2.py:9-15).

### A6. Why the full rendered prompt is subtracted
The model can simply echo a name that sits in the story, the template, the exemplars or system_context.yaml. That is reading the prompt, not reading the docs. The May idea-21 pilot was confounded by exactly this (the "section 13 lesson", NB:1304-1379). So each record stores the whole non-documentation prompt verbatim (prompt_system and prompt_user_non_doc). The analyzer finds which fact-sheet identifiers occur in it (analyze_study2.py:133) and removes them from the cited set (analyze_study2.py:140-147).

Real example of the effect (I computed it): in the frozen Mastodon set, 7 of the 30 identifiers occur in the story text or system_context.yaml, so they never count. Per story, the countable identifiers are 11, 2, 5, 2, 3 for MT-ADV-001 to 005. Only 10, 2, 5, 1, 1 of those countable identifiers occur in the docs. So the ceiling for Mastodon 004 and 005 is very low. Evidence: python3 -I over stories.json and records.jsonl prompt text (gemma folder). The Keycloak and Bitwarden stories have almost nothing subtracted (only the word "strict" for KC-S2-005).

### A7. What N=3 means
Each (story, arm, model) cell was generated 3 times with the same prompt and the same frozen passages. The three runs differ only through sampling at temperature 0.1. They are repeats, not new stories. The statistical unit is the STORY (n = 5 per project and model). The repeats only reduce noise inside each story value. Do not say "n = 15 generations per cell" as if they were independent.

### A8. The pre-registered contrasts (NB:1412-1422)
Paired by story, inside one model, Wilcoxon signed-rank two-sided, plus Cohen's d_z. No multiplicity correction (three contrasts named in advance). Reported per project and per model.
- Primary: C minus B.
- Secondary: B minus A (does documentation help at all) and D minus B (retrieval versus pasting everything, with tokens and seconds beside it).

Predictions written before the run: B minus A > 0 everywhere; C minus B open, a null is a legitimate result; D minus B similar citation at 10 or more times the tokens.

Hard limit of the design: with n = 5 stories the smallest possible two-sided Wilcoxon p is 0.0625. No single cell can reach p < 0.05 by construction (NB:1488). Say this in the thesis before a reader asks.

### A9. Human validation design (NB:1424-1429)
60 requirements, stratified by project x arm, blinded to arm and model. Each item shows story, fact sheet and the documentation given to the generator. Labels: S, G, U (meaning in Part C, task T3). Two reviewers, Cohen's kappa, per-arm rates. One reviewer only is allowed as a stated limitation.

The builder (SC/build_study2_review_sheet.py:64-96) makes 11 strata (3 projects x 4 arms minus Keycloak D). With 60 items: 5 per stratum and 5 strata get 6 (INFERRED from the code, base 5 and extra 5). That gives roughly 17 / 16 / 16 / 11 items for arms A / B / C / D. With about 11 to 17 items per arm, a per-arm rate carries a 95 percent interval of roughly plus or minus 20 to 28 points. Report counts and intervals, not just percentages.

---

## Part B. Findings

### B1. Numbers per cell (primary outcome, mean over 5 stories)
Source: S2/analysis_2026-11-02.json (read with python3 -I). Values are the fraction of requirements citing at least one attributable identifier.

| project | model | A | B | C | D | mean prompt tokens B | D |
|---|---|---|---|---|---|---|---|
| mastodon | gemma4:26b | 0.00 | 0.46 | 0.43 | 0.32 | 6.2K | 57.9K |
| mastodon | qwen3.8:27b | 0.00 | 0.30 | 0.40 | 0.30 | 5.9K | 55.2K |
| keycloak | gemma4:26b | 0.03 | 0.56 | 0.63 | skipped | 7.3K | - |
| keycloak | qwen3.8:27b | 0.07 | 0.56 | 0.71 | skipped | 6.9K | - |
| bitwarden | gemma4:26b | 0.04 | 0.51 | 0.67 | 0.94 | 6.6K | 28.4K |
| bitwarden | qwen3.8:27b | 0.10 | 0.61 | 0.67 | 0.85 | 6.4K | 27.5K |

Distinct identifiers per story (supported by docs / unsupported by docs), mean:
- A: supported 0 everywhere by definition. Unsupported (memorised or guessed): mastodon 0 / 0; keycloak gemma 0.13, qwen 0.47; bitwarden 0.20 / 0.20.
- B: supported 2.5 / 1.9 (mastodon), 3.5 / 3.9 (keycloak), 2.5 / 3.3 (bitwarden); unsupported 0 (mastodon), 0.07 (keycloak), 0.20 (bitwarden).
- C: unsupported 0 (mastodon), 0 / 0.27 (keycloak gemma / qwen), 0.07 (bitwarden).
- D: supported 1.8 / 1.7 (mastodon), 6.3 / 7.3 (bitwarden); unsupported 0.

Mean latency per generation (my sum from records.jsonl, 330 successful records): A 40 s, B 40 s, C 48 s, D 68 s. Per model: gemma 21 to 39 s for A/B/D rows, qwen 52 to 94 s (analysis file, latency_s). Total generation time 4.35 h, which matches the notebook's 4 h 25 m wall time.

Requirement counts: 488 (A), 475 (B), 469 (C), 317 (D) = 1,749 requirements in 330 records.

### B2. Pre-registered contrasts (per project and model, n = 5 stories)
Source: same JSON, key contrasts. Wilcoxon two-sided. d_z = mean difference / SD of differences.

| project | model | C minus B (primary) | B minus A | D minus B |
|---|---|---|---|---|
| mastodon | gemma4 | -0.037, d_z -0.30, p 1.000 | +0.463, d_z +1.58, p 0.0625 | -0.143, d_z -0.61, p 0.3125 |
| mastodon | qwen3.8 | +0.104, d_z +0.58, p 0.4375 | +0.300, d_z +1.05, p 0.0625 | -0.002, d_z -0.02, p 1.000 |
| keycloak | gemma4 | +0.063, d_z +0.38, p 0.4375 | +0.537, d_z +1.75, p 0.0625 | n/a |
| keycloak | qwen3.8 | +0.151, d_z +0.98, p 0.125 | +0.489, d_z +1.68, p 0.0625 | n/a |
| bitwarden | gemma4 | +0.160, d_z +0.62, p 0.25 | +0.467, d_z +1.81, p 0.0625 | +0.437, d_z +1.77, p 0.0625 |
| bitwarden | qwen3.8 | +0.060, d_z +0.31, p 0.625 | +0.511, d_z +1.60, p 0.0625 | +0.240, d_z +0.86, p 0.0625 |

Exploratory pooled over 15 stories within each model (10 for D minus B). File: S2/analysis_pooled_exploratory_2026-11-02.json.

| model | C minus B | B minus A | D minus B |
|---|---|---|---|
| gemma4 | +0.062, d_z +0.32, p 0.320 | +0.489, d_z +1.83, p 0.00006 | +0.147, d_z +0.38, p 0.275 |
| qwen3.8 | +0.105, d_z +0.63, p 0.055 | +0.433, d_z +1.48, p 0.00065 | +0.119, d_z +0.50, p 0.123 |

Per-story B minus A is positive in all 30 model x story pairs (I checked the per_story block: every value in the lists is above zero). Smallest values are about +0.06 to +0.08 (Mastodon 004, both models), which fits the low ceiling in A6.

C minus B per story: positive in 21 of 30 pairs (notebook claim NB:1518-1521; my per-story lists agree in sign pattern for the Mastodon, Keycloak and Bitwarden rows).

### B3. Deviations from the pre-registration (all recorded in NB before results were read, except (d))
(a) format=json was not sent in any arm. Ollama 0.40.11 MLX runner returns 501 for grammar-constrained JSON on the nvfp4 models. Prompt-only JSON with 3-attempt parse and retry (NB:1445-1454; manifests "json_mode"). The May runs used format=json. Applies equally to all arms.
(b) Keycloak and Bitwarden stories ran while marked DRAFT (NB:1530-1533). Still DRAFT today (line 5 of both stories.json).
(c) The pooled analysis was added after per-project results were seen. It is exploratory (NB:1534-1535). No script that produces it exists in scripts/ (grep for "pooled_exploratory" finds only the notebook). The file was made ad hoc. That is a reproducibility gap.
(d) Not in the notebook, found by me: the renamed-identifier control from MASTER_PLAN section 1 is not in section 14 at all (grep for "renamed" in NB finds nothing relevant). If it is run, it must be written up as an exploratory addition with a dated addendum.
(e) One JSON failure in Keycloak x gemma4 x KC-S2-003 x arm B x run 2 (invalid backslash escape inside a ${vault...} placeholder). It succeeded on the single pre-registered retry. The analyzer keeps the last line per cell (analyze_study2.py:119-126). records.jsonl has 331 lines for 330 cells because of this.
(f) The keycloak/gemma manifest.json was rewritten by the retry. It shows started_at 06:52:08 and finished_at 06:52:36, not the real 4 h window. The record timestamps are the truth. Mention this if an examiner opens the manifest.
(g) Arm D for Keycloak skipped as pre-specified (corpus about 132,508 tokens above 98,304).
(h) Brief mismatch: the state brief says time per story A 64 s, B 70 s, C 77 s, D 397 s. The records show mean latency per generation A 40 s, B 40 s, C 48 s, D 68 s. The brief figures may be per story summed over models or repeats. I could not reproduce them (INFERRED explanation). Use the record values and say how you computed them.

### B4. What the results do NOT show
1. They do not show that RAG gives CORRECT requirements. The outcome counts naming a documented identifier. A requirement can name a setting and misuse it. Only the human review can address correctness. It has not been done.
2. B minus A is close to built in. The fact-sheet identifiers were taken from the same docs that arms B, C and D receive. A model without the docs cannot easily name them. The result proves the pipeline delivers the documents' vocabulary into the output. It does not prove the output is better security engineering. The renamed-identifier control and the human review are what add real evidence.
3. They do not show that C helps or hurts. C minus B is small, mixed in sign for Mastodon, not significant anywhere. A fair statement is "no reliable effect at this sample size".
4. They do not show a hallucination reduction (EE2). Unsupported identifiers are rare in every arm (0 to 0.27 per story). Arm A already has few (0 to 0.47). So there is little to reduce. This says nothing about wrong facts attached to correct names.
5. They do not cover EE1 (recall against ASVS). No F1 was computed for Study 2.
6. They do not support "D is better" or "D is worse" in general. D minus B depends on corpus size: Bitwarden (about 22 to 28K tokens) D is much higher; Mastodon (about 55K tokens) D is equal or lower. Two corpora, one point of contrast per corpus size. Do not state a trend.
7. They do not compare models. Frozen contexts differ by model folder, and the two models differ in speed and style. No pooling across models.
8. They are one run of three projects, two models, five stories each. Cell p-values are at their floor (0.0625). Pooled p-values treat the 15 stories as exchangeable across projects. Use effect sizes and sign counts as the main evidence.
9. Contamination is visible in Keycloak: arm A unsupported 0.47 distinct identifiers per story for qwen3.8. Popular projects leak into model memory. Mastodon shows none.
10. The two new datasets are unverified by the author (DRAFT). An examiner may ask who wrote the fact sheets. Answer: an AI assistant drafted them from the docs on 2026-11-02 and the author must now check them.

### B5. Other things I found while reading
- Substring matching: identifier "OIDC_" (Mastodon 004) is a prefix and does not occur in the docs. Identifier "CAS_DISPLAYNAME_KEY", "followers_synchronisation" and "/api/v1/follows/synchronize" also do not occur in the Mastodon docs. "--vault=keycloak" (KC-S2-003) is not in the Keycloak docs. All other identifiers occur in the docs (python3 -I check of every identifier against docs_dir text). Mastodon is FROZEN, so these stay. They can only be "unsupported" hits and lower the Mastodon ceiling.
- Short or generic identifiers: "strict" (KC-S2-005), "prf" and "rpId" (BW-S2-004), "xforwarded", "kcadm". I checked "strict": it appears in the prompt, so it is subtracted and drives no hits. Still, the author should look at these during story review.
- The field n_code_chunks_guess in retrieval_frozen.json is unreliable (0 in five of six files although code chunks are present). Do not cite it.
- The review sheet shows "Documentation given to the generator" per item (build_study2_review_sheet.py:131-139). For some items this says "none", for some it says "entire documentation set", and for others it shows passages, sometimes with a token list header. A reviewer can therefore guess the arm CLASS of many items. This is by design (reviewers need the docs to judge support), but the notebook says items are blinded. See task T2.
- Verification of other claims I used: all six manifests have dataset_sha256 equal to the current SHA-256 of their stories.json (my hashlib check printed True six times). Editing the status line from DRAFT to FROZEN will break that equality. Record this in the notebook when freezing.

---

## Part C. What is left, with commands

Fixed gates: no new inference after the freeze is a rule in NB:1441 ("No new inference after Friday 6 Nov 2026"). That date has passed. Any re-run or control run is a dated deviation. Write it down before you read its results.

Machine-time rule: never run two Ollama or ingestion jobs at once. run_study2.py calls vectorstore.clear() through _ingest_project (run_cross_family_winning_config.py:307-308) for any run that includes arm B or C, even when frozen retrieval exists (run_study2.py:426-436).

### T1. Author reviews the 10 DRAFT stories (MUST, 2.5 h)
Open stories.json for keycloak and bitwarden. For each story: read the facts and identifiers, open the source_files named, confirm each fact and each identifier is in the docs. Do NOT open records.jsonl or review_sheet.md first (keeps you blind).
Help command (read-only): the python3 -I check I ran (identifiers vs docs text). Result: every Keycloak and Bitwarden identifier is present in the docs except "--vault=keycloak".
Decisions:
- If you change only fact_sheet lists: NO regeneration is needed. The prompt contains story text and acceptance criteria only, and the analyzer reads the fact sheet live (analyze_study2.py:51-54). Re-run the analyzer (T9). But this is a post-hoc change after the aggregate results are known. Record each edit in a dated addendum, and report the result both with the original and the edited sheet.
- If you change story text or acceptance criteria: re-run that story. NB:1531-1533 says so.
Re-run recipe for one story (Keycloak example): back up records.jsonl in both model folders; remove that story's lines; delete that story's key from retrieval_frozen.json; then
`cd /Users/georgeg/Documents/Uni\ Docs/Thesis/coded_project/secreqgen && TOKENIZERS_PARALLELISM=false PYTHONPATH=src .venv/bin/python scripts/run_study2.py --project keycloak --n 3`
Run WITHOUT --stories so the manifest keeps all five stories (resume skips finished records, run_study2.py:322-331). The run re-ingests the Keycloak docs (545 chunks) and wipes the store. Machine time per story (from record latencies): Keycloak about 14 minutes for both models x A/B/C x 3 runs, Bitwarden about 19 minutes (includes D), plus 2 to 5 minutes for ingestion and retrieval. Mastodon needs none (frozen).
Then rebuild the review sheet (T2) because the records changed.
After the freeze edit the status line to "FROZEN <date>" and note the changed hash.
Dependencies: none. Do this first.

### T2. Fix the blinding leak, then (re)build the sheet (MUST before any label is written; 0.5 h author, 0.5 h AI, under 1 minute machine)
Problem: A6 and B5. Options: (1) show every reviewer the same "reference passages" for the story (the frozen B context of that story for all items) and never print "none" or the corpus line or the token list; (2) accept the leak and state it as a limitation. Option 1 is cheap. Edit SC/build_study2_review_sheet.py lines 131-139 only.
Command: `PYTHONPATH=src .venv/bin/python scripts/build_study2_review_sheet.py --n 60 --seed 20261102 --reviewers george,colleague`
WARNING: this overwrites review_sheet.md and review_key.json. It keeps existing label CSVs. The same seed on the same records gives the same sample. If the records change after labelling starts, the item numbers no longer match the labels. So: finish T1 and any re-run first. Both label files are empty today (csv check: 60 rows, 0 labels each), so rebuilding now costs nothing.
Do not open review_key.json.

### T3. Blinded human review of 60 items (MUST, about 3 h per reviewer)
Open S2/review/review_sheet.md. Fill S2/review/labels_george.csv (columns item,label,note). Labels (SC/build_study2_review_sheet.py:11-20):
- S = supported and correct project-specific constraint. It relies on a documented fact or identifier and states it correctly.
- G = generic but correct. A sound security requirement that is not project-specific.
- U = unsupported or wrong. It misstates the docs, invents a setting or identifier, or is not a real requirement.
Time estimate (mine, INFERRED): items have 395 to 1,858 words, mean 1,023 (my word count: 61,403 words in item blocks). Plan 2 to 3 minutes per item, 2 to 3 hours plus breaks, in two or three sittings of 20 items. Read the fact sheet once per story, then judge each requirement against it.
Do not discuss items with the second reviewer before both files are complete.
Second reviewer: not named. The brief says so. Fallback options in order: (a) a colleague who can give 3 hours; (b) the author relabels all 60 items after a gap of at least 48 hours with the rows shuffled, and reports intra-rater kappa (a weaker check, say so); (c) one reviewer, stated as a limitation (NB:1428-1429 allows this). Do not use an LLM rater and call it a human reviewer. An LLM second opinion may be shown as a separate, labelled line.
Dependencies: T1, T2.

### T4. Build the scoring script for the human review (MUST, AI 1 h, author 0.25 h, machine under 1 minute)
No script reads the two CSV files. What exists: cohens_kappa(confusion, weights) for a 3 x 3 matrix in SC/score_judge_calibration.py:69-91 (unweighted and linear). It is written for the judge calibration worksheet, not for these CSVs. New file suggestion: SC/score_study2_review.py. It should: read both CSVs; build the 3 x 3 confusion matrix (order S, G, U); print percent agreement, unweighted kappa (primary, because S, G, U are not a clean ordinal scale) and linear-weighted kappa (secondary); then, only when the author passes --unblind, join the labels with review_key.json and print S/G/U counts by arm, project and model with Wilson 95 percent intervals. Make the key join opt-in so the key stays closed until labelling ends.
Command after it exists: `PYTHONPATH=src .venv/bin/python scripts/score_study2_review.py --unblind`
Dependencies: T3.

### T5. Renamed-identifier control (SHOULD, AI 3 h to build, author 0.5 h to check, machine 0.75 h)
Purpose: show the model follows the supplied docs and not its memory. Status: NOT built. I found no script or folder with rename, perturb, swap or fictitious in names. A content grep of scripts and src finds only unrelated hits (cross_model_comparison.py, run_idea21_grounded_citation.py, grounded_citation.py).
What must be built:
1. A mapping of 8 to 10 Mastodon identifiers to fictitious ones (for example CAS_UID_KEY to a made-up name with the same shape). Pick identifiers that have countable ones (A6).
2. A swap script that copies real_test_cases/mastodon/docs (20 files, 240 KB) to a new folder, for example real_test_cases/mastodon_renamed/docs, and applies the mapping.
3. A copy of the five stories, the system_context.yaml and the fact sheets with the same mapping applied. The story text and system_context.yaml contain real Mastodon names today (for example S3_ALIAS_HOST and LIMITED_FEDERATION_MODE are in the prompt). They must be renamed too, or the prompt contradicts the docs.
4. The driver run_study2.py needs the project name added to its choices list (line 409), and the folder layout S2/<project>/stories.json plus REAL_TEST_CASES/<project>/system_context.yaml (lines 163-171, 215).
5. Code search: _code_search returns an empty list when repos/<project> does not exist (run_cross_family_winning_config.py:162-165). So naming the control project "mastodon_renamed" switches code search off. Then B and C see docs only, unlike the main study. Say so. Do not point it at the real repo, because the real code uses the real names.
6. A count of two things: renamed identifiers cited (followed the docs) and original identifiers cited (used memory).
Command once built (example): `TOKENIZERS_PARALLELISM=false PYTHONPATH=src .venv/bin/python scripts/run_study2.py --project mastodon_renamed --arms BC --n 2`
Size: 5 stories x 2 models x 2 arms x 2 runs = 40 generations, about 28 minutes of generation from the Mastodon latencies (gemma B 21 s and C 29 s, qwen B 54 s and C 62 s), plus about 10 retrievals and model loading. Plan 45 minutes.
This ingestion wipes the shared vector store. Run it alone.
Needs a dated addendum in NB because §14 does not include it (B3 d).

### T6. Content-quality judge over the 330 records (SHOULD, AI 1.5 h to adapt, machine 1.5 to 2.5 h, author 0.25 h)
Pre-registered as a secondary diagnostic (NB:1431-1432). The existing SC/judge_content_quality.py cannot be reused as is. It has no arguments. It has hard-coded May paths (real_test_cases/<project>/results_compare_runs_winning_..._n10, run_001 only) and a fixed model list (lines 25-45 and 160-175). It asks llama3:8b with format="json" whether a requirement is relevant, partial or irrelevant to the story. It never sees the docs, so it cannot judge support or hallucination. It checks on-topic-ness only.
Build: a new script that loops over the 6 records.jsonl files, judges every requirement (1,749 judge calls), and writes a JSON beside the records, for example S2/judge_content_quality_<date>.json. Then paired contrasts per arm with the same Wilcoxon and d_z as the analyzer.
Time: 1,749 calls at 2 to 4 s each is about 1 to 2 hours (INFERRED, no timing on llama3:8b in the files I read). Free memory first: the two study models stay resident at 46 GB on a 48 GB machine (NB:1463-1464). Run `ollama stop qwen3.8:27b` and `ollama stop gemma4:26b` before the judge loads llama3:8b (4.7 GB). Run alone.
Honest framing: llama3:8b is a weak judge of 27B outputs, and the instrument is expected to saturate. Report it as a diagnostic. The human review is the real validity check.
Dependencies: none, but run it in the background during T3.

### T7. F1 on the five Mastodon stories (COULD, AI 1.5 h, machine under 10 minutes, author 0.25 h)
Ground truth exists: real_test_cases/mastodon_adversarial/ground_truth.json (5 stories x 3 requirements, schema {ground_truth:[{story_id, requirements:[...]}]}). Not built for Study 2. Build: a script that loads the 120 Mastodon records, makes GeneratedRequirement-like objects from the saved requirement dicts, calls SemanticMatcher.match_requirements (src/secreqgen/evaluation/semantic_matcher.py:98) and MetricsCalculator.calculate (src/secreqgen/evaluation/metrics.py:139) with match 0.85 and partial 0.70, then reports precision, recall and F1 per (model, arm), with paired contrasts over the five stories. It only needs the embedding model, not Ollama, and it does not touch the vector store.
Caveat to put in the text: the May deep read found F1 measures phrasing more than content (MASTER_PLAN section 1, row "Stories"). Five stories and 3 ground-truth items each is tiny. Report it as a secondary check, with no claim of recall.
This is the only Study 2 evidence for EE1. If you skip it, say plainly that EE1 is tested only by the May cross-family matrix.

### T8. Figures and tables for the results chapter (MUST, AI 2 h, author 0.5 h, machine under 5 minutes)
No Study 2 figure exists. The seven PNG files in docs/figures are from 5 May (pre-audit). Do not use them.
Source data: S2/analysis_2026-11-02.json (per_story block) and the pooled JSON. matplotlib 3.10.9 and scipy 1.16.3 are installed in the venv (I ran the import). The existing SC/generate_figures.py is pre-audit and is only a style reference.
What the chapter needs:
- Table 1: design (projects, stories, arms, models, N, settings). Source: A3 above and manifests.
- Table 2: the per-cell primary outcome (B1).
- Table 3: pre-registered contrasts with d_z, p and sign counts, per project and model (B2), with the floor-p note.
- Table 4: unsupported identifiers and contamination in arm A.
- Table 5: cost (prompt tokens and seconds per story, B versus D).
- Table 6: human review S/G/U per arm with intervals and kappa (after T3, T4).
- Table 7: deviations list (B3).
- Figure 1: paired slope or dot plot per story, A to B to C, one panel per project x model. This is the strongest picture because n = 5 shows every point.
- Figure 2: B minus A and C minus B effect sizes with per-story points (forest-style).
- Figure 3: D versus B, cumulative tokens against citation rate for Mastodon and Bitwarden.
Put the script at SC/plot_study2.py. Use the dataviz skill. Save outputs to docs/figures/study2/.

### T9. Re-run the analyzer after the freeze; make the pooled analysis reproducible (MUST, AI 0.5 h, machine under 1 minute)
Command: `PYTHONPATH=src .venv/bin/python scripts/analyze_study2.py --projects mastodon,keycloak,bitwarden --json "/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/study2/analysis_<date>.json"`
Options (analyze_study2.py:221-226): --projects (default all three), --json (write full report). It reads records only, no Ollama.
Add a --pooled option or a small script so the pooled file comes from code. Today no script makes it. Compare the new output with analysis_2026-11-02.json; if you changed no fact sheet, they must be identical (use this as a regression check).
Dependencies: T1.

### T10. Write the notebook section and update HANDOFF (MUST, AI 1 h, author 0.5 h)
Project rule: new write-ups go in a new notebook section, with a matching update of the HANDOFF current-state section. Do not append to docs/log.md. Add NB section 16 with: story-review outcome and hash note, deviations B3 (c) to (h), the control, the judge, F1, the human review results and kappa. Dependencies: T1 to T7.

### T11. Second copy of the Study 2 data (MUST, author 0.25 h)
The code repo is pushed. The root repo has no remote and exists in one copy (state brief, my inventory C3). The Study 2 folder is only 11 MB (du -sh). Copy it now to a second location, for example `cp -R "/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/study2" <second disk or cloud folder>`. Do this before the review key and labels start to change. The key file is inside this folder. Keep the key closed.

### T12. Rehearse the Study 2 explanation (SHOULD, author 1 h)
Explain A1 to A9 aloud in 10 minutes without notes. Fix the gaps with the learning items below.

---

## Part D. Learning items (also in the structured answer)
See structured output. Main files and lines: NB:1380-1457 (pre-registration), NB:1458-1541 (results), SC/run_study2.py:76-155 and 283-355, SC/analyze_study2.py:47-48, 119-147, 195, S2/README.md:5-19.

## Part E. Risks when anything is re-run
1. Ingestion wipes the shared vector store. _ingest_project calls vectorstore.clear() on the single data/vectordb (run_cross_family_winning_config.py:307-308). run_study2.py does this for every run that includes arm B or C, even with frozen retrieval (run_study2.py:426-436). Never run two experiment scripts at once.
2. MLX runner rejects JSON mode. The two study models are nvfp4 and return 501 "structured output is unavailable" if format=json is sent (NB:1445-1454). run_study2.py builds its clients with structured_output=False (lines 269-281). Do not copy the older drivers that call generate(format="json"). Note that the content judge on llama3:8b does use format="json" and llama3:8b is a different build; check it loads on the current Ollama before a long run.
3. Memory. Both study models stay resident at 46 GB on a 48 GB machine (NB:1463-1464). Loading llama3:8b for the judge, or a third model, can force swapping or an unload. Stop the models first. Arm D with num_ctx 98,304 needs extra memory for the key-value cache.
4. Rebuilding the review sheet overwrites review_key.json and changes the sample if records changed. After labels exist, never rebuild. Keep a copy of the key outside the folder only after T3 ends.
5. A re-run changes records.jsonl and the manifest. The resume logic keys on (story, arm, run) and ignores errored lines (run_study2.py:322-331). Delete a story's old lines AND its key in retrieval_frozen.json, or stale retrieval is reused for a changed story. Back up both files first.
6. The manifest dataset_sha256 will no longer match once the status line changes to FROZEN. Record that only the status line changed.
7. Post-hoc edits to fact sheets after seeing aggregates are a degree of freedom. Edit only for factual errors against the docs, log each one, and show the result both ways.
8. Do not run git checkout, stash, clean or reset in the secreqgen repo. The code repo is clean and matches origin/master as of the last fetch (git status -sb showed no changes; I did not fetch). The root repo has no remote.
9. Not a risk to the results but to the plan: the blinding in the sheet is partial (B5). Fix or state it before labels start.

---

## Evidence log (commands and files I used)
- Read NB:1380-1541, S2/README.md, run_study2.py (all 448 lines), analyze_study2.py (235), build_study2_review_sheet.py (160).
- python3 -I on S2/analysis_2026-11-02.json and S2/analysis_pooled_exploratory_2026-11-02.json (numbers in B1 and B2).
- python3 -I on the six records.jsonl: successful records 330, requirements 1,749 (A 488, B 475, C 469, D 317), mean latency per arm.
- python3 -I identifier checks against docs text and prompt text (A6, B5).
- hashlib check of dataset_sha256 for six manifests (all equal today).
- Read MASTER_PLAN_2026-11-02.md lines 1-60.
- Read score_judge_calibration.py lines 1-110 and judge_content_quality.py lines 1-200.
- Label CSVs: header "item,label,note"; first rows R01, R02 blank. I read the first 3 lines of each and the review sheet lines 60-200 for format only. I did not open review_key.json.
- .venv/bin/python -c "import scipy, matplotlib" printed 1.16.3 and 3.10.9.
- Not done: I did not run any generation, ingestion or git state change.
