# The thesis numbers

*Made on 14 November 2026. Method: `thesis/analysis_lock.md`.*

This folder makes one file, `numbers.json`. Each number that the thesis text cites comes from that file.

## Files

| File | What it is | Can you open it now? |
|---|---|---|
| `stats.py` | The one statistics module: the exact Wilcoxon test, Cohen's d_z, the Clopper-Pearson interval, the Fisher test, kappa. It tests itself. | Yes |
| `sections/*.py` | One module for each group of numbers. Each has a function `build()`. | Yes (the code has no result) |
| `build_numbers.py` | Runs each section and writes the output files. | Yes |
| `numbers.json` | All entries, sorted by key. | No: sealed until your review labels are locked |
| `numbers.md` | The same entries as one table for each section. | No: sealed |
| `corrections_to_earlier_documents.md` | Study 2 values in earlier documents that the locked method changes. | No: sealed |
| `build_info.json` | Build time, the git commits of both repositories, the entry count of each section. It has no result. | Yes |
| `sensitivity_generic_names.json` | The 35 generic names that sensitivity row V3 removes (lock 6.3). | Yes |
| `check_numbers.py` | The independent check: it computes each key again with its own code and compares. It prints only counts. | Yes (the code has no result) |
| `check_report.md` | The result of the check: each key, both values and the verdict. | No: sealed |

## The rule for numbers in the text (decision D10)

1. A number reaches the text only through `numbers.json`.
2. In a chapter source, write a number as `{{n:KEY}}`. The build script `thesis/build.py` replaces it with the `display` string of that key.
3. Never type a result into a chapter. A constant that is not a result (for example a threshold) is written as `{{lit:0.85}}`.
4. Order of trust: the raw records, then the analysis JSON (JavaScript Object Notation) files, then `numbers.json`, then a draft.
5. If a key is not in `numbers.json`, the build of the text stops. Do not type the number instead: add the key to a section.

## Entry fields

Each key has one entry with six fields:

| Field | Content |
|---|---|
| `value` | The number, the text or the list, not rounded. |
| `unit` | One of: `fraction`, `percentage points`, `p`, `count`, `seconds`, `tokens`, `text`, `d_z`, `characters`. |
| `display` | The string for the thesis text, rounded by the rules of lock section 3.5. |
| `definition` | One sentence: what the number is. |
| `source` | The files, and the function that computed the value. |
| `status` | One of: `registered`, `exploratory`, `post_hoc`, `sensitivity`, `descriptive`, `corrected`, `fact`. |

Status values:

- `registered`: lab notebook section 14 named this outcome or contrast before the run.
- `exploratory`: added after the results were read (for example the pooled tests). The text must carry that word each time.
- `post_hoc`: the analysis lock names this analysis, but the lock was fixed after these results were read (the tests, the summary counts and the EE1 verdict of the May matrix). The text says this one time in the section that reports them.
- `sensitivity`: a Study 2 sensitivity row of lock section 6 (V1 to V4). It repeats a registered contrast with another match rule or another identifier list. It never replaces the registered row, and it gets no pooled test. The lock added these rows after the Study 2 results were read; the text says this one time in the section that reports them.
- `descriptive`: a count, a mean or a table value with no test.
- `corrected`: a value that replaces an earlier wrong value and is not registered or exploratory. Study 2 uses no entry with this status: its corrected p-values keep the status `registered` or `exploratory`, and their definition points to `corrections_to_earlier_documents.md`.
- `fact`: a fact about the run (a model digest, a time, a setting).

## Rounding of the display string (lock 3.5, decision D11)

- Rates: a percentage with one decimal, for example `46.3%`. The value stays a fraction.
- Differences: percentage points (pp) with one decimal and a sign, for example `+10.4 pp`. The value is in pp.
- p: four decimals, for example `p = 0.3750`. Below 0.0001: `p < 0.0001`.
- When p equals the smallest value that the test can give, the display says so: `p = 0.0625, the smallest value that 5 stories can give`. When a zero difference made n smaller, it says `the smallest value that 4 non-zero differences can give`.
- When all differences are zero: `p = 1.0000, all differences are zero`.
- A pooled Study 2 p ends with `(exploratory, added after the results were read)`.
- d_z and kappa: two decimals. When a function gives no value: `not defined`.

## Key scheme

Keys are lower case, with dots. A key never changes its meaning. The prefix gives the section.

### Study 2 (`sections/study2.py`, prefix `s2.`)

`<model>` is `qwen` (qwen3.8:27b) or `gemma` (gemma4:26b). `<project>` is `mastodon`, `keycloak` or `bitwarden`. `<arm>` is `a`, `b`, `c` or `d`. `<contrast>` is `c_minus_b` (primary), `b_minus_a` or `d_minus_b`.

