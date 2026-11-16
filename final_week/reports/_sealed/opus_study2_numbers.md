# Study 2: independent recomputation of the main result

Auditor: Opus subagent, 2026-11-14. Read-only on the workspace. The blinding key
`study2/review/review_key.json` was not opened. No generated requirement text is quoted
with its arm. Identifier strings below are pooled over all arms unless a count is given.

Script: `/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/intel/recompute_study2.py`
Run with: `"/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/secreqgen/.venv/bin/python" recompute_study2.py`
(numpy 1.26.4, scipy 1.16.3). It does not import or read `analyze_study2.py`.

Abbreviations: NB = `coded_project/secreqgen/docs/RAG_ABLATION_LAB_NOTEBOOK.md`;
AN = `coded_project/secreqgen/scripts/analyze_study2.py`; RUN = `coded_project/secreqgen/scripts/run_study2.py`;
S2 = `coded_project/real_test_cases/study2/`.

---

## 1. How the outcome must be computed, from section 14 alone (written before reading AN)

Source: NB lines 1405 to 1417.

1. Unit of scoring: one requirement in one record (project, model, story, arm, run).
2. For each record, the eligible identifiers are the story's `fact_sheet.identifiers` that do
   **not** occur in the non-documentation part of the prompt: system prompt, template, story
   text, system context. Section 14 does not say how to match (case, substring or token).
   The README (S2/README.md line 9) adds: "case-sensitive substring".
3. A requirement scores 1 if it cites at least one eligible identifier, else 0. Section 14 does
   not say which requirement fields count.
4. Record value = mean over its requirements. Story value = mean over the 3 runs.
   A failed generation is retried once; if it fails again, the cell has reduced N (NB 1436 to 1438).
5. Contrasts, paired by story within model, per project: C minus B (primary), B minus A, D minus B.
   Two-sided Wilcoxon signed-rank plus Cohen's d_z. No multiplicity adjustment. "Results are
   reported per project and per model; no pooling across models" (NB 1416 to 1417). No alpha level
   is stated. No pooled test across projects is registered.
6. "Unsupported": identifiers cited in B, C or D that do not occur in the documentation text the
   model was given, reported separately (NB 1409 to 1410). It does not define "identifiers"
   beyond this; the only identifiers the metric knows are the fact-sheet ones.

Note: the task text and the README both say "subtract everything in the full rendered prompt".
That is not what section 14 says. Section 14 subtracts only the non-documentation part. If the
full prompt (with documentation) were subtracted, arms B to D would score zero by construction.
The README wording (line 10 to 11) is therefore inaccurate. I followed section 14.

## 2. Where the analyzer does something section 14 does not say

| # | AN line | What it does | Effect |
|---|---|---|---|
| a | 47 to 48 | raw case-sensitive substring match (`t in text`) | as README; see sensitivity 4b |
| b | 37 to 44 | fields: title, description, rationale, implementation_notes, acceptance_criteria, source_references | an identifier only in `source_references` counts as a citation |
| c | 133 | subtracts from `prompt_system + prompt_user_non_doc` | that text is a **reconstruction**: RUN lines 350 to 354 rebuild the RAG prompt with `retrieved_context=""`. The prompt actually sent is never stored (records keep only token counts, `llm_calls` keys are `prompt_tokens, completion_tokens, latency_ms`). INFERRED but likely equal |
| d | 151 | empty requirement list scores 0.0 instead of being excluded | no effect: no successful record is empty |
| e | 122 to 126 | keeps the last line per (story, arm, run) | correct handling of the one retried failure (keycloak/gemma4 line 22, KC-S2-003 B run 2) |
| f | 85 | `scipy.stats.wilcoxon(nonzero_diffs)` with default `method="auto"` | not an exact test when ties exist: scipy switches to the normal approximation when it detects tied absolute differences, and treats float-noise-broken ties as untied. See F8, F9 |
| g | 91 to 102 | falls back to a sign test if scipy is missing | not pre-registered; not used here |
| h | 141 to 147, 11 to 15 | "unsupported" = fact-sheet identifier cited and absent from the supplied doc text; C's doc text = `json.dumps(tokens)` + passages | cannot detect invented identifiers (F1) |
| i | none | AN has **no pooled analysis**. No script on disk writes `analysis_pooled_exploratory_2026-11-02.json` (`grep -rl pooled_exploratory secreqgen/scripts secreqgen/docs real_test_cases/study2` finds only the notebook) | reproducibility gap (F13). I reproduced it exactly with scipy default on story means |
| j | none | AN does not count positive, zero and negative pairs | section 15's "21 of 30" and "15+/0-" come from elsewhere; I confirm them |

