SEALED: do not open this file before the 60 review labels are locked (rule 1 of MASTER_PLAN_2026-11-14.md). It holds Study 2 results.

# Corrections to earlier documents (Study 2)

*Made on 14 November 2026 by an AI agent. Method: `thesis/analysis_lock.md`.*

## 1. What this file is

This file lists each Study 2 value that an earlier document gives and that the locked method changes. The earlier documents are:

- `NB`: `coded_project/secreqgen/docs/RAG_ABLATION_LAB_NOTEBOOK.md`, section 15 (lines 1458 to 1541).
- `HO`: `coded_project/secreqgen/docs/HANDOFF.md`, top section (lines 9 to 20).
- `AJ`: `coded_project/real_test_cases/study2/analysis_2026-11-02.json`.
- `PJ`: `coded_project/real_test_cases/study2/analysis_pooled_exploratory_2026-11-02.json`.

Do not change these four files. The thesis takes its values from `thesis/numbers/numbers.json` only (decision D10).

## 2. How the values were checked

1. `thesis/numbers/sections/study2.py` reads the raw records (`records.jsonl`) of the six cells. It computes the outcome with the function `analyze()` of the registered analyzer `scripts/analyze_study2.py`.
2. It asserts that each cell rate, each story value and each contrast mean equals AJ, and that each pooled mean equals PJ, with a tolerance of 1e-9. All assertions pass. So the outcome itself did not change.
3. It computes each p-value again with `thesis/numbers/stats.py`, function `wilcoxon_exact`: exact two-sided test, zero differences dropped, mean ranks for ties, two values closer than 1e-9 count as equal.
4. I compared each p-value of AJ and PJ with the exact value. I did not copy the audit `opus_study2_numbers.md`. The audit names three p-values. My check finds six p-values that change (section 3). The audit table also shows the other three exact values, but it marks them as a match with the notebook.

Abbreviations: pp = percentage points (100 times the difference of two rates). C-B = arm C minus arm B (primary contrast). B-A and D-B are the secondary contrasts. "Pooled" = the three projects of one model together (15 stories, or 10 for D-B). The pooled tests are exploratory: they were added after the results were read.

## 3. p-values that change

The old values come from `scipy.stats.wilcoxon` with its default settings, applied to unrounded floating-point differences. This gives two kinds of error:

- **Broken tie.** Two story differences that are equal (for example 1/6 and -1/6) differ by about 1e-16 because of floating-point arithmetic. scipy ranks them as two different values. The exact test gives them the same mean rank.
- **Normal approximation.** When scipy finds tied values that are exactly equal, its default method does not use the exact distribution. The value then equals what scipy gives with `method="approx"`.

| # | Contrast | Old value and where it is written | New value (locked method) | Cause |
|---|---|---|---|---|
| 1 | qwen3.8, Mastodon, C-B (registered, primary) | 0.4375: AJ line 302. "p = 0.44": NB line 1493. | p = 0.3750 | Broken tie: two absolute differences of 1/6 differ by 8.3e-17. |
| 2 | gemma4, pooled, C-B (exploratory) | 0.3202: PJ line 9. "p = 0.32": NB line 1504 and NB line 1520. | p = 0.2657 | Normal approximation (old value equals scipy `method="approx"`). |
| 3 | gemma4, pooled, D-B (exploratory) | 0.2754: PJ line 59. "p = 0.28": NB line 1504. | p = 0.2871 | Broken tie: two absolute differences of 0.25 differ by 5.6e-17. |
| 4 | qwen3.8, pooled, C-B (exploratory) | 0.0555: PJ line 81. "p = 0.056": NB line 1505 and NB line 1520. | p = 0.0480 | Normal approximation, after one zero difference was dropped. The new value is below 0.05. It is exploratory, so it enters no verdict (lock 11.6). |
| 5 | qwen3.8, pooled, B-A (exploratory) | 0.000648: PJ line 106. "p = 0.0006": NB line 1505. "p ≤ 0.0006": HO line 17. | p < 0.0001, the smallest value that 15 stories can give (exact value 2/2^15 = 0.000061) | Normal approximation. All 15 differences are positive, so the exact p is the floor, the same as for gemma4. |
| 6 | qwen3.8, pooled, D-B (exploratory) | 0.1230: PJ line 131. "p = 0.12": NB line 1505. | p = 0.1602 | Broken ties: one exact tie and one tie broken by 2.8e-17. The old value equals neither the scipy exact value nor the scipy approximation. |

All other per-project p-values in AJ and NB equal the exact values. The pooled B-A p of gemma4 (PJ line 34) also equals the exact value.

## 4. Ranges and statements that change

