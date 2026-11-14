# The thesis folder

*Made on 14 November 2026 (Day 0 of `MASTER_PLAN_2026-11-14.md`).*

## Files that you must not open before your review labels are locked

These files contain results of Study 2:

- `numbers/numbers.json`, `numbers/numbers.md`, `numbers/check_report.md`, `numbers/corrections_to_earlier_documents.md`
- `wording/safe_wording.md`, `wording/banned_claims.md`, `wording/banned_patterns.json`
- `build/` (the built text), and each chapter file that has a number above 6.4 in its name

You can open all other files at any time.

## What is here

| Path | What it is |
|---|---|
| `outline.md` | The proposed sections of each chapter. It needs your approval. |
| `analysis_lock.md` | The one method for each calculation. It has no result. It is fixed before any results text exists. |
| `numbers/stats.py` | The one statistics module (exact Wilcoxon test, effect size, intervals, Fisher test, kappa). It tests itself. |
| `numbers/build_numbers.py` | Makes `numbers.json` and `numbers.md` from the raw records. |
| `numbers/check_numbers.py` | Calculates each number again with independent code and compares. |
| `numbers/sections/` | One module for each group of numbers: Study 2, the May table, facts. |
| `wording/` | The sentences that the thesis can say, the claims that it must never make, and the patterns that the build script searches for. |
| `build.py` | Puts the numbers into the chapter text, checks the text, and makes the Word file. |
| `templates/ieee.csl` | The IEEE citation style. |
| `evidence/` | Logs of test runs. |
| `tools/make_authorship_log.py` | Makes `authorship_log.md` from the commit history. |
| `chapters/` | The chapter sources. They are made after you approve the outline. |

## The rules of this folder

1. **Order of trust:** the raw records, then the analysis JSON files, then `numbers.json`, then a draft.
2. **No typed result in a chapter.** A result is written as a key: `{{n:KEY}}`. The build script replaces it with the value. A constant that is not a result is written as `{{lit:0.85}}`.
3. **A different model checks each AI draft** before you read it.
4. **Each AI draft and each of your changes is a separate commit.** The first word of the commit message says who made the content:

   | Tag | Meaning |
   |---|---|
   | `[AI-draft:model]` | An AI model wrote a first draft. |
   | `[AI-check:model]` | A different AI model checked a draft and corrected it. |
   | `[AI-fix:model]` | An AI model corrected what you marked. |
   | `[author]` | Your own changes. |
   | `[tool]` | Scripts, numbers, templates. No thesis text. |

5. **The AI commits in this folder but does not push.** A push needs your word.

## Commands

Run each command from the workspace root.

```bash
P=coded_project/secreqgen/.venv/bin/python
$P thesis/numbers/stats.py            # self-test of the statistics module
$P thesis/numbers/build_numbers.py    # make numbers.json (prints counts only)
$P thesis/numbers/check_numbers.py    # independent check (prints counts only)
$P thesis/build.py --check            # check the chapter text
$P thesis/build.py                    # check, then make build/body.docx
$P thesis/tools/make_authorship_log.py
```
