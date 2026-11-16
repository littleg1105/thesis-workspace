# Study 2 instrument audit (confounds, leakage, deviations)

Auditor: independent agent, 2026-11-14. Read-only. No model calls. `review_key.json` was not opened, and no item-to-arm mapping was derived.

Abbreviations: NB = `coded_project/secreqgen/docs/RAG_ABLATION_LAB_NOTEBOOK.md`; S2 = `coded_project/real_test_cases/study2`; RS = `coded_project/secreqgen/scripts/run_study2.py`; AN = `coded_project/secreqgen/scripts/analyze_study2.py`; TPL = `coded_project/secreqgen/data/winning_prompts_idea21/`. All paths are under `/Users/georgeg/Documents/Uni Docs/Thesis/`.

## Verdict

No CRITICAL defect. The instrument carries a narrow claim: with the project documentation in the prompt, both models reproduce documented project identifiers that they almost never produce without it (B - A), and they invent almost none. Extract-then-cite adds little (C - B, the primary contrast, is null).

The instrument does NOT carry these claims as written in NB §13 to §15:
1. "The arms differ only in the project information supplied." False: arms B, C and D also get extra instructions to use and cite the documentation (F1, F2).
2. "Documentation makes requirements better or correct." The metric counts verbatim copies of strings that were taken from the same documents (F3). Correctness needs the human review.
3. "The human review is blinded to arm." The sheet format shows the arm (F4).
4. The headline p-values (0.0001, 0.0006) are exploratory and post hoc. The registered primary contrast is null (F5).

My recomputation reproduces every number in the §15 tables exactly. The B - A direction survives word-boundary matching and the removal of 39 generic or short identifiers (F10).

## Commands run (main ones)

- `git -C coded_project/secreqgen log --format="%h %ad %s" --date=iso -12` and `git show --stat` for 4ca9166, 70805e2, 41c56d0. The working tree of secreqgen was clean.
- `git -C coded_project/secreqgen show 70805e2 -- docs/RAG_ABLATION_LAB_NOTEBOOK.md` (the §14 addendum is in this commit, 02:25:43).
- `diff TPL/zero_shot_user_prompt.txt TPL/rag_user_prompt.txt`
- Prompt reconstruction for MT-ADV-002 (qwen3.8) with `SecurityRequirementsPromptBuilder` and the frozen context. The reconstructed arm A prompt equals the stored `prompt_user_non_doc`. The B prompt with empty context equals the stored B non-doc prompt. The system prompt is identical across all records.
- Independent re-scorer: `/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/recheck.py` (`python3 -I recheck.py "" sub --detail`; `python3 -I recheck.py "" wb`; `python3 -I recheck.py "<exclusion list>" sub`).
- Per-arm token, retry and duplicate summaries over every `records.jsonl`; a comparison of the frozen retrieval across models; checks that fact-sheet identifiers occur in each corpus; marker counts in `review_sheet.md`.

## (a) Arm symmetry

- All arms use `PROMPTS_DIR = TPL` (RS:73, RS:224). Arm A uses `zero_shot_user_prompt.txt`. Arms B, C and D use `rag_user_prompt.txt`. The system prompt `system_prompt.txt` is shared, including its "GROUNDED CITATION RULE" (TPL/system_prompt.txt:17-21).
- The exemplars are byte-identical in both templates. Both templates set the same budget, "Generate 4-6 requirements" (rag:176, zero-shot equivalent). The output format and JSON schema are the same.
- The differences between A and B, apart from the documentation block, are 28 changed lines in the reconstructed prompt:
  - rag:162 adds "Prioritize requirements that are supported by the Project Security Documentation above."
  - rag:164-169 adds a GROUNDED-CITATION INSTRUCTIONS block: "EVERY requirement MUST cite AT LEAST ONE token from that list BY ITS EXACT NAME".
  - rag:172-174 adds "FIRST, derive requirements from the security documentation above... THEN, supplement with OWASP ASVS".
  - rag:144-146 adds "You MUST reference this documentation".
- B vs C: the only difference is the token section that `Idea21Generator._format_token_section` prepends (grounded_citation.py:283-301). It adds 8 lines, including its own "EVERY requirement MUST cite AT LEAST ONE of these tokens".
- B carries the rag:165 instruction, which refers to a "## PROJECT-SPECIFIC TOKENS (CITE BY NAME)" section "above". That section does not exist in arm B.
- D uses the same template as B, with the whole Markdown corpus as the context. D gets no code-search hits.

