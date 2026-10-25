# Open questions, risks, viva landmines

## Stale / contradictory artifacts

### `docs/log.md` is severely out of date

Last entry: **2025-12-27 Step 1.6**. The file documents Phase 1
scaffolding only. It does NOT mention the autopilot VETO, the rev. 2
proposals, the v2/v3/Path A pilots, or the qwen3.6 sub-test. Anyone who
opens log.md as the project's running journal will read a wildly outdated
picture. The actual running journal is `docs/thesis_status_report.md`.
Either bring log.md current or mark it as historical and point readers at
the status report.

### Spine doc says qwen3.6 sub-test is "in progress"; it is finished

`docs/thesis_status_report.md:602-610` says the sub-test is "being
re-run" and points at `docs/sub_test_qwen36.md` for design. But:

- `docs/sub_test_qwen36_results.md` exists (2026-05-16).
- All 4 subset projects have completed multi-run reports under `results_compare_runs_qwen36_latest_n10/`.
- 3 of 4 verdicts disagree with baseline — material finding.

The spine doc has not been updated to reflect this. Update before viva.

### qwen3.6 model mismatch between design and execution

`docs/sub_test_qwen36.md:25-27` specifies `qwen3.6:35b-a3b-coding-mxfp8`
(~37.7 GB, mxfp8 quant, coding-specialised). The actual runs used
`qwen3.6:latest` (~24 GB MoE) per every `multi_run_report.json:config.model`
field. The cross-model results doc is honest about this on its first
line, but the design doc has not been updated to match. Either re-run on
the originally-specced model, or update the design doc to reflect what
was actually run and explain why (likely: VRAM / disk constraints).

### N=10 vs N=20 for the sub-test

Design doc says N=20 paired runs per project for the sub-test. Actual
runs were N=10. The interpretation guide in `sub_test_qwen36.md:131-145`
was written for N=20. With N=10, the per-project verdicts are weaker
and the "1 of 4 agree" conclusion is slightly less robust than it would
be at N=20. Worth mentioning preemptively.

### `cli.py` is 1,822 lines

A single-file CLI with 1.8k lines is hard to defend if asked. Some of
the older subcommands (single-run `evaluate run`, `evaluate compare`,
`evaluate report`) are no longer in the active pipeline but are still
on disk. The fact that the active codepath is just `evaluate compare-runs`
should be made explicit in the thesis text.

### Dead / unused modules

- `src/secreqgen/verification/judge.py` (307 lines, LLM-as-judge) — implemented but not wired into the multi-run pipeline. Mentioned as future filter in log.md but never integrated.
- `src/secreqgen/output/{exporter.py, formatter.py}` (747 lines combined) — used by single-run evaluation only, not by `compare-runs`.
- `src/secreqgen/evaluation/report.py` — same situation.
- `real_test_cases/run_isolated_evaluation.py`, `run_evaluation.py`, `phase1_summary.md`, `phase2_summary.md`, `phase1_final_summary.md`, `threshold_analysis.json`, `threshold_analysis.py`, `isolated_evaluation_summary.json` — January-era artifacts from the pre-multi-run pipeline. Still on disk; their numbers do not match the current thesis numbers.

If a viva examiner runs `ls real_test_cases/` they will see a lot of
older-methodology artifacts. Be ready to explain: "these were superseded
by the multi-run methodology in May 2026; the canonical results are in
`results_compare_runs_thesis_n20/` per project."

## Risks at viva

### "Why is your primary statistical test underpowered?"

The PRIMARY test in the methodology is per-story Wilcoxon, which is
non-significant on most projects (because N=8 stories per project is
small) — including on every project that the per-run sensitivity test
calls significant. The defense is in the spine doc Section 8: per-story
and per-run answer different questions, both are reported, the per-run
sensitivity result is what the per-project verdicts rest on. This is
honest but it can feel like the primary test "didn't work." Have an
explicit answer ready: "per-story is the more conservative test; we
report it as primary precisely because we don't want to cherry-pick the
weaker test that shows significance."

### "Did you do power analysis?"

Probably not, beyond the council recommendation that N=20 was sufficient
for the sensitivity test. The N=8 stories per project is a hard
constraint from the hand-curation — that's not something a power
analysis can fix without curating more stories.

### "Why didn't you use NVD CVE data programmatically?"

You explicitly considered it for v3 and rejected it as too risky in the
thesis's timeframe (spine doc Section 12, "Future work"). The
hand-curated 10 projects use CVE-derived ground truth written by hand;
the v3 bootstrap used ASVS templates instead. Be ready to defend that
choice as a scope decision, not an oversight.

### "RAG hurts on 2 of 10 projects — does that matter for real-world use?"

Yes. The strapi and mattermost negative findings are real and one of
the more publishable parts of the result. The mechanism (per log.md):
RAG retrieves project documentation that is broader than the CVE-specific
ground truth, generating more requirements but with lower precision —
the additional partial matches don't compensate for lost true positives.

### "The qwen3.6 sub-test contradicts your headline claim"

It scopes it. The methodology still does what it says — it reliably
identifies a per-project verdict; the verdict itself is partly a
function of the base model. The thesis claim that survives is "the
methodology is the contribution; the per-project finding is conditional
on (project, model)." This is honest scientific framing.

### "Your log.md disagrees with your status report"

It's the older single-run methodology; superseded by the multi-run pivot.
Be explicit about this.

## Suggestions for the next session

1. Update `thesis_status_report.md` Section 12 to fold in the qwen3.6 results, the model-name mismatch, and the new "claim is conditional on (project, base-model)" scope qualifier.
2. Either close out `docs/log.md` with a final "superseded by status report on YYYY-MM-DD" entry, or rebuild its post-Phase-1 entries from the council session records.
3. Decide before viva: re-run the sub-test on `qwen3.6:35b-a3b-coding-mxfp8` as originally specified, OR explicitly own the substitution in the thesis text.
4. Begin drafting Chapter 7 (Results). The status report is essentially the long-form treatment of what Chapter 7 needs to say, minus the qwen3.6 update.