## 3. Data checks

- 331 record lines, 1 error line, 330 kept: A 90, B 90, C 90, D 60. One record per
  (project, model, story, arm, run). No empty requirement lists.
- `shasum -a 256 S2/<p>/stories.json` equals `dataset_sha256` in all 6 manifests
  (mastodon bb099e8d..., keycloak a81f6588..., bitwarden a7d1991e...). The stories did not change after
  the run. File mtime 2 Nov 00:30; first run started 02:25 (mastodon/qwen3_8_27b manifest).
- Keycloak and Bitwarden `status`: "DRAFT 2026-11-02 — frozen only after George's review against the docs".
  Mastodon: FROZEN, but its fact sheets were "derived from ground_truth.json and the §11/§12 vocabulary".
- Subtracted (present in non-doc prompt) identifiers: MT-ADV-001 `CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED`, `@uid@`;
  MT-ADV-002 `LIMITED_FEDERATION_MODE`; MT-ADV-003 `S3_HOSTNAME`, `S3_ALIAS_HOST`; MT-ADV-004
  `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH`; MT-ADV-005 `followers_synchronization`; KC-S2-005 `strict`.
  The eligible set is the same in every arm, so the subtraction is fair between arms.
- **Template difference.** Arm A's non-doc prompt is built from `zero_shot_user_prompt.txt`; B, C and
  D from `rag_user_prompt.txt` (RUN 350 to 354). Only the RAG template has
  "GROUNDED-CITATION INSTRUCTIONS" (`secreqgen/data/winning_prompts_idea21/rag_user_prompt.txt` lines 164 to 166),
  including "EVERY requirement MUST cite AT LEAST ONE token from that list BY ITS EXACT NAME".
  In arm B and D that list does not exist (only C adds the token section,
  `src/secreqgen/generation/grounded_citation.py` line 286). Non-doc prompt length: A 14,973 chars,
  B = C = D 16,372 chars (mastodon/gemma4, MT-ADV-001).

## 4. Recomputed primary outcome (case-sensitive substring, section 14 rule)

Fraction of requirements citing at least one eligible fact-sheet identifier. Mean over 3 runs, then 5 stories.

| project | model | A | B | C | D | documented (NB 1480 to 1485 and analysis JSON) | match |
|---|---|---|---|---|---|---|---|
| mastodon | gemma4 | 0.000 | 0.463 | 0.427 | 0.320 | 0.00 / 0.46 / 0.43 / 0.32 | yes |
| mastodon | qwen3.8 | 0.000 | 0.300 | 0.404 | 0.298 | 0.00 / 0.30 / 0.40 / 0.30 | yes |
| keycloak | gemma4 | 0.027 | 0.563 | 0.627 | n/a | 0.03 / 0.56 / 0.63 / n/a | yes |
| keycloak | qwen3.8 | 0.067 | 0.556 | 0.707 | n/a | 0.07 / 0.56 / 0.71 / n/a | yes |
| bitwarden | gemma4 | 0.040 | 0.507 | 0.667 | 0.943 | 0.04 / 0.51 / 0.67 / 0.94 | yes |
| bitwarden | qwen3.8 | 0.100 | 0.611 | 0.671 | 0.851 | 0.10 / 0.61 / 0.67 / 0.85 | yes |

Supported / unsupported distinct identifiers per record (mean over runs, then stories) also match
section 15 to two decimals in all cells (for example keycloak/qwen3.8 unsup A 0.47, B 0.07, C 0.27;
bitwarden D sup 6.33 and 7.27).

## 5. Recomputed per-cell contrasts (story = unit, n = 5)

`p_exact` = my full enumeration with midranks for ties, zeros dropped. `p_AN` = what AN stores.

