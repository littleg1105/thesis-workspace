# Run smoke1

State: complete. Generated: 2026-11-16T12:07:58Z.

- qwen3.8:27b: providers seen ['DeepInfra']
- gemma4:26b: providers seen ['Parasail']

## Name use, hosted against local

| model | arm | local rate % | hosted rate % | difference (points) | limit (points) | inside | repeat 1 % | repeat 2 % | repeat gap (points) |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8:27b | A2 | 7.78 | 0.00 | -7.78 | 5.0 | no verdict | 0.00 | n/a | 0.00 |
| qwen3.8:27b | B2 | 47.56 | 20.00 | -27.56 | 8.0 | no verdict | 20.00 | n/a | 0.00 |
| gemma4:26b | A2 | 4.00 | 0.00 | -4.00 | 5.0 | no verdict | 0.00 | n/a | 0.00 |
| gemma4:26b | B2 | 55.33 | 20.00 | -35.33 | 8.0 | no verdict | 20.00 | n/a | 0.00 |

## Counts

| item | value |
|---|---|
| records (attempt lines) | 4 |
| failed attempt lines | 0 |
| parse retries | 0 |
| parsed by fallback | 2 |
| old parser different | 0 |
| old parser failed | 0 |
| finish_reason length | 0 |
| reasoning tokens | 0 |
| reasoning assumed zero | 0 |
| requirements failed validation | 0 |
| prompt tokens | 21580 |
| completion tokens | 8938 |
| cost (USD) | 0.013869905000000002 |

No verdict for all rows: at least one row is not complete, or the run covers a subset of stories.

## Notes

- The local rate is one local run. The hosted rate is the mean of the repeats.
- The limits are the Study 2b drift limits (B2 8.0 points, A2 5.0 points).
- A row that is not complete gets no verdict.
- subset of stories: no verdict against the 15-story local rate
