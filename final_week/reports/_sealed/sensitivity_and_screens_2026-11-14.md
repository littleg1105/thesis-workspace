SEALED: do not open this file before the 60 review labels are locked (rule 1 of MASTER_PLAN_2026-11-14.md). Its section "Results (sealed)" points to Study 2 results.

# Study 2: sensitivity rows, coverage table and open screen

*Made on 14 November 2026 by the builder step of the numbers workflow. Method: `thesis/analysis_lock.md`, section 6 (points 1 to 6), with section 4. Code: `thesis/numbers/sections/sensitivity.py`.*

## 1. What changed

| File | Change |
|---|---|
| `thesis/numbers/sections/sensitivity.py` | New section module. It gives 952 entries. |
| `thesis/numbers/build_numbers.py` | `sensitivity` is added to `EXPECTED`. The status `sensitivity` is added to `STATUSES`. |
| `thesis/numbers/sections/study2.py` | The placeholder `s2.sens.status` is removed, because the new module gives the real entry. The docstring points to the new module. No other line changed. |
| `thesis/numbers/README.md` | The status `sensitivity`, the new key patterns, the expected sections and the build time. |
| `numbers.json`, `numbers.md`, `build_info.json`, `check_report.md` | Rebuilt. |

Not changed: `stats.py` (SHA-256 c965f8d9b0cf60bc1614e18f6e3e0161f77ef56f0cc1c5f7e41b933dd7978f2c before and after; its self-test passes with 711 checks), `check_numbers.py`, and each file under `coded_project/`.

The new section has 952 entries. 951 are new keys. One, `s2.sens.status`, replaces the placeholder of the same name. `numbers.json` now has 3,135 entries (before: 2,184).

| Key group | Entries | Status |
|---|---|---|
| `s2.sens.v1.<model>.<project>.*` (44 rate keys, 176 contrast fields) | 220 | sensitivity |
| `s2.sens.v2.<model>.<project>.*` | 220 | sensitivity |
| `s2.sens.v3.<model>.<project>.*` | 220 | sensitivity |
| `s2.sens.v4.<model>.<project>.*` | 220 | sensitivity |
| `s2.sens.status`, `s2.sens.v3.identifiers_removed`, `s2.sens.v3.stories_changed`, `s2.sens.v4.status`, `s2.sens.v4.key_sha256` | 5 | fact |
| `s2.cov.*` | 35 | descriptive (the 3 `n_identifiers` keys: fact) |
| `s2.open.*` | 32 | descriptive (the 3 `repo_commit` keys: fact) |

Totals by status: 880 sensitivity, 61 descriptive, 11 fact.

## 2. The tables and how each is computed

### 2.1 Sensitivity rows V1 to V4 (lock 6.1 to 6.4)

The registered analyzer `coded_project/secreqgen/scripts/analyze_study2.py` (function `analyze`) computes the outcome. For each row, the module loads a separate copy of that file. In the copy it replaces only two functions: `found` (the match rule) and, for V3 and V4, `load_project` (the identifier lists). `analyze` calls `found` for all three searches of lock section 4: the requirement text, the non-documentation prompt and the supplied documentation. So each row uses its rule for all three searches. The file itself does not change. The copy that `study2.py` uses is a different module object, so the registered rows do not change.

| Row | Match rule | Identifier lists |
|---|---|---|
| V1 | Case-insensitive substring | As run |
| V2 | Whole token (lock 6.2), with the exception for an identifier that ends in `_` (only `OIDC_`) | As run |
| V3 | As V2 | As run, without the 35 names of `thesis/numbers/sensitivity_generic_names.json` |
| V4 | Registered (case-sensitive substring) | Corrected: the `remove_identifiers` of `key_changes_v4.json` (codes E1 and E2) are removed, and its `add_identifiers` (code E3) are added. The field `no_credit_already` (code E5) is not used, because E4 to E6 do not change the key. |

The V2 rule in detail: when the identifier starts with a character of `[A-Za-z0-9_-]`, the character just before the match must not be such a character. When it ends with such a character, the character just after the match must not be one. `OIDC_` gets no check at its end. The code asserts that `OIDC_` is the only identifier that ends in `_`.

The V4 condition: the approval file exists (approved 2026-11-14T19:25:56+02:00), so V4 is delivered (key `s2.sens.v4.status`). The key file has SHA-256 ffaa6746108c0bf732eefef93dad7c14a62a94b8904c95b8b3f3bd0b93a7cc3b. It is the file of commit 6a75033 (19:26:45 +0200). The module stores this hash and stops when the file differs. I found no separate SHA-256 record of this file in `thesis/evidence/`.