| Key pattern | What it is |
|---|---|
| `s2.<model>.<project>.rate.<arm>` | Cell rate of the registered outcome (lock 4.5). Keycloak arm D: the text "not run (corpus too large, as registered)". |
| `s2.<model>.<project>.rate_per_story.<arm>` | The 5 story values of the outcome. |
| `s2.<model>.<project>.<contrast>.<field>` | A registered contrast. `<field>` is `mean_pp`, `p`, `p_min`, `dz`, `n_pos`, `n_zero`, `n_neg`, `n_used`, `w_plus`, `w_minus` or `per_story`. Keycloak has no `d_minus_b`. |
| `s2.<model>.pooled.<contrast>.<field>` | The exploratory pooled test of the three projects (15 stories; 10 for `d_minus_b`). |
| `s2.<model>.<project>.n_gen.<arm>`, `.n_req.<arm>`, `.n_err.<arm>`, `.n_retry.<arm>` | Successful generations, requirements, error records after the retry, parse retries. |
| `s2.<model>.<project>.prompt_tokens.<arm>`, `.completion_tokens.<arm>`, `.seconds.<arm>` | Means for one generation. |
| `s2.<model>.<project>.prompt_tokens_per_story.<arm>`, `.seconds_per_story.<arm>` | Story means, to put beside D minus B (lock 5.5). |
| `s2.<model>.<project>.supported.<arm>`, `.absent.<arm>` | Mean distinct fact-sheet names found in, or absent from, the supplied documentation (lock 4.6). The counter cannot measure invented names. |
| `s2.count.<name>` | Counts over all of Study 2 (generations, requirements, parse retries, error records, stories, and so on). |
| `s2.run.<name>` | Run facts from the manifests and records (Ollama version, digests, num_ctx, temperature, repeats, json_mode, start and end times). |
| `s2.sens.<variant>.<model>.<project>.<contrast>.<field>` | A sensitivity row of lock 6.1 to 6.4 (`sections/sensitivity.py`). `<variant>` is `v1` (case-insensitive match), `v2` (whole token), `v3` (V2 without the 35 generic names) or `v4` (corrected key). The fields are those of the registered contrasts. Status `sensitivity`. |
| `s2.sens.<variant>.<model>.<project>.rate.<arm>`, `.rate_per_story.<arm>` | The cell rate and the 5 story values of the outcome under the variant. Status `sensitivity`. |
| `s2.sens.status`, `s2.sens.v3.*`, `s2.sens.v4.*` | Facts: the rows are computed (and the date of the method), the names that V3 removes, the approval and the SHA-256 of the V4 key. |
| `s2.cov.<model>.<project>.<b\|d>.<field>`, `s2.cov.<project>.n_identifiers` | The coverage table of lock 6.5 (no test): identifiers found in the arm B passages and in `corpus_D.txt`, as a count and a share; for B also the stories with no identifier. |
| `s2.open.<model>.<project>.not_found.<arm>` | The open screen of lock 6.6: distinct code-like names that the text search did not find. An upper bound, no test, not a hallucination rate. |
| `s2.open.<project>.pooled_not_found`, `s2.open.pooled_not_found`, `s2.open.<project>.names_screened`, `s2.open.<project>.repo_commit` | Open screen totals with arm and model hidden (the rows of the marking list), the number of names looked up, and the repository commit that the search used. |

### Other sections

- `may.` : the May 2026 matrix, 4 models by 5 projects (`sections/may_matrix.py`). Two kinds of arm mean exist. `may.<model>.<project>.<arm>.<metric>` is the mean over the runs of the pipeline aggregate of each run (all stories of a run together). `may.<model>.<project>.<arm>.<metric>_story_mean` is the mean over the 8 stories of the story values: this is the unit of lock 10.2, and the EE1 description (lock 11.2a, keys `may.ee1.*`) uses it.
- `fact.` : facts about the code, the data and the registration (`sections/facts.py`).
- Later: the blinded review (for example `review.`), Study 2b (`s2b.`) and the threat agent mapping step. Each gets its own section and prefix.

## How to run the build

Run each command from the workspace root (`/Users/georgeg/Documents/Uni Docs/Thesis`):

```bash
P=coded_project/secreqgen/.venv/bin/python
$P thesis/numbers/stats.py               # self-test of the statistics module
$P thesis/numbers/build_numbers.py       # writes numbers.json, numbers.md, build_info.json
```

The build prints only the number of entries of each section. It never prints a value.

Exit codes:

- 0: each expected section (`facts`, `may_matrix`, `study2`, `story_check`, `extras`, `sensitivity`) built.
- 1: a section file is missing, or its import or `build()` failed. The build says which section and why, and it still writes the sections that work.
- 2: two sections give the same key. Nothing is written.

The section `sensitivity` runs many read-only `git grep` searches in the three source repositories (the open screen of lock 6.6). A build takes about 2 minutes 20 seconds on this machine. The check takes about the same time.

## How to check the build

1. Run `stats.py`. It must say that all checks pass.
2. `sections/study2.py` asserts that its cell rates, story values and contrast means equal `study2/analysis_2026-11-02.json`, and that its pooled means equal `study2/analysis_pooled_exploratory_2026-11-02.json` (tolerance 1e-9). If they differ, the build fails with exit code 1. Never change an assertion to make it pass. Find the cause.
3. Run the build two times and compare the hashes. They must be equal, because `numbers.json` and `numbers.md` have no time stamp:

   ```bash
   $P thesis/numbers/build_numbers.py && shasum thesis/numbers/numbers.json
   $P thesis/numbers/build_numbers.py && shasum thesis/numbers/numbers.json
   ```

4. Run `$P thesis/numbers/check_numbers.py`. It computes each key again with independent code: it does not import `stats.py`, the section modules or `analyze_study2.py`. It has its own code for the match rules V1 to V4 and the coverage table. For the open screen (lock 6.6) it imports `scripts/study2_names.py`, because the lock names the functions of that module as the definition of the screen; the check has its own code for the prompt test and the counts. It uses exact fractions, so a zero and a tie are exact. On screen it prints only "checked N keys: N ok, M differ, K not checkable". The details go to `check_report.md` (sealed). Exit code 1 means that a key differs: find which side is wrong in the raw records.

## How to add a section

1. Make a new file `sections/<name>.py`. A file name that starts with `_` is ignored.
2. Give it a function `build()` that returns a dict: key to entry, with the six fields above.
3. Read files only. Print nothing. Do not write a file. Use `stats.py` for each test, interval and effect size.
4. Use a new key prefix. A key that two sections give stops the build.
5. If the thesis needs the section, add its name to `EXPECTED` in `build_numbers.py`. Then a missing or failed section gives exit code 1.
6. Run the build and the check.
