# State of play — as of 2026-05-16

## What's done

- Multi-run methodology code (`src/secreqgen/evaluation/multi_run.py`) — APPROVED by autopilot v2.
- Path A N=20 results on 10 hand-curated projects — done 2026-05-05.
- All 7 figures generated (`docs/figures/fig{1..7}.png`).
- Status report, presentation deck (`docs/SecReqGen_Status.pptx`), proposal docs.
- **qwen3.6 sub-test is COMPLETE** (mastodon 02:18, mattermost 04:19, bitwarden 06:22, keycloak 08:33 on 2026-05-16). Cross-model comparison doc `docs/sub_test_qwen36_results.md` generated.

## What changed in the last 11 days (since the spine doc)

Files modified after 2026-05-05 (filtered to meaningful changes):

- `docs/thesis_status_report.md` (the spine doc itself was touched slightly later)
- `docs/meta_n20_thesis.md`, `docs/presentation.md`
- `docs/sub_test_qwen36.md` (2026-05-07 — design doc for the sub-test)
- `docs/sub_test_qwen36_results.md` (2026-05-16 — sub-test results)
- `scripts/run_thesis_n20_qwen36.sh`, `scripts/cross_model_comparison.py`, `scripts/meta_analysis.py`, `scripts/generate_figures.py`, `scripts/generate_powerpoint.py`, `scripts/heartbeat_poller.sh`
- `data/vectordb/` (re-ingested per project across the qwen36 sub-test runs)
- `real_test_cases/{mastodon,mattermost,bitwarden,keycloak}/results_compare_runs_qwen36_latest_n10/run_comparison_*/multi_run_report.json`

So basically: the work in the last 11 days was *the qwen3.6 cross-model
sub-test*. It is now complete.

## Sub-test outcome (NOT yet reflected in the spine doc)

The spine doc says "sub-test in progress." It is no longer in progress —
it is **finished**, and the result is significant:

- **3 of 4 verdicts disagree** with the qwen3 baseline (only bitwarden's null persists; mastodon STRONG+ → null, mattermost STRONG− → null with sign flip, keycloak STRONG+ → null).
- By the sub-test's own pre-registered interpretation criterion (`sub_test_qwen36.md:144-145`), "2 or fewer agree → the n20 baseline result is partially model-specific."
- All 4 sub-test verdicts are null under qwen3.6:latest. None are statistically significant in either direction.
- The qwen3.6 model swapped raised mastodon's baseline floor (+0.039) but lowered mattermost's (-0.055) and bitwarden's (-0.057) and keycloak's (-0.011) — so the simple "stronger LLM = less RAG headroom" story doesn't cleanly fit either.

## Genuinely next deliverable

**Writing.** Specifically:

1. **Update `thesis_status_report.md`** to fold in the qwen3.6 results, with an explicit scope qualifier on the headline claim.
2. **Update `presentation.md`** / `SecReqGen_Status.pptx` for the supervisor meeting to add the cross-model slide.
3. **Begin drafting Chapter 7 (Results)** — the spine doc already says "all empirical chapter inputs in hand"; this is still true, just with one extra finding to integrate.
4. **Reconcile log.md** (currently stale to 2025-12-27) — *or* declare it superseded by `thesis_status_report.md`. The latter is probably the right move.

What is NOT the next deliverable: more compute or more code. The
sub-test was the last compute item.

## Pending sub-decisions worth knowing

- The actual qwen3.6 model run was `qwen3.6:latest` (~24 GB MoE), not
  the originally specified `qwen3.6:35b-a3b-coding-mxfp8` (~37.7 GB,
  coding-specialised). The `sub_test_qwen36_results.md` doc is honest
  about this. Whether to re-run on the originally-specified model
  before viva is an open call — see `05_open_questions.md`.
- The sub-test ran at N=10, not the spec'd N=20. Statistical power
  for the per-project verdicts is correspondingly weaker.
- A second cross-model variant (e.g. Llama-3.1, GPT-4o-mini) would
  strengthen the model-dependence finding further but is explicit
  future work.