For each row, model and project, the keys are:

- for each arm, the cell rate (`rate.<arm>`) and the story values (`rate_per_story.<arm>`);
- for each contrast, in the order C minus B, B minus A, D minus B (Keycloak has no D), the fields of the registered rows: `mean_pp`, `p`, `p_min`, `dz`, `n_pos`, `n_zero`, `n_neg`, `n_used`, `w_plus`, `w_minus`, `per_story`.

The test and the effect sizes come from `stats.wilcoxon_exact` and `stats.cohen_dz`. The display strings come from the functions of `study2.py`, so the rounding is the same as in the registered rows. There is no pooled test (lock 6).

### 2.2 Coverage table (lock 6.5)

For each project and model, the table counts the fact-sheet identifiers (as run, registered match) that the arm B passages of their story contain, summed over the 5 stories (`s2.cov.<model>.<project>.b.n_found`). It also gives this count as a share of all identifiers of the 5 stories (`.b.share`; the denominator is `s2.cov.<project>.n_identifiers`). The same is computed for `corpus_D.txt` where arm D ran (`.d.n_found`, `.d.share`; Mastodon and Bitwarden). For arm B it also gives the stories with no identifier in their passages (`.b.n_stories_none`, `.b.stories_none`). The passage text comes from `analyze_study2.doc_context_for`, so it is the text that arm B received. No test.

The arm B part repeats `s2.summary.coverage_b.*` of `extras.py`. The 24 shared values are equal.

### 2.3 Open screen (lock 6.6)

The screen reads each kept successful record (the last line for each story, arm and run, with no error record) and each requirement in it. In the shown text of the requirement (`requirement_text`, so without `source_references`), `study2_names.extract_names` finds the code-like names, with the documentation vocabulary of `ProjectSources`. A name is "not found" when both of these are true:

- `ProjectSources.lookup(name, story_id, use_frozen=True)` gives "not found";
- `whole_rx(name)` does not match the non-documentation prompt of its record (`prompt_system` plus `prompt_user_non_doc`).

The lookup searches the `*.md` files and the file names of the documentation folder, the system description, the stored passages of the story (both models), and the tracked file contents and file names of the source repository (`git grep`, `git ls-files`). It is case-sensitive, and it also tries the name without leading dashes.

Keys:

- `s2.open.<model>.<project>.not_found.<arm>`: the distinct "not found" names;
- `s2.open.<project>.pooled_not_found` and `s2.open.pooled_not_found`: pooled, with arm and model hidden (the rows of the marking list);
- `s2.open.<project>.names_screened`: the distinct names that were looked up, pooled;
- `s2.open.<project>.repo_commit`: the commit of the repository that was searched.

The screen gives an upper bound and gets no test. It is not a hallucination rate. Repository commits searched: mastodon 4bae3da85c8ee935539aacc92429bdb55aaf145e, keycloak b567372d2070f1a05017a0739132749df18755f2, bitwarden-server f82552fba93a9a68f7cf71f2d54f72d6bfce4ad1.

### 2.4 Names list for marking

`final_week/reports/_sealed/open_screen_names_to_mark.csv` has one row for each distinct (project, name) that is "not found" in one or more arms or models. Its columns are project, name, mark and note. Mark and note are empty. The rows are sorted by project, then by name. The file has no arm, no model and no count for an arm. To make it again, run `coded_project/secreqgen/.venv/bin/python thesis/numbers/sections/sensitivity.py --names-csv <path>`.

## 3. Choices that the lock left open

Each choice is marked CHOICE in the code. A dated line in lock section 12 must name them before a result is read.

| Code | Where | Choice | Other option |
|---|---|---|---|
| C1 | V1 | Both texts are lowered with `str.lower()`, then a substring test is made. | `str.casefold()`, or lowering only A-Z |
| C2 | Open screen, prompt test | `whole_rx` of `study2_names.py`, on the name as written, against `prompt_system` + `prompt_user_non_doc` | A plain substring test, the V2 rule, or also the form without dashes |
| C3 | Open screen, counting | A name counts for a cell when at least one of its occurrences there is not found. | All occurrences not found, or (story, name) pairs |
| C4 | Open screen, totals | Totals only with arm and model hidden (the pooled counts and `names_screened`) | Totals for each model over arms, or for each arm over models or projects |
| C5 | Coverage | The stories with no identifier are given for the arm B passages only. | Also for `corpus_D.txt` |
| C6 | Coverage | The as-run identifier lists. The denominator counts distinct identifiers. | The V4 lists |
| C7 | Marking list | Python string order on (project, name) | A case-insensitive order, or the thesis project order |
| C8 | Open screen, records | Only the kept successful records (lock 4.1) | All record lines |
| C9 | V3 | Removal by exact string equality, from the as-run lists | Case-insensitive removal, or V3 on the V4 lists |
| C10 | Variant keys | The outcome and the contrasts only. The supported and absent counts are not keys. | Add supported and absent for each variant |

