# Tests: Frozen Council Specs (Autopilot v2)

These five test files are the **frozen test specifications** the autopilot v2 was required to satisfy. Each file maps to one of the 5 leaf goals (g1–g5) the bootstrap council decomposed `compare-runs-design.md` into. Once frozen, no test could be modified by the implementing workers — they could only make their code satisfy the existing tests. This is the autopilot's defense against the TEST_ONLY_CHEAT veto code.

All 21 tests across these 5 files pass.

---

## .council/specs/test_g1.py

```python
import math

import numpy as np
import pytest

from secreqgen.evaluation.multi_run import (
    PairedTestResult,
    RunStatistics,
    cohens_d_z_paired,
    paired_test_with_sensitivity,
)


def test_g1_run_statistics_dataclass_holds_named_fields() -> None:
    s = RunStatistics(
        metric_name="f1_score",
        mean=0.5,
        std=0.1,
        min=0.4,
        max=0.6,
        values=[0.4, 0.5, 0.6],
    )
    assert s.metric_name == "f1_score"
    assert s.mean == pytest.approx(0.5)
    assert s.std == pytest.approx(0.1)
    assert s.values == [0.4, 0.5, 0.6]


def test_g1_cohens_d_z_matches_textbook_formula() -> None:
    baseline = [0.30, 0.32, 0.28, 0.31, 0.29, 0.30, 0.33, 0.27]
    rag = [0.42, 0.45, 0.39, 0.44, 0.41, 0.43, 0.46, 0.38]
    diffs = np.array(rag) - np.array(baseline)
    expected = float(np.mean(diffs) / np.std(diffs, ddof=1))
    d, label = cohens_d_z_paired(baseline, rag)
    assert math.isclose(d, expected, rel_tol=1e-6)
    assert isinstance(label, str)
    assert label.lower() in {"negligible", "small", "medium", "large"}


def test_g1_cohens_d_z_large_when_clear_separation() -> None:
    baseline = [0.0, 0.01, -0.01, 0.0, 0.02, -0.02, 0.0, 0.01, -0.01, 0.0]
    rag = [1.0, 1.05, 0.95, 1.0, 1.02, 0.98, 1.0, 1.01, 0.99, 1.0]
    d, label = cohens_d_z_paired(baseline, rag)
    assert d > 0.8
    assert label.lower() == "large"


def test_g1_paired_test_returns_named_fields() -> None:
    baseline = [0.30, 0.25, 0.40, 0.35, 0.20, 0.45, 0.32, 0.28, 0.38, 0.33]
    rag = [0.42, 0.38, 0.50, 0.48, 0.35, 0.55, 0.45, 0.40, 0.50, 0.46]
    result = paired_test_with_sensitivity(baseline, rag, pairing_axis="per-story")
    assert isinstance(result, PairedTestResult)
    assert result.pairing_axis == "per-story"
    assert "wilcoxon" in result.primary_test.lower()
    assert "t" in result.sensitivity_test.lower()
    assert 0.0 <= result.primary_p_value <= 1.0
    assert 0.0 <= result.sensitivity_p_value <= 1.0
    assert 0.0 <= result.shapiro_wilk_p <= 1.0
    assert result.n_pairs == len(baseline)


def test_g1_paired_test_significant_when_rag_clearly_better() -> None:
    baseline = [0.20, 0.21, 0.19, 0.20, 0.22, 0.18, 0.20, 0.21, 0.20, 0.19]
    rag = [0.45, 0.44, 0.46, 0.45, 0.43, 0.47, 0.45, 0.44, 0.46, 0.45]
    result = paired_test_with_sensitivity(baseline, rag, pairing_axis="per-run")
    assert result.primary_p_value < 0.05
    assert result.sensitivity_p_value < 0.05
    assert result.d_z > 0

```

---

## .council/specs/test_g2.py

