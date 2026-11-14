# Why 1,278 and not 1,280 (recount, 2 Nov 2026)

Read-only recount of the pre-audit 16-cell cross-family matrix (4 generators × mastodon, mattermost, bitwarden, keycloak × N = 10 × 8 stories), the matrix the 19 May audit inspected. Script: `recount_1278.py`; per-cell rows: `recount_1278_rows.json`. Found independently by the Codex fact-check (`final-codex-factcheck.md`, "two archived story entries have a null RAG result") and checked by the chair against the raw files.

- 1,280 story-runs are archived (16 cells × 10 raw run files × 8 stories).
- 1,278 carry a `rag_result.retrieval_context`; all 1,278 are exactly the 41-character fallback "No relevant security documentation found."; no other context exists.
- The other two: `real_test_cases/mastodon/results_compare_runs_gemma4_n10/run_comparison_2026-05-17_23-11-47/raw_runs/run_004.json` and `run_006.json`, story MT-US-001: `rag_result` is null and `comparative_results.rag_errors` = `[["MT-US-001", "'str' object has no attribute 'get'"]]`. gemma4's reply failed JSON parsing (an AttributeError the generator does not catch, `src/secreqgen/generation/generator.py:325-369`), after retrieval and before the result was built, so no RAG record was written; the story scored F1 0 (`evaluation/pipeline.py:506-539`). Retrieval itself ran (it is deterministic and returned the fallback for MT-US-001 in the other eight runs); the lost context is inferred, not readable.
- Matrix-wide: 2,560 generations, 4 failures (these 2 RAG; 2 baseline: bitwarden × gemma4 BW-US-005 run 8 parse error, BW-US-003 run 3 timeout).
- Earlier `run_comparison_2026-05-17_{15-15-57,16-04-36,16-52-55}` directories for three gemma4 cells have reports but no raw runs; the audit's matrix is the later directories listed in the rows file.

Slide wording (R20): "16 × 10 × 8 = 1,280 story-runs; 1,278 logged a retrieval, every one the fallback; in the other two, gemma4’s reply failed JSON parsing before the record was saved."