| cell | contrast | mean | d_z | +/0/- | p_exact | p_AN | NB §15 | match |
|---|---|---|---|---|---|---|---|---|
| mastodon gemma4 | C-B | -0.037 | -0.30 | 3/0/2 | 1.000 | 1.000 | -0.04, -0.30, 1.00 | yes |
| mastodon gemma4 | B-A | +0.463 | +1.58 | 5/0/0 | 0.0625 | 0.0625 | +0.46, +1.58, 0.062 | yes |
| mastodon gemma4 | D-B | -0.143 | -0.61 | 2/0/3 | 0.3125 | 0.3125 | -0.14, -0.61, 0.31 | yes |
| mastodon qwen3.8 | C-B | +0.104 | +0.58 | 4/0/1 | **0.375** | 0.4375 | +0.10, +0.58, 0.44 | p differs (F9) |
| mastodon qwen3.8 | B-A | +0.300 | +1.05 | 5/0/0 | 0.0625 | 0.0625 | +0.30, +1.05, 0.062 | yes |
| mastodon qwen3.8 | D-B | -0.002 | -0.02 | 2/0/3 | 1.000 | 1.000 | -0.00, -0.02, 1.00 | yes |
| keycloak gemma4 | C-B | +0.063 | +0.38 | 3/0/2 | 0.4375 | 0.4375 | +0.06, +0.38, 0.44 | yes |
| keycloak gemma4 | B-A | +0.537 | +1.75 | 5/0/0 | 0.0625 | 0.0625 | +0.54, +1.75, 0.062 | yes |
| keycloak qwen3.8 | C-B | +0.151 | +0.98 | 4/1/0 | 0.125 | 0.125 | +0.15, +0.98, 0.125 | yes |
| keycloak qwen3.8 | B-A | +0.489 | +1.68 | 5/0/0 | 0.0625 | 0.0625 | +0.49, +1.68, 0.062 | yes |
| bitwarden gemma4 | C-B | +0.160 | +0.62 | 4/0/1 | 0.250 | 0.250 | +0.16, +0.62, 0.25 | yes |
| bitwarden gemma4 | B-A | +0.467 | +1.81 | 5/0/0 | 0.0625 | 0.0625 | +0.47, +1.81, 0.062 | yes |
| bitwarden gemma4 | D-B | +0.437 | +1.77 | 5/0/0 | 0.0625 | 0.0625 | +0.44, +1.77, 0.062 | yes |
| bitwarden qwen3.8 | C-B | +0.060 | +0.31 | 3/0/2 | 0.625 | 0.625 | +0.06, +0.31, 0.63 | yes |
| bitwarden qwen3.8 | B-A | +0.511 | +1.60 | 5/0/0 | 0.0625 | 0.0625 | +0.51, +1.60, 0.062 | yes |
| bitwarden qwen3.8 | D-B | +0.240 | +0.86 | 5/0/0 | 0.0625 | 0.0625 | +0.24, +0.86, 0.062 | yes |

C-B direction: 21 of 30 story pairs positive, 1 zero, 8 negative; 5 of 6 cells positive. Matches NB 1519.
B-A: 30 of 30 pairs positive. Matches NB 1508 to 1509.

Per-story B-A differences (smallest first per cell): mastodon gemma4 0.08 to 0.73; mastodon qwen3.8 0.06 to 0.78;
keycloak gemma4 0.08 to 0.83; keycloak qwen3.8 0.19 to 0.89; bitwarden gemma4 0.20 to 0.80; bitwarden qwen3.8 0.17 to 0.83.
Some stories gain only 0.06 to 0.08.

## 6. Pooled tests (exploratory, NB 1499 to 1505)

Story means pooled over the 3 projects within one model (15 stories; 10 for D-B).

| model | contrast | mean | d_z | +/0/- | p_exact | scipy default (= JSON) | NB §15 | match |
|---|---|---|---|---|---|---|---|---|
| gemma4 | C-B | +0.062 | +0.32 | 10/0/5 | 0.266 | 0.320 | 0.32 | value yes; method approx |
| gemma4 | B-A | +0.489 | +1.83 | 15/0/0 | 0.000061 | 0.000061 | 0.0001 | yes |
| gemma4 | D-B | +0.147 | +0.38 | 7/0/3 | 0.287 | 0.275 | 0.28 | yes |
| qwen3.8 | C-B | +0.105 | +0.63 | 11/1/3 | **0.048** | 0.0555 | 0.056 | value yes; exact p is below 0.05 (F4) |
| qwen3.8 | B-A | +0.433 | +1.48 | 15/0/0 | **0.000061** | 0.00065 | 0.0006 | reported p is a normal-approximation artefact (F8) |
| qwen3.8 | D-B | +0.119 | +0.50 | 7/0/3 | 0.160 | 0.123 | 0.12 | yes |