```python
import pytest

from secreqgen.evaluation.baseline import ComparativeResults
from secreqgen.evaluation.metrics import ComparisonResult, MetricsBreakdown
from secreqgen.evaluation.multi_run import (
    RunStatistics,
    aggregate_runs,
    collect_per_story_f1,
    per_story_paired_values,
)
from secreqgen.evaluation.pipeline import (
    EvaluationPipelineResult,
    StoryEvaluationResult,
)


def _metrics(f1: float) -> MetricsBreakdown:
    return MetricsBreakdown(
        true_positives=1,
        false_positives=1,
        false_negatives=1,
        partial_matches=0,
        total_generated=2,
        total_ground_truth=2,
        precision=0.5,
        recall=0.5,
        f1_score=f1,
        hallucination_rate=0.5,
    )


def _story(sid: str, baseline_f1: float, rag_f1: float) -> StoryEvaluationResult:
    return StoryEvaluationResult(
        story_id=sid,
        story_title="t",
        ground_truth=[],
        baseline_result=None,
        rag_result=None,
        baseline_matches=[],
        rag_matches=[],
        baseline_metrics=_metrics(baseline_f1),
        rag_metrics=_metrics(rag_f1),
    )


def _run(stories: list[tuple[str, float, float]]) -> EvaluationPipelineResult:
    per_story = [_story(s, b, r) for s, b, r in stories]
    agg_b = _metrics(sum(b for _, b, _ in stories) / len(stories))
    agg_r = _metrics(sum(r for _, _, r in stories) / len(stories))
    cmp = ComparisonResult(
        baseline_metrics=agg_b,
        rag_metrics=agg_r,
        precision_delta=0.0,
        recall_delta=0.0,
        f1_delta=agg_r.f1_score - agg_b.f1_score,
        hallucination_delta=0.0,
        precision_improvement_pct=0.0,
        recall_improvement_pct=0.0,
        f1_improvement_pct=0.0,
        meets_threshold=False,
        improvement_threshold=1.20,
    )
    comparative = ComparativeResults(
        user_stories=[],
        baseline_results=[],
        rag_results=[],
        baseline_time_ms=0.0,
        rag_time_ms=0.0,
    )
    return EvaluationPipelineResult(
        per_story_results=per_story,
        aggregate_baseline_metrics=agg_b,
        aggregate_rag_metrics=agg_r,
        comparison=cmp,
        comparative_results=comparative,
    )


def test_g2_aggregate_runs_returns_keyed_dicts() -> None:
    runs = [_run([("US-001", 0.3, 0.4), ("US-002", 0.3, 0.5)]) for _ in range(3)]
    baseline_agg, rag_agg = aggregate_runs(runs)
    for key in ("precision", "recall", "f1_score", "hallucination_rate"):
        assert key in baseline_agg
        assert key in rag_agg
        assert isinstance(rag_agg[key], RunStatistics)


def test_g2_aggregate_runs_mean_uses_run_aggregates() -> None:
    runs = [_run([("US-001", 0.3, 0.4), ("US-002", 0.3, 0.5)]) for _ in range(3)]
    _, rag_agg = aggregate_runs(runs)
    assert rag_agg["f1_score"].mean == pytest.approx(0.45, abs=1e-6)
    assert len(rag_agg["f1_score"].values) == 3


def test_g2_collect_per_story_f1_keyed_by_story_id() -> None:
    runs = [_run([("US-001", 0.3, 0.4), ("US-002", 0.3, 0.5)]) for _ in range(3)]
    rag_per_story = collect_per_story_f1(runs, condition="rag")
    assert set(rag_per_story.keys()) == {"US-001", "US-002"}
    assert rag_per_story["US-001"] == [0.4, 0.4, 0.4]
    assert rag_per_story["US-002"] == [0.5, 0.5, 0.5]


def test_g2_per_story_paired_values_returns_equal_length_lists() -> None:
    runs = [_run([("US-A", 0.3, 0.4), ("US-B", 0.3, 0.5), ("US-C", 0.3, 0.6)]) for _ in range(3)]
    baseline_vals, rag_vals = per_story_paired_values(runs, metric="f1_score")
    assert len(baseline_vals) == len(rag_vals) == 3
    assert sorted(rag_vals) == pytest.approx([0.4, 0.5, 0.6])
    assert all(b == pytest.approx(0.3) for b in baseline_vals)

```