| # | Old text and where it is written | New text (locked method) | Cause |
|---|---|---|---|
| 7 | "Extract-then-cite adds +0.06–0.16, not significant": HO line 17 to 18. | The per-project C-B means go from -3.7 pp (gemma4, Mastodon) to +16.0 pp (gemma4, Bitwarden). The verdict for C-B is "inconclusive" (lock 11.1). | The range leaves out the one negative cell. "Not significant" is wrong in kind: with 5 stories no project can pass 0.05 (smallest p = 0.0625), so no result was possible. |
| 8 | "magnitude +0.06 to +0.16, nothing significant per project": NB line 1519 to 1520. | The same as row 7. The sentence gives the range of the 5 positive cells only. Say so, or give the full range -3.7 pp to +16.0 pp. | As row 7. |
| 9 | "pooled 15/15 stories positive, p ≤ 0.0006": HO line 16 to 17. | "15 of 15 stories positive for each model; exact p < 0.0001 for each model (exploratory, added after the results were read)". The two models share the 15 stories, so they are not two pieces of evidence (lock 5.3). | The bound uses the scipy value of row 5. The text has no "exploratory" label. |
| 10 | "with ≈ 0 invented identifiers": HO line 17. "Hallucinated identifiers are rare": NB line 1515 to 1517. | The values (0 to 0.27 distinct names for each record in arms B, C and D; 0 in each Mastodon arm) are correct. Their name changes to "documented names absent from the supplied documentation" (lock 4.6, deviation 1.g). | The counter can only see names that are on the fact sheet. Each fact-sheet name is a real, documented name. So the counter cannot measure invented names. Only the blinded review can address hallucination (lock 11.3). |
| 11 | "run 2026-11-02 02:25 → 06:51; retry 07:0x": NB line 1458. | The main run is 02:25:59 to 06:51:11. The retry record started at 06:52:08. The retry run ended at 06:52:36 (Keycloak gemma4 manifest). | The records and manifests give these times. No record has a time after 06:52:36. |
| 12 | "330 generations, 1 JSON-parse failure ... which succeeded on the pre-registered single retry": NB line 1462 to 1464. "1 retried parse failure": HO line 14. | 330 generations; 1 error record that the single retry replaced; 0 error records after the retry; 9 parse retries inside the kept records (lock 4.7). | The old text counts only the record-level failure. Inside the kept records, the parse-and-retry step (3 attempts) made 9 more model calls, all in gemma4 records: 7 in arm A, 1 in arm B and 1 in arm C. Lock 4.7 asks for the parse retries in each arm table. |
| 13 | "latency only 1.3–2× on this hardware": NB line 1525 to 1526. | The mean seconds of arm D divided by those of arm B: 1.35 (qwen3.8, Bitwarden), 1.64 (gemma4, Bitwarden), 1.75 (qwen3.8, Mastodon), 2.89 (gemma4, Mastodon). So the range is 1.35 to 2.89. | The old upper limit leaves out gemma4 on Mastodon. Source: keys `s2.<model>.<project>.seconds.b` and `.seconds.d`. |
| 14 | "gemma4 ... ≈ 25 s per story-arm vs qwen3.8 ≈ 55 s": NB line 1527 to 1528. | Mean wall time for one generation over all arms: 30.5 s (gemma4) and 64.4 s (qwen3.8). Over arms A, B and C only: about 26 s and 59 s. The thesis gives the values for each arm (`s2.<model>.<project>.seconds.<arm>`). | The old text gives no basis. Arm D and the Stage-A extractor of arm C make the means longer. |

Row 12, detail. The 9 parse retries are: gemma4, Bitwarden, arm A: 2. gemma4, Keycloak, arm A: 2. gemma4, Keycloak, arm B: 1 (story KC-S2-003, run 3; the replaced error record of run 2 is not kept, so it does not count). gemma4, Mastodon, arm A: 3. gemma4, Mastodon, arm C: 1. qwen3.8: 0 in each cell. The keys are `s2.<model>.<project>.n_retry.<arm>`.

## 5. Changes of display only (the value stays the same)

| # | Old display and where it is written | New display (lock 3.3, 3.5 and D11) |
|---|---|---|
| 15 | "p = 0.062": NB line 1488, and 8 cells of NB lines 1492 to 1497 (the 6 B-A cells and the 2 Bitwarden D-B cells). | "p = 0.0625, the smallest value that 5 stories can give". |
| 16 | "p = 0.125" for qwen3.8, Keycloak, C-B: NB line 1495. | "p = 0.1250, the smallest value that 4 non-zero differences can give" (one story has a zero difference). |
| 17 | "**p = 0.0001**" for gemma4, pooled, B-A: NB line 1504. | "p < 0.0001, the smallest value that 15 stories can give (exploratory, added after the results were read)". |
| 18 | Rates and differences as fractions with two decimals (for example 0.46, +0.10): NB lines 1480 to 1505 and HO line 16 to 18. | Rates as percentages with one decimal, differences in pp with one decimal (for example 46.3%, +10.4 pp). |
| 19 | p-values with two or three decimals (for example 0.44, 0.31, 0.63): NB lines 1490 to 1505. | Four decimals (for the same three examples: 0.4375 for gemma4 Keycloak C-B, 0.3125, 0.6250). |
| 20 | "+0.10" for the mean of qwen3.8, pooled, C-B: NB line 1505. | "+10.5 pp" (exploratory, added after the results were read). The value is 0.1052 (exactly 71/675), so the old text has a rounding error: two decimals give +0.11, not +0.10. Found by the independent check (`thesis/numbers/check_numbers.py`) on 14 November 2026. Key: `s2.qwen.pooled.c_minus_b.mean_pp`. |

## 6. Values that I checked and that do not change

- The 22 cell rates of NB lines 1480 to 1485 (rounded to two decimals): all equal the recomputed rates.
- The supported and absent name counts of NB lines 1480 to 1485: all equal at the precision of the table.
- The prompt tokens of arms B and D in NB lines 1480 to 1485: all equal at the precision of the table.
- The contrast means, the d_z values and the sign counts of NB lines 1490 to 1505: all equal, except the one mean of row 20. "21 of 30 pairs" positive for C-B (NB line 1519) and "30 of 30 pairs" positive for B-A (NB line 1508 to 1509) are correct.
- "B-A d_z 1.0–1.8" (NB line 1510, HO line 16) and "0.30–0.61" (HO line 16) are correct.
- "Prompt cost 4–10× B" (NB line 1525) is correct: 4.28 to 9.31.
- "330 generations" (NB line 1462, HO line 14) is correct.