How 0.0001 and 0.0006 were obtained: scipy `wilcoxon` default on the 15 per-story differences of
story means. For gemma4 there are no tied absolute differences, so scipy computed the exact value
2/2^15 = 0.000061 (rounded to 0.0001). For qwen3.8 some absolute differences tie (several are 0.1667),
so scipy silently switched to the normal approximation and gave 0.00065. With all 15 differences
positive, the exact two-sided p is 2/2^15 = 0.000061 whatever the ties. Both models therefore have the
same exact p. The reported 0.0006 is conservative but comes from a different method.

Is pooling valid?
- Not pre-registered. Section 14 says "reported per project and per model" and registers no pooling
  across projects. Section 15 deviation (c) (NB 1534 to 1535) says the pooled analysis was added after
  the per-project results were read. The HANDOFF headline (HANDOFF.md lines 15 to 18) gives
  "pooled 15/15 stories positive, p ≤ 0.0006" with no "exploratory" label.
- Independence: the 15 stories within one model are distinct stories, so the units are plausibly
  independent, but they cluster in 3 projects (same docs, same retrieval index, same fact-sheet
  author). A project-level test has n = 3 (floor p = 0.25).
- The two pooled p-values (gemma4, qwen3.8) are **not two independent replications**: they use the same
  15 stories and the same fact sheets. Reporting both as separate evidence double counts.
- The cleanest single test is one value per story averaged over both models: B-A mean +0.461,
  d_z 1.82, 15/0/0, exact p = 0.000061; 95% t-interval for the mean about +0.32 to +0.60.

## 7. Arithmetic limits

- Smallest two-sided exact Wilcoxon p: n = 5: 2/32 = 0.0625; n = 10: 0.00195; n = 15: 0.000061.
- No reported per-cell p falls below 0.0625. Section 15 rounds it to 0.062 and states the floor (NB 1488).
- Consequence: **every pre-registered per-cell test is unable to reach p < 0.05**, whatever the data.
  The confirmatory part of the design had zero power at alpha 0.05. Every B-A cell sits at the floor
  (all 5 stories positive), which is the strongest result n = 5 allows, but it is not "significant".
  The only sub-0.05 p-values are from the exploratory pooling.

## 8. Sensitivity checks

(a) Case-insensitive substring. B-A stays positive in all 6 cells (5/0/0, p 0.0625); means change by at
most 0.07 (bitwarden qwen3.8 B 0.611 to 0.678). Pooled B-A exact p 0.000061 both models. C-B pooled qwen
0.096, p_exact 0.053.

(b) Whole-token instead of substring (word characters `[A-Za-z0-9_-]`, prefix ids like `OIDC_` kept as prefix).
B-A positive in all 6 cells, 5/0/0. Largest change keycloak qwen3.8: B 0.556 to 0.431, C 0.707 to 0.527,
B-A 0.489 to 0.387. Requirements credited only through a longer enclosing token: A 7 of 488, B 15 of 475,
C 16 of 469, D 0 of 317. Some of those enclosing tokens occur nowhere in the prompt and look invented
(pooled over arms): `--bootstrap-admin-rotate`, `--bootstrap-admin-otp-removal`, `--restrict-bootstrap-admin`,
`--bootstrap-admin-auto-remove`, `OrganizationApiKeyService`, `OrganizationApiKeyEntity`. The substring rule
counts these as documented citations. The effect on the rates is small (about 3%).

(c) Mastodon only (the only frozen project). B-A: gemma4 +0.463 and qwen3.8 +0.300, both 5/0/0, p 0.0625.
Averaged over models: +0.382, d_z 1.50, p 0.0625. C-B: -0.037 and +0.104 (model-averaged +0.034, p 0.31).
D-B: -0.143 and -0.002. With 5 stories the frozen subset cannot reach p < 0.05 under any story-level
Wilcoxon test.

(d) Runs as units (15 pairs per cell, 45 pooled). Per-cell B-A p drops from 0.0625 to 0.0006 to 0.002;
pooled B-A to 2e-8 (gemma4) and 9e-8 (qwen3.8); pooled C-B qwen3.8 to 0.0095; per-cell C-B
bitwarden gemma4 0.040 and keycloak qwen3.8 0.018 would become "significant". That would be
pseudo-replication: the three runs share the story, the frozen passages and temperature 0.1
(within-story SD of the rate over runs: A 0.04, B 0.11, C 0.11, D 0.10). The project correctly used stories.