---

## .council/specs/test_g3.py

```python
from pathlib import Path
from unittest.mock import MagicMock

import pytest

from secreqgen.evaluation.multi_run import run_multi_evaluation


def test_g3_run_multi_evaluation_calls_pipeline_n_times(tmp_path: Path) -> None:
    pipeline = MagicMock()
    pipeline.run.return_value = MagicMock()
    stories = tmp_path / "stories.json"
    ground_truth = tmp_path / "ground_truth.json"
    stories.write_text("{}")
    ground_truth.write_text("{}")

    results = run_multi_evaluation(
        pipeline=pipeline,
        stories_path=stories,
        ground_truth_path=ground_truth,
        n_runs=5,
    )

    assert pipeline.run.call_count == 5
    assert len(results) == 5


def test_g3_run_multi_evaluation_returns_per_run_results_in_order(tmp_path: Path) -> None:
    pipeline = MagicMock()
    sentinels = [MagicMock(name="run_" + str(i)) for i in range(4)]
    pipeline.run.side_effect = sentinels
    stories = tmp_path / "stories.json"
    ground_truth = tmp_path / "ground_truth.json"
    stories.write_text("{}")
    ground_truth.write_text("{}")

    results = run_multi_evaluation(
        pipeline=pipeline,
        stories_path=stories,
        ground_truth_path=ground_truth,
        n_runs=4,
    )

    assert results == sentinels


def test_g3_run_multi_evaluation_invokes_progress_callback(tmp_path: Path) -> None:
    pipeline = MagicMock()
    pipeline.run.return_value = MagicMock()
    stories = tmp_path / "stories.json"
    ground_truth = tmp_path / "ground_truth.json"
    stories.write_text("{}")
    ground_truth.write_text("{}")

    callback_args: list[tuple[int, int, str]] = []

    def cb(current: int, total: int, phase: str) -> None:
        callback_args.append((current, total, phase))

    run_multi_evaluation(
        pipeline=pipeline,
        stories_path=stories,
        ground_truth_path=ground_truth,
        n_runs=3,
        progress_callback=cb,
    )

    assert len(callback_args) >= 1
    assert all(total == 3 for _, total, _ in callback_args)

```

---

## .council/specs/test_g4.py