## (b) Leakage

- No fact-sheet identifier occurs in the system prompt, the templates, the system_context YAML, the Stage-A extractor prompt or the code-agent prompt. A grep of `grounded_citation.py` and `run_cross_family_winning_config.py` against every fact-sheet identifier found hits only in a code comment (grounded_citation.py:40).
- The only template hit is `strict` (KC-S2-005). It comes from the exemplar phrase "strict regex" (rag:115). It is subtracted in every arm.
- Story text: the Mastodon stories name 7 fact-sheet identifiers: `@uid@`, `CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED`, `LIMITED_FEDERATION_MODE`, `S3_ALIAS_HOST`, `S3_HOSTNAME`, `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` and `followers_synchronization`. AN subtracts them (AN:133). The Keycloak and Bitwarden stories name none.
- The S2 README says "Story texts deliberately avoid the identifiers". That is false for Mastodon. The README also says the analyzer subtracts "anything present in the full rendered prompt". In fact AN subtracts only the non-documentation prompt (`prompt_system` + `prompt_user_non_doc`, AN:133). If it subtracted the full prompt, B would score zero.
- Retrieval and the code agent use only id, title, story and acceptance criteria (RS:165-168; run_cross_family_winning_config.py:261-266). Neither uses the fact sheet.
- The Mastodon story wording does steer retrieval. For example, the agent greps for 'LIMITED_FEDERATION_MODE' because the story names it.
- Can a leaked identifier still be counted? Only if a future prompt change adds it without the record storing it. The records store the non-doc prompt verbatim, so the subtraction is complete for A, B and D. In C, the token list is treated as documentation (AN:63-64), which is correct because its tokens are verbatim from the passages (grounded_citation.py:272-278).

## (c) Circularity

- Authorship: corrections.md:7 says the ten Keycloak and Bitwarden stories were "drafted for George's review" by AI. The root commit 75243c4 (2026-11-02 00:35:48) is co-authored by Claude Fable. The Mastodon fact sheets are "derived from ground_truth.json and the §11/§12 vocabulary" (S2/mastodon/stories.json `status`).
- Source: every `source_files` entry is a file in the indexed `docs_dir`. Fact-sheet identifiers found verbatim in the corpus: Mastodon 26/30, Keycloak 65/66, Bitwarden 71/71.
- Four Mastodon identifiers are not in the corpus: `CAS_DISPLAYNAME_KEY`, `OIDC_`, `followers_synchronisation` and `/api/v1/follows/synchronize`. The last two were part of the leaked §12 vocabulary (NB:1317-1318).
- Consequence: the outcome counts the copy-through of strings that the B, C and D prompts contain. B - A > 0 is close to guaranteed whenever retrieval finds the right page. It shows delivery and use of documentation, not the correctness or security value of the requirements.
- The selection of documentation-dependent stories is stated as the scope (NB:1382-1386), but nowhere as a limitation. The only limitation sentence in §14 and §15 is the one about a single reviewer (NB:1428-1429).

## (d) Frozen retrieval

- Within a model, B and C use the same frozen context in every run. Each arm has 5 distinct `doc_context_sha256` values, one per story, in every cell.
- No context is a fallback. The minimum context length is 3,723 chars.
- The 8 code-agent hits per story are fetched once per story, but the extractor re-runs every time. The arm C token list differs between runs in 20 of the 30 story-cells (only 10 of 30 are identical across the 3 runs). `doc_context_sha256` for C covers the passages only.
- Across models the contexts differ. `Idea19Retriever` interleaves doc and code chunks and caps the result at 8 (run_cross_family_winning_config.py:268-276). The other-family agent returns a different number of code hits, so the qwen3.8 generator got 5 doc chunks in 10 stories and the gemma4 generator got 4. The doc-chunk text is identical across models in only 5 of 15 stories.
- Within-model contrasts are unaffected. Cross-model statements ("citation rates are similar", NB:1527-1528) are confounded.
- §15 Reading 4 calls B "top-5 retrieval". In fact B gets 4 or 5 doc chunks plus 1 to 5 one-line grep hits.
- The `n_code_chunks_guess` field is always 0. RS:309 tests for "code" in the metadata, but the agent chunks carry `agent_source`.

## (e) Arm D

