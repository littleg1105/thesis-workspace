# Run anchor1

State: complete. Generated: 2026-11-16T12:24:23Z.

- qwen3.8:27b: providers seen ['DeepInfra']
- gemma4:26b: providers seen ['Parasail']

## Name use, hosted against local

| model | arm | local rate % | hosted rate % | difference (points) | limit (points) | inside | repeat 1 % | repeat 2 % | repeat gap (points) |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8:27b | A2 | 7.78 | 3.67 | -4.11 | 5.0 | yes | 4.89 | 2.44 | 2.44 |
| qwen3.8:27b | B2 | 47.56 | 60.11 | +12.56 | 8.0 | no | 54.44 | 65.78 | 11.33 |
| gemma4:26b | A2 | 4.00 | 2.00 | -2.00 | 5.0 | yes | 2.67 | 1.33 | 1.33 |
| gemma4:26b | B2 | 55.33 | 48.67 | -6.67 | 8.0 | yes | 48.33 | 49.00 | 0.67 |

## Counts

| item | value |
|---|---|
| records (attempt lines) | 120 |
| failed attempt lines | 0 |
| parse retries | 0 |
| parsed by fallback | 51 |
| old parser different | 0 |
| old parser failed | 0 |
| finish_reason length | 0 |
| reasoning tokens | 0 |
| reasoning assumed zero | 0 |
| requirements failed validation | 0 |
| prompt tokens | 658432 |
| completion tokens | 251560 |
| cost (USD) | 0.36479840999999974 |

At least one row is outside its limit.

## Notes

- The local rate is one local run. The hosted rate is the mean of the repeats.
- The limits are the Study 2b drift limits (B2 8.0 points, A2 5.0 points).
- A row that is not complete gets no verdict.
