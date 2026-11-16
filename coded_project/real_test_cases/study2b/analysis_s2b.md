# Study 2b analysis

Written 2026-11-15T23:44:55Z by scripts/analyze_study2b.py. Method: thesis/analysis_lock.md sections 3, 4 and 8, and lab notebook section 16.

Regression: the registered arms A and B, scored through this script, equal analysis_2026-11-02.json.

## Fixed sentences

- 2 by 2 table: the documents carry most of the gain
- Instructions alone (I0 minus A): the instructions alone produced almost no documented names

## qwen3.8:27b

### Arms

| Arm | Complete | Records | Hard failures | Parse retries | Stories with a value | Rate |
|---|---|---|---|---|---|---|
| N1 | yes | 45 | 0 | 0 | 15 | 50.7% |
| B2 | yes | 15 | 0 | 0 | 15 | 47.6% |
| A2 | yes | 15 | 0 | 0 | 15 | 7.8% |
| I0 | yes | 45 | 0 | 0 | 15 | 1.9% |
| N0 | yes | 45 | 0 | 0 | 15 | 45.6% |

### Contrasts (paired by story)

| Contrast | Stories | Mean | Positive / zero / negative | p | d_z | Passes |
|---|---|---|---|---|---|---|
| K1 = N1 minus A (tested) | 15 | +45.2 pp | 14 / 0 / 1 | p = 0.0002 | 1.56 | yes |
| K2 = B minus N1 (tested) | 15 | -1.9 pp | 4 / 4 / 7 | p = 0.6201 | -0.16 | no |
| Registered B minus A (same stories) | 15 | +43.3 pp | 15 / 0 / 0 | no test (descriptive) | 1.48 | descriptive |
| I0 minus A (descriptive) | 15 | -3.7 pp | 1 / 11 / 3 | no test (descriptive) | -0.31 | descriptive |
| N0 minus A (descriptive, lower limit) | 15 | +40.0 pp | 13 / 1 / 1 | no test (descriptive) | 1.20 | descriptive |
| N1 minus N0 (descriptive) | 15 | +5.2 pp | 9 / 1 / 5 | no test (descriptive) | 0.31 | descriptive |

Share S = mean K1 / mean registered B minus A: 1.04 (band: 0.70 or more).
Lower limit from N0 (descriptive): 0.92.
K1 plus K2 equals B minus A for each story: True.
d_z is not stable with few stories.

### Drift check

- B2 against B: 15 stories, difference -1.3 pp, limit 8.0 pp, within the limit.
- A2 against A: 15 stories, difference +2.2 pp, limit 5.0 pp, within the limit.

## gemma4:26b

### Arms

| Arm | Complete | Records | Hard failures | Parse retries | Stories with a value | Rate |
|---|---|---|---|---|---|---|
| N1 | yes | 45 | 0 | 2 | 15 | 53.2% |
| B2 | yes | 15 | 0 | 0 | 15 | 55.3% |
| A2 | yes | 15 | 0 | 1 | 15 | 4.0% |
| I0 | yes | 45 | 0 | 0 | 15 | 3.3% |
| N0 | yes | 45 | 0 | 1 | 15 | 46.6% |

### Contrasts (paired by story)

| Contrast | Stories | Mean | Positive / zero / negative | p | d_z | Passes |
|---|---|---|---|---|---|---|
| K1 = N1 minus A (tested) | 15 | +51.0 pp | 14 / 1 / 0 | p = 0.0001, the smallest value that 14 non-zero differences can give | 1.84 | yes |
| K2 = B minus N1 (tested) | 15 | -2.1 pp | 7 / 1 / 7 | p = 0.6528 | -0.16 | no |
| Registered B minus A (same stories) | 15 | +48.9 pp | 15 / 0 / 0 | no test (descriptive) | 1.83 | descriptive |
| I0 minus A (descriptive) | 15 | +1.1 pp | 2 / 12 / 1 | no test (descriptive) | 0.21 | descriptive |
| N0 minus A (descriptive, lower limit) | 15 | +44.3 pp | 13 / 2 / 0 | no test (descriptive) | 1.65 | descriptive |
| N1 minus N0 (descriptive) | 15 | +6.7 pp | 10 / 1 / 4 | no test (descriptive) | 0.41 | descriptive |

Share S = mean K1 / mean registered B minus A: 1.04 (band: 0.70 or more).
Lower limit from N0 (descriptive): 0.91.
K1 plus K2 equals B minus A for each story: True.
d_z is not stable with few stories.

### Drift check

- B2 against B: 15 stories, difference +4.2 pp, limit 8.0 pp, within the limit.
- A2 against A: 15 stories, difference +1.8 pp, limit 5.0 pp, within the limit.