- Real prompt tokens (Ollama `prompt_eval_count`): Mastodon 55,181 to 57,935; Bitwarden 27,474 to 28,418. num_ctx_D is 98,304, so nothing was truncated.
- A, B and C peak at 7,990 tokens against num_ctx 16,384.
- The highest completion is 3,839 tokens against `num_predict` 4,096. The client never checks `done_reason` (llm_client.py:252-272), but no output came near the limit.
- The fit check uses bytes/4 (RS:97-100, RS:230). That underestimates by about 14% (Mastodon: estimate 50,612, real 57.9K).
- Keycloak: the estimate was 132,508 tokens, more than 98,304, so D was skipped. This is stated in §14 (NB:1395-1398), in §15(d) (NB:1536) and in the manifest `arm_D_skipped_reason`.

## (f) Execution deviations

| item | evidence | recorded before results? | bias risk |
|---|---|---|---|
| JSON mode off | commit 70805e2 at 02:25:43; first manifest `started_at` 02:25:59 | yes; the addendum is mislabelled "2026-11-03" (corrections.md:43) | low; applies to all arms |
| parse retries | 9 gemma4 records needed 2 or 3 calls inside the generator (6 of them in arm A); 1 hard failure (KC-S2-003 B run 2, 05:04) re-run at 06:52 | §15 reports only the hard failure; the addendum promised "JSON failure counts are reported" | low |
| seed | none sent (llm_client.py:199-221); temperature 0.1 | not stated | low; results not bit-reproducible |
| cell order | arm-major A, B, C, D within each (project, model) (RS:349); projects in sequence | not stated | low; arm is confounded with time |
| digests | pinned in every manifest `ollama.digests` (qwen3.8 47951e4a..., gemma4 48eb98ec...) | yes | none |
| DRAFT stories | KC and BW `status` "DRAFT 2026-11-02"; manifest `dataset_sha256` matches the current files | recorded only in §15(b), in the same commit as the results (41c56d0, 06:55:47) | medium; see F6 |
| pooled analysis | §15(c) says it was added after reading the per-project results; no script in the repo writes `analysis_pooled_exploratory_2026-11-02.json` | after results; disclosed | framing only |
| manifest overwrite | the Keycloak gemma4 manifest shows 06:52:08 to 06:52:36 (the retry); the main-run start is lost | n/a | none |
| analyzer change after results | 41c56d0 adds "keep last line per key" (AN:119-126) | after the run; only affects the retried record | none |

## (g) Blinding of the human review

- `build_study2_review_sheet.py:131-139` prints an arm-specific documentation block for each item:
  - arm C: "EXTRACTED TOKEN LIST GIVEN TO THE GENERATOR: ..." above the passages;
  - arm B: the passages alone;
  - arm D: "the project's entire documentation set (`corpus_D.txt`...)";
  - arm A: "none".
- Aggregate marker counts in `review_sheet.md`: token-list marker 16, "none" 17, "entire documentation set" 11, details blocks 32 (16 + 16). They match the quotas. So the arm of every item can be read off the sheet. This follows from the §14 protocol itself, which requires showing "the documentation the model was given" (NB:1425-1426).
- There is a second cue. Arm C was told that every requirement must cite a listed token, which gives its items a distinct citation style.
- The model is not shown directly, but code-hit patterns in the passages could hint at it.
- Sampling (builder:64-96): stratified by (project, arm) as registered, balanced over models, then stories. There are 11 cells and quota 60/11, so 5 cells get 6 items and the rest get 5. Per arm, worked out from the code: A 17, B 16, C 16, D 11. The final order is shuffled with seed 20261102. Item ids R01 to R60 follow the shuffled order and carry no arm information.
- Both label files are empty: `awk` found no filled label rows.
- The author is one of the two reviewers.

## (h) Pre-registration

- §14 was committed in 4ca9166 at 2026-11-02 00:35:45. The dataset was committed in root 75243c4 at 00:35:48. The first full run started at 02:25:59. So the registration came before the run. "Pre-registered" means an internal notebook entry only (corrections.md:42).
- §15 puts C - B in the first column of both tables. But the "Reading" leads with B - A, "Documentation access is the effect" (NB:1508), and the bold p-values are the exploratory pooled ones (NB:1504-1505).
- The registered per-project design cannot reach p < 0.05: with n = 5, the minimum two-sided Wilcoxon p is 0.0625 (NB:1488).

## Recomputed