Proposed text for the dated line:

> 14 November 2026 (the commit gives the time), before any review label and before any value of section 6 is read. Section 6: the details that the lock left open, as `thesis/numbers/sections/sensitivity.py` implements them (each is marked CHOICE in the code): V1 lowers both texts with `str.lower`; V3 removes a name only where an identifier is equal to it, from the as-run lists; the coverage table uses the as-run lists and gives the stories with no identifier for the arm B passages only; the open screen screens the requirements of the kept successful records, tests the prompt with `whole_rx` of `study2_names.py` on the name as written, counts a name for a cell when one of its occurrences there is not found, and gives totals only with arm and model hidden; the variant rows report the outcome and the three contrasts, not the supported and absent counts; the marking list is in Python string order. Reason: the builder had to fix these details to compute the rows. No value of the rows, the coverage table or the open-screen counts was read to make them.

## 4. Checks

1. The harness: a copy of the analyzer with no replacement gives each story value of `analysis_2026-11-02.json` (tolerance 1e-9). `build()` asserts this.
2. V4: each story with no key change keeps its registered story values. V3: each story with none of the 35 names keeps its V2 story values. `build()` asserts both.
3. A separate recomputation in the scratch folder, which does not use the analyzer, compared the story values, cell rates, contrast means and sign counts of the four rows, and the coverage counts: 666 ok, 0 differ. 12 of 12 test cases of the token rule pass.
4. Two builds give the same `numbers.json` (sha1 43e9408d9820bf1146943bcb897b43592c46f267). The number of parallel lookup workers (8 or 4) does not change the result.
5. `check_numbers.py`: checked 3,135 keys: 2,183 ok, 0 differ, 952 not checkable. The 951 new keys have no definition in the check yet, and `s2.sens.status` is in its list of keys that cannot be checked.
6. `stats.py`: the self-test passes (711 checks), and its SHA-256 did not change.
7. Each new key has the status sensitivity, descriptive or fact. No display string or definition has an em-dash.

## 5. Points to know

- Arm C token list: a name that only the Stage-A token list gave to arm C, and that no searched source holds, counts as "not found". The search list of lock 6.6 does not include the token list.
- The open screen does not leave out fact-sheet names, because the lock does not say to.
- The open screen depends on the state of the three repositories. Their commits are keys.
- `scripts/study2_names.py` is not tracked in the secreqgen repository. Its SHA-256 is 67cbcf47037f4979badf1e7f89a52ccab87e91d0b9d4f8c077f606b60acd0aff. `analyze_study2.py` has SHA-256 78e613b45b7d0c6310f8243a4f780e743e2f2025b82eb23790b237140df886d2.
- One build takes about 2 minutes 20 seconds. The open screen (`git grep`) takes nearly all of it.
- During this work, another process changed `coded_project/secreqgen/src/secreqgen/retrieval/retriever.py` (at 21:32) and two files in `study2/review_v2/`. Because of this, 3 keys of `facts.py` changed in the rebuild: `fact.threshold.retriever_class_default` and the source line numbers of two `fact.retriever.*` keys. The check reports them as ok. This module did not cause the change.

## Results (sealed)

The values are not in this report, so that no result passes through the answer of the builder (rule 1 of the workflow). To make the tables, run the commands below from the workspace root. They read `numbers.json`, write the file into this sealed folder and print only a count of rows.

```bash
P=coded_project/secreqgen/.venv/bin/python
$P thesis/numbers/build_numbers.py
$P thesis/numbers/sections/sensitivity.py --tables final_week/reports/_sealed/sensitivity_tables_2026-11-14.md
```

The file has these tables:

- for each row V1 to V4, a table of the contrasts (model, project, contrast, mean in pp, p, d_z, the counts of positive, zero and negative differences, and the registered mean beside it), and a table of the cell rates by arm;
- the coverage table;
- the open screen table by model, project and arm;
- the pooled counts of the open screen.

Each cell of these tables is the display string of a key in `thesis/numbers/numbers.json`.