```python
import json
from typing import Any

import pytest

from secreqgen.evaluation.baseline import ComparativeResults
from secreqgen.evaluation.metrics import ComparisonResult, MetricsBreakdown
from secreqgen.evaluation.multi_run import (
    MultiRunReport,
    build_multi_run_report,
    serialize_report,
)
from secreqgen.evaluation.pipeline import (
    EvaluationPipelineResult,
    StoryEvaluationResult,
)


def _metrics(f1: float) -> MetricsBreakdown:
    return MetricsBreakdown(
        true_positives=1,
        false_positives=1,
        false_negatives=1,
        partial_matches=0,
        total_generated=2,
        total_ground_truth=2,
        precision=0.5,
        recall=0.5,
        f1_score=f1,
        hallucination_rate=0.5,
    )


def _story(sid: str, b: float, r: float) -> StoryEvaluationResult:
    return StoryEvaluationResult(
        story_id=sid,
        story_title="t",
        ground_truth=[],
        baseline_result=None,
        rag_result=None,
        baseline_matches=[],
        rag_matches=[],
        baseline_metrics=_metrics(b),
        rag_metrics=_metrics(r),
    )


def _run(stories: list[tuple[str, float, float]]) -> EvaluationPipelineResult:
    per_story = [_story(s, b, r) for s, b, r in stories]
    agg_b = _metrics(sum(b for _, b, _ in stories) / len(stories))
    agg_r = _metrics(sum(r for _, _, r in stories) / len(stories))
    cmp = ComparisonResult(
        baseline_metrics=agg_b, rag_metrics=agg_r,
        precision_delta=0.0, recall_delta=0.0, f1_delta=0.0, hallucination_delta=0.0,
        precision_improvement_pct=0.0, recall_improvement_pct=0.0,
        f1_improvement_pct=0.0, meets_threshold=False, improvement_threshold=1.20,
    )
    comp = ComparativeResults(
        user_stories=[], baseline_results=[], rag_results=[],
        baseline_time_ms=0.0, rag_time_ms=0.0,
    )
    return EvaluationPipelineResult(
        per_story_results=per_story,
        aggregate_baseline_metrics=agg_b,
        aggregate_rag_metrics=agg_r,
        comparison=cmp,
        comparative_results=comp,
    )


def _make_runs(n_runs: int, n_stories: int) -> list[EvaluationPipelineResult]:
    return [
        _run([
            ("US-" + str(i), 0.30 + 0.005 * i, 0.45 + 0.005 * i + 0.001 * run)
            for i in range(n_stories)
        ])
        for run in range(n_runs)
    ]


def test_g4_build_report_returns_multirun_report() -> None:
    runs = _make_runs(n_runs=5, n_stories=8)
    report = build_multi_run_report(runs, config={"model": "test"})
    assert isinstance(report, MultiRunReport)
    assert report.n_runs == 5
    assert report.config == {"model": "test"}


def test_g4_report_records_per_story_as_primary_axis() -> None:
    runs = _make_runs(n_runs=5, n_stories=8)
    report = build_multi_run_report(runs, config={})
    assert report.paired_test_per_story_f1.pairing_axis == "per-story"
    assert report.paired_test_per_story_f1.n_pairs == 8
    assert report.paired_test_per_run_f1.pairing_axis == "per-run"
    assert report.paired_test_per_run_f1.n_pairs == 5


def test_g4_report_aggregates_baseline_and_rag() -> None:
    runs = _make_runs(n_runs=4, n_stories=3)
    report = build_multi_run_report(runs, config={})
    assert "f1_score" in report.baseline_aggregate
    assert "f1_score" in report.rag_aggregate
    assert len(report.baseline_aggregate["f1_score"].values) == 4


def test_g4_serialize_report_produces_valid_json() -> None:
    runs = _make_runs(n_runs=3, n_stories=4)
    report = build_multi_run_report(runs, config={"k": "v"})
    serialized = serialize_report(report)
    parsed: dict[str, Any] = json.loads(serialized)
    assert parsed["n_runs"] == 3
    assert "baseline_aggregate" in parsed
    assert "rag_aggregate" in parsed

```

---

## .council/specs/test_g5.py

```python
from pathlib import Path

import pytest
from typer.testing import CliRunner

from secreqgen.cli import app


def test_g5_compare_runs_subcommand_exists() -> None:
    runner = CliRunner()
    result = runner.invoke(app, ["evaluate", "compare-runs", "--help"])
    assert result.exit_code == 0


def test_g5_compare_runs_help_documents_runs_and_pilot_flags() -> None:
    runner = CliRunner()
    result = runner.invoke(app, ["evaluate", "compare-runs", "--help"])
    output = (result.stdout or "") + (result.stderr or "")
    assert "--runs" in output
    assert "--pilot" in output


def test_g5_compare_runs_help_documents_threshold_flags() -> None:
    runner = CliRunner()
    result = runner.invoke(app, ["evaluate", "compare-runs", "--help"])
    output = (result.stdout or "") + (result.stderr or "")
    assert "--match-threshold" in output
    assert "--partial-threshold" in output


def test_g5_aggregator_exported_from_evaluation_package() -> None:
    from secreqgen.evaluation import build_multi_run_report
    assert callable(build_multi_run_report)


def test_g5_compare_runs_rejects_missing_input_files(tmp_path: Path) -> None:
    runner = CliRunner()
    nonexistent = tmp_path / "missing.json"
    result = runner.invoke(
        app,
        [
            "evaluate",
            "compare-runs",
            str(nonexistent),
            str(nonexistent),
            "--runs",
            "2",
        ],
    )
    assert result.exit_code != 0

```