| quantity | documented | recomputed | match |
|---|---|---|---|
| A/B/C/D means, all 6 cells | NB:1480-1485 | identical to 2 d.p. | yes |
| C - B, B - A, D - B mean and d_z, 6 cells | NB:1492-1497 | identical | yes |
| B - A positive stories | 30/30 | 30/30 (15 stories x 2 models; not 30 independent units) | yes |
| pooled B - A p (qwen3.8) | 0.0006 | 0.00065 by scipy normal approximation with ties; the exact sign test for 15/15 gives 6.1e-5, the same as gemma4 | inconsistent method |
| B - A, word-boundary matching | n/a | +0.30 to +0.54, all cells 5/5 positive | robust |
| B - A, 39 generic/short identifiers removed | n/a | +0.27 to +0.42; Mastodon 4+/0-/1 tie | robust |
| C - B, generic identifiers removed | n/a | -0.02 to +0.18 | still null |
| max prompt tokens D | <98,304 | 57,935 | no truncation |
| retrieval fallbacks | none | min 3,723 chars | yes |
| hard JSON failures | 1 | 1 hard; 9 soft retries not reported | partial |

## Findings

| id | sev | title | hours (author / machine) |
|---|---|---|---|
| F1 | MAJOR | A vs B/C/D differ in instructions, not only documentation | 1 / 0 (optional control 0.5 / 1.5) |
| F2 | MAJOR | Arm B carries an orphan "cite the token list" instruction | 0.5 / 0 |
| F3 | MAJOR | Outcome is copy-through of identifiers drafted from the retrieved corpus; doc-dependent selection not stated as a limit | 1.5 / 0 |
| F4 | MAJOR | Review sheet reveals arm through the documentation block | 2 / 0 |
| F5 | MAJOR | Primary C - B is null; reading leads with secondary B - A and post-hoc pooled p | 1 / 0 |
| F6 | MAJOR | DRAFT fact sheets are the scoring key; edits after results give researcher freedom | 1 / 0 |
| F7 | MINOR | Frozen retrieval is identical within model, differs across models; C token list re-extracted each run | 0.5 / 0 |
| F8 | INFO | Arm D: no truncation; Keycloak skip stated | 0.25 / 0 |
| F9 | MINOR | Soft JSON retries unreported; no seed; arm-major order; date slips | 0.5 / 0 |
| F10 | MINOR | Substring matching and generic identifiers in fact sheets; B - A robust under sensitivity | 1 / 0 |
| F11 | MINOR | README wording wrong (story texts, "full rendered prompt"); Mastodon stories name identifiers | 0.5 / 0 |
| F12 | MINOR | Review sample per arm is 11 to 17 items; author is a reviewer | 0.5 / 0 |
| F13 | INFO | Pre-registration committed before the run; internal only | 0 / 0 |
| F14 | MINOR | "30 pairs" are 15 stories x 2 models; pooled p method inconsistent; pooled script not committed | 0.5 / 0 |

## Safe wording for the thesis

1. "Arms B, C and D used a template that adds instructions to prioritise and cite the supplied documentation; arm A had no documentation and no such instructions. The B - A contrast therefore measures documentation together with the instruction to use it."
2. "In arm B the template still contained the citation instruction that refers to a token list; only arm C received that list. C - B isolates the token list."
3. "The fact sheets were drafted with AI assistance from the same documentation files that the retriever indexes. The primary outcome counts verbatim use of documented identifiers. It measures whether documentation reaches and is used in the output, not whether the requirements are correct."
4. "The fifteen stories were chosen because their correct requirements depend on project documentation. The results do not estimate the effect of retrieval on typical user stories."
5. "The pre-registered primary contrast, C - B, was not significant in any cell. The B - A effect is a secondary contrast. The pooled p-values are exploratory and were added after the per-project results were read."
6. "With five stories per cell, no per-cell test can reach p < 0.05; per-cell results are reported as effect sizes and sign counts."
7. "The Keycloak and Bitwarden stories were run before their review was complete; the as-run versions (hashes in the manifests) are the scoring key."
8. "Within a model, arms B and C received identical passages. Across models the passages differ slightly, because the code-search agent is the other model; we do not compare models."
9. "The reviewers saw the documentation each generator received, so the review was not blind to arm." (Use this if the sheet is not rebuilt.)
10. "Structured JSON output was unavailable on the runtime used; all arms relied on prompt-only JSON with up to three parse attempts."