(e) Count of distinct documented identifiers per requirement. B-A positive 5/0/0 in all 6 cells (+0.40 to
+1.14 per requirement). C-B: mastodon gemma4 -0.04, mastodon qwen3.8 +0.14, keycloak +0.15 / +0.25,
bitwarden gemma4 +0.31, bitwarden qwen3.8 -0.04. Pooled C-B qwen3.8 p_exact 0.031, gemma4 0.27.
D-B bitwarden +1.32 / +1.10.

Extra: C-B with each story averaged over both models (15 stories): +0.084, d_z 0.59, 11/0/4,
p_exact 0.026. So "extract-then-cite adds nothing" depends on which exploratory pooling is chosen.

## 9. "Invented identifiers are about zero"

Definition (AN lines 11 to 15, 141 to 147; NB 1409 to 1410, 1474 to 1476, 1515 to 1517): for B, C, D, a fact-sheet
identifier cited in a requirement that does not occur in the documentation text the model was given.
For A, every cited fact-sheet identifier.

Recomputed: identical to section 15 (0 to 0.27 per story in B/C/D; zero in every Mastodon arm).
Pooled over B/C/D, the "unsupported" ones are `BCFKS` 4, `AuthorizeAsync` 4, `NotFoundException` 2,
`OrganizationApiKey` 2, `--no-prompt` 1, `https-protocols` 1. All are real, documented names.

Can it detect invented configuration keys? **No.** Every fact-sheet identifier is by construction a
real name taken from the documentation. The metric only finds a *real* name that was absent from the
supplied passages (memorised or guessed). A requirement that invents `CAS_USER_IDENTIFIER_ATTRIBUTE`
scores 0 on both "supported" and "unsupported". Worse, under the substring rule an invented name that
contains a real one (`S3_BUCKET_NAME` contains `S3_BUCKET`) counts as a **supported** citation.

My own scan (script function `invented_scan`): identifier-shaped strings in requirements
(UPPER_SNAKE, `--options`, CamelCase with 3+ parts, camelCase) that occur **nowhere in the full prompt**.
Mean per record: A 1.38, B 0.41, C 0.32, D 0.28. Mastodon UPPER_SNAKE only: A 0.60, B 0.07, C 0.13,
D 0.13 per record. Backtick spans not in the prompt: A 4.5, B 2.7, C 2.2, D 0.75 per record.
Pooled examples (all arms, no arm label): `CAS_USER_IDENTIFIER_ATTRIBUTE`, `CAS_UID_KEY_VALUE`,
`S3_BUCKET_NAME`, `S3_SIGNED_URL_TTL`, `FEDERATION_ALLOWLIST_DOMAINS`, `--bootstrap-admin-rotate`,
`OrganizationApiKeyService`, `NewResourceAuthorizationHandler`. The scan also catches real names that
were simply not in the prompt (`RandomNumberGenerator`, `KC_HOSTNAME`, `X-Forwarded-For`), so it is
an upper bound, not a hallucination rate. The honest statement: retrieval arms produce fewer
unprompted identifier-like strings than arm A, but the rate of invented identifiers was not measured
and is not zero. Only the human review can measure it.

## 10. What the numbers show and do not show

They show:
- With the project documentation in the prompt, 30 to 61% of requirements name at least one
  documented project identifier that the non-documentation prompt did not contain. Without it,
  0 to 10% do. This holds in 6 of 6 cells and in all 15 stories for both models.
- The extract-then-cite step gives a small positive tendency (pooled +0.06 / +0.10) that is not
  established: per-cell tests cannot reach significance and the pooled tests sit between p 0.03 and 0.32
  depending on method and pooling.
- Whole-corpus prompting cites more identifiers than top-5 retrieval for Bitwarden (22K-token corpus)
  and not for Mastodon (50K-token corpus). Two projects cannot show that corpus size is the cause.

They do not show:
- That the requirements are correct, relevant or better. Naming an identifier is not a correct
  requirement. The 60-item human review has not started.
- That RAG helps on ordinary stories. All 15 stories were chosen because their answer depends on
  documentation, and the story texts point to "the documented" settings without naming them
  (S2/README.md lines 18 to 19). B-A is close to a manipulation check: arm A can only score through memory.
- That documentation alone causes the B-A gap. B, C and D also received an instruction to cite tokens
  by exact name; A did not.
- That models do not hallucinate identifiers. The metric cannot see invented names.
- Generality beyond 3 projects, 2 models, 5 stories per project. Two of three projects' fact sheets are
  still drafts written the night of the run.

## 11. Commands run (all read-only)

- `sed -n '1458,1700p' NB` ; Read HANDOFF.md 1 to 45 ; `cat -n S2/README.md`
- `find S2 -type f | grep -v review_key` ; python one-liners printing fact-sheet identifiers, record keys, error lines
- `cat -n AN` ; `grep -n ... RUN` ; `sed -n 230,300p RUN` ; `sed -n 340,400p RUN`
- `grep -n "GROUNDED\|PROJECT-SPECIFIC" data/winning_prompts_idea21/*.txt`
- `shasum -a 256 S2/<p>/stories.json` compared with manifest `dataset_sha256`
- python one-liner printing every value in `analysis_2026-11-02.json` and `analysis_pooled_exploratory_2026-11-02.json`
- float-tie check: `wilcoxon(diffs)` = 0.4375 vs `wilcoxon([round(x,10) for x in diffs])` = 0.375 for mastodon qwen3.8 C-B
- recompute script as above

## 12. Findings (summary; details in the structured answer)

- F1 CRITICAL: "≈ 0 invented identifiers" cannot be claimed. The metric only sees real fact-sheet names.
- F2 MAJOR: B-A is confounded by a template difference (citation instruction in B/C/D only).
- F3 MAJOR: pre-registered per-cell tests cannot reach p < 0.05; headline p-values are exploratory pooled, unlabelled in HANDOFF, and the two models' p-values are not independent.
- F4 MAJOR: "C-B not significant" is fragile: exact pooled qwen3.8 p = 0.048; model-averaged pooled p = 0.026. Call it inconclusive.
- F5 MAJOR: outcome measures naming, not correctness; human review not started; EE3 support is partial.
- F6 MAJOR: B-A is close to true by construction (docs-dependent stories, texts that point at "documented" settings).
- F7 MAJOR: 10 of 15 stories DRAFT; fact sheets written about 2 h before the run; frozen subset alone cannot reach p < 0.05.
- F8 MINOR: pooled qwen3.8 B-A p = 0.0006 is a normal-approximation artefact; exact p = 0.000061 for both models.
- F9 MINOR: mastodon qwen3.8 C-B p = 0.44 comes from float noise breaking a true tie; exact is 0.375.
- F10 MINOR: HANDOFF "Extract-then-cite adds +0.06–0.16" omits the negative mastodon gemma4 cell (-0.04).
- F11 MINOR: "depends on corpus size" rests on 2 projects.
- F12 MINOR: substring matching credits some invented longer names; fact sheets include non-identifiers.
- F13 MINOR: pooled JSON has no generating script; README misdescribes the subtraction; sent prompt not stored.
- F14 INFO: all cell rates, contrasts and sup/unsup values reproduce.
- F15 INFO: runs-as-units would inflate p by 30x to 3000x; the project did it right.

## 13. Verdict

The B-A numbers are arithmetically correct and robust to every matching rule I tried: in all 6 cells and
all 15 stories, documentation in the prompt raises the share of requirements that name a documented
project identifier from 0 to 0.10 to 0.30 to 0.61. It must be worded as an identifier-citation effect on
documentation-dependent stories, with the pooled p-values labelled exploratory and the template
difference disclosed. The clause about invented identifiers must be dropped or replaced, and C-B must be
called inconclusive, not null.

## 14. Safe wording (for the thesis)

On 15 user stories chosen because their correct requirements depend on project documentation, giving
the model the project's documentation raised the share of generated requirements that name at least one
documented project identifier from 0.00–0.10 (no documentation) to 0.30–0.61 (retrieved passages), in
all six project-by-model cells. Every one of the 15 stories moved in the same direction for both models.
With five stories per cell the pre-registered per-cell Wilcoxon test cannot fall below p = 0.0625, and
every B-A cell reached that floor; an exploratory test pooled over the 15 stories, added after the
per-cell results were read, gave an exact two-sided p of 0.00006 and a mean gain of 0.46 (95% CI about
0.32 to 0.60). The documentation arms also carried an instruction to cite documented tokens by name, so
the effect is that of documentation plus that instruction. The measure records whether a documented
name appears, not whether the requirement is correct, and it cannot detect invented identifiers; those
questions are left to the blinded human review. Adding an extract-then-cite step changed the rate by
-0.04 to +0.16 per cell, which these data cannot distinguish from zero.
