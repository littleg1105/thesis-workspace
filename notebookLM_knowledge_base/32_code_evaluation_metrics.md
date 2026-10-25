# Code: Evaluation — Metrics, Matching, Reporting

How generated requirements are scored against ground truth.

- `semantic_matcher.py` — cosine-similarity matching at the **0.85 threshold**. Returns TP/FP/FN plus 0.70–0.85 'partial matches' for human review.
- `metrics.py` — computes Precision, Recall, F1 from matcher output. F1 is the thesis primary metric.
- `report.py` — formats individual pilot results.

---

## src/secreqgen/evaluation/semantic_matcher.py (342 lines)

```python
"""Semantic similarity matcher for evaluation.

Compares generated security requirements against ground truth using
SBERT embeddings and cosine similarity for the thesis evaluation.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import TYPE_CHECKING, Optional

import numpy as np

if TYPE_CHECKING:
    from secreqgen.generation.schemas import SecurityRequirement


class MatchType(str, Enum):
    """Classification of requirement match quality."""

    MATCH = "match"  # Strong match (similarity >= match_threshold)
    PARTIAL = "partial"  # Partial match (partial_threshold <= sim < match_threshold)
    NO_MATCH = "no_match"  # No match (similarity < partial_threshold)


@dataclass
class MatchResult:
    """Result of matching a generated requirement to ground truth.

    Attributes:
        generated_id: ID of the generated requirement.
        generated_text: Combined title + description text used for matching.
        ground_truth_id: ID of the matched ground truth (None if no match).
        ground_truth_text: Combined GT text (None if no match).
        similarity_score: Cosine similarity score [0, 1].
        match_type: Classification of match quality.
    """

    generated_id: str
    generated_text: str
    ground_truth_id: Optional[str]
    ground_truth_text: Optional[str]
    similarity_score: float
    match_type: MatchType

    @property
    def is_match(self) -> bool:
        """True if this is a strong match (True Positive)."""
        return self.match_type == MatchType.MATCH

    @property
    def is_partial(self) -> bool:
        """True if this is a partial match (flagged for review)."""
        return self.match_type == MatchType.PARTIAL

    @property
    def is_hallucination(self) -> bool:
        """True if generated requirement has no ground truth match (False Positive)."""
        return self.match_type == MatchType.NO_MATCH


@dataclass
class GroundTruthRequirement:
    """A ground truth security requirement for evaluation.

    This is a simplified structure for ground truth data loaded
    from JSON files. Unlike generated SecurityRequirement, it only
    needs the fields relevant for semantic comparison.

    Attributes:
        id: Unique identifier for the ground truth requirement.
        title: Brief title of the requirement.
        description: Detailed description of the requirement.
        asvs_category: Optional ASVS category for additional validation.
    """

    id: str
    title: str
    description: str
    asvs_category: Optional[str] = None

    @property
    def text_for_matching(self) -> str:
        """Combined text used for semantic similarity matching."""
        return f"{self.title}. {self.description}"


class SemanticMatcher:
    """Matches generated requirements to ground truth using semantic similarity.

    Uses sentence-transformer embeddings and cosine similarity to find
    the best match between generated requirements and ground truth.
    Implements greedy matching where each generated requirement is paired
    with the best available (unmatched) ground truth requirement.

    Thresholds:
        - match_threshold (default 0.85): Similarity >= this is a "match" (True Positive)
        - partial_threshold (default 0.70): Similarity in [0.70, 0.85) is "partial"
        - Below partial_threshold: "no_match" (False Positive / hallucination)

    Example:
        >>> matcher = SemanticMatcher()
        >>> matches = matcher.match_requirements(generated_reqs, ground_truth)
        >>> for m in matches:
        ...     print(f"{m.generated_id} -> {m.ground_truth_id}: {m.match_type}")
    """

    def __init__(
        self,
        match_threshold: float = 0.85,
        partial_threshold: float = 0.70,
        embedder: Optional[object] = None,
    ) -> None:
        """Initialize the semantic matcher.

        Args:
            match_threshold: Minimum similarity for a "match" (True Positive).
                Default is 0.85 per thesis spec.
            partial_threshold: Minimum similarity for a "partial" match.
                Default is 0.70 per thesis spec.
            embedder: Optional DocumentEmbedder instance. If None, creates
                a new one with default settings on first use.
        """
        if partial_threshold > match_threshold:
            raise ValueError(
                f"partial_threshold ({partial_threshold}) must be <= "
                f"match_threshold ({match_threshold})"
            )

        self.match_threshold = match_threshold
        self.partial_threshold = partial_threshold
        self._embedder = embedder
        self._embeddings_cache: dict[str, np.ndarray] = {}

    @property
    def embedder(self):
        """Lazy-load the embedder on first access."""
        if self._embedder is None:
            # Import here to avoid circular dependency and speed up module load
            from secreqgen.ingestion.embedder import DocumentEmbedder

            self._embedder = DocumentEmbedder()
        return self._embedder

    def compute_similarity(self, text1: str, text2: str) -> float:
        """Compute cosine similarity between two texts.

        Uses SBERT embeddings (all-mpnet-base-v2 by default) for
        semantic similarity. Embeddings are normalized, so cosine
        similarity is computed via dot product.

        Args:
            text1: First text to compare.
            text2: Second text to compare.

        Returns:
            Cosine similarity score in range [0, 1].
            Higher = more similar. 1.0 = identical meaning.
        """
        emb1 = self._get_embedding(text1)
        emb2 = self._get_embedding(text2)

        # Embeddings are normalized, so dot product = cosine similarity
        similarity = float(np.dot(emb1, emb2))

        # Clamp to [0, 1] to handle floating point imprecision
        return max(0.0, min(1.0, similarity))

    def _get_embedding(self, text: str) -> np.ndarray:
        """Get embedding for text, using cache if available."""
        if text not in self._embeddings_cache:
            self._embeddings_cache[text] = self.embedder.embed_text(text)
        return self._embeddings_cache[text]

    def _embed_batch(self, texts: list[str]) -> list[np.ndarray]:
        """Embed multiple texts efficiently."""
        # Find which texts need embedding
        uncached = [t for t in texts if t not in self._embeddings_cache]

        if uncached:
            embeddings = self.embedder.embed_texts(uncached)
            for text, emb in zip(uncached, embeddings):
                self._embeddings_cache[text] = emb

        return [self._embeddings_cache[t] for t in texts]

    def _classify_match(self, similarity: float) -> MatchType:
        """Classify a similarity score into a match type."""
        if similarity >= self.match_threshold:
            return MatchType.MATCH
        elif similarity >= self.partial_threshold:
            return MatchType.PARTIAL
        else:
            return MatchType.NO_MATCH

    def match_requirements(
        self,
        generated: list[SecurityRequirement],
        ground_truth: list[GroundTruthRequirement],
    ) -> list[MatchResult]:
        """Match generated requirements to ground truth.

        Uses greedy matching: for each generated requirement, find the
        best matching ground truth that hasn't been matched yet. This
        ensures 1:1 matching and prevents a single GT from being matched
        multiple times.

        Args:
            generated: List of generated SecurityRequirement objects.
            ground_truth: List of ground truth requirements.

        Returns:
            List of MatchResult objects, one per generated requirement.
        """
        if not generated:
            return []

        # Extract text for matching
        gen_texts = [self._requirement_to_text(req) for req in generated]
        gt_texts = [gt.text_for_matching for gt in ground_truth]

        # Pre-compute all embeddings for efficiency
        all_texts = gen_texts + gt_texts
        self._embed_batch(all_texts)

        # Compute similarity matrix (generated x ground_truth)
        gen_embeddings = [self._embeddings_cache[t] for t in gen_texts]
        gt_embeddings = [self._embeddings_cache[t] for t in gt_texts]

        if not gt_embeddings:
            # No ground truth - all generated are hallucinations
            return [
                MatchResult(
                    generated_id=req.id,
                    generated_text=gen_texts[i],
                    ground_truth_id=None,
                    ground_truth_text=None,
                    similarity_score=0.0,
                    match_type=MatchType.NO_MATCH,
                )
                for i, req in enumerate(generated)
            ]

        # Build similarity matrix
        similarity_matrix = np.zeros((len(generated), len(ground_truth)))
        for i, gen_emb in enumerate(gen_embeddings):
            for j, gt_emb in enumerate(gt_embeddings):
                similarity_matrix[i, j] = float(np.dot(gen_emb, gt_emb))

        # Greedy matching: assign each generated to best available GT
        results = []
        matched_gt_indices: set[int] = set()

        for i, req in enumerate(generated):
            best_gt_idx = None
            best_similarity = -1.0

            for j in range(len(ground_truth)):
                if j not in matched_gt_indices:
                    sim = similarity_matrix[i, j]
                    if sim > best_similarity:
                        best_similarity = sim
                        best_gt_idx = j

            # Classify the match
            match_type = self._classify_match(best_similarity)

            if best_gt_idx is not None and match_type in (
                MatchType.MATCH,
                MatchType.PARTIAL,
            ):
                # Mark GT as matched (prevent reuse)
                matched_gt_indices.add(best_gt_idx)
                gt = ground_truth[best_gt_idx]
                results.append(
                    MatchResult(
                        generated_id=req.id,
                        generated_text=gen_texts[i],
                        ground_truth_id=gt.id,
                        ground_truth_text=gt.text_for_matching,
                        similarity_score=best_similarity,
                        match_type=match_type,
                    )
                )
            else:
                # No match above threshold
                results.append(
                    MatchResult(
                        generated_id=req.id,
                        generated_text=gen_texts[i],
                        ground_truth_id=None,
                        ground_truth_text=None,
                        similarity_score=best_similarity if best_gt_idx is not None else 0.0,
                        match_type=MatchType.NO_MATCH,
                    )
                )

        return results

    def _requirement_to_text(self, req: SecurityRequirement) -> str:
        """Convert a SecurityRequirement to text for matching.

        Per thesis spec, combines title and description for semantic comparison.
        """
        return f"{req.title}. {req.description}"

    def clear_cache(self) -> None:
        """Clear the embeddings cache."""
        self._embeddings_cache.clear()


def load_ground_truth(data: list[dict]) -> list[GroundTruthRequirement]:
    """Load ground truth requirements from parsed JSON/YAML data.

    Expected format (per thesis spec):
    [
        {
            "id": "GT-001",
            "title": "File Upload Validation",
            "description": "Validate file type using magic bytes...",
            "asvs_category": "V12 - Files and Resources"  # optional
        },
        ...
    ]

    Args:
        data: List of dictionaries with requirement data.

    Returns:
        List of GroundTruthRequirement objects.
    """
    results = []
    for i, item in enumerate(data):
        gt = GroundTruthRequirement(
            id=item.get("id", f"GT-{i+1:03d}"),
            title=item.get("title", ""),
            description=item.get("description", ""),
            asvs_category=item.get("asvs_category"),
        )
        results.append(gt)
    return results

```

---

## src/secreqgen/evaluation/metrics.py (296 lines)

```python
"""Metrics calculation for evaluation framework.

Computes Precision, Recall, F1, and hallucination rate from match results
to quantitatively compare RAG vs baseline generation for the thesis.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional

from secreqgen.evaluation.semantic_matcher import MatchResult, MatchType
from secreqgen.generation.schemas import EvaluationResult


@dataclass
class MetricsBreakdown:
    """Detailed metrics breakdown for a generation evaluation.

    Attributes:
        true_positives: Count of generated requirements matching ground truth (sim >= 0.85).
        false_positives: Count of generated requirements with no GT match (hallucinations).
        false_negatives: Count of GT requirements not matched by any generated.
        partial_matches: Count of partial matches (0.70 <= sim < 0.85) flagged for review.
        total_generated: Total number of generated requirements evaluated.
        total_ground_truth: Total number of ground truth requirements.
        precision: TP / (TP + FP). Fraction of generated that are correct.
        recall: TP / (TP + FN). Fraction of GT that were found.
        f1_score: Harmonic mean of precision and recall.
        hallucination_rate: FP / total_generated. Fraction of generated that are made up.
        matched_pairs: List of (generated_id, ground_truth_id, similarity) for matches.
    """

    true_positives: int
    false_positives: int
    false_negatives: int
    partial_matches: int
    total_generated: int
    total_ground_truth: int
    precision: float
    recall: float
    f1_score: float
    hallucination_rate: float
    matched_pairs: list[tuple[str, str, float]] = field(default_factory=list)

    def to_evaluation_result(self) -> EvaluationResult:
        """Convert to EvaluationResult for compatibility with existing schemas."""
        return EvaluationResult(
            precision=self.precision,
            recall=self.recall,
            f1_score=self.f1_score,
            hallucination_rate=self.hallucination_rate,
            true_positives=self.true_positives,
            false_positives=self.false_positives,
            false_negatives=self.false_negatives,
            matched_requirements=self.matched_pairs,
        )

    def summary(self) -> str:
        """Generate a human-readable summary of the metrics."""
        return (
            f"Metrics Summary:\n"
            f"  Precision:         {self.precision:.2%}\n"
            f"  Recall:            {self.recall:.2%}\n"
            f"  F1 Score:          {self.f1_score:.2%}\n"
            f"  Hallucination Rate: {self.hallucination_rate:.2%}\n"
            f"\n"
            f"  True Positives:    {self.true_positives}\n"
            f"  False Positives:   {self.false_positives}\n"
            f"  False Negatives:   {self.false_negatives}\n"
            f"  Partial Matches:   {self.partial_matches}\n"
            f"\n"
            f"  Generated: {self.total_generated}, Ground Truth: {self.total_ground_truth}"
        )


@dataclass
class ComparisonResult:
    """Result of comparing two evaluation conditions (e.g., RAG vs Baseline).

    Attributes:
        baseline_metrics: Metrics from baseline (zero-shot) generation.
        rag_metrics: Metrics from RAG-enhanced generation.
        precision_delta: RAG precision - Baseline precision.
        recall_delta: RAG recall - Baseline recall.
        f1_delta: RAG F1 - Baseline F1.
        hallucination_delta: RAG hallucination rate - Baseline (negative is better).
        precision_improvement_pct: Percentage improvement in precision.
        recall_improvement_pct: Percentage improvement in recall.
        f1_improvement_pct: Percentage improvement in F1.
        meets_threshold: True if RAG F1 >= Baseline F1 * improvement_threshold.
        improvement_threshold: The threshold used (default 1.20 for 20% improvement).
    """

    baseline_metrics: MetricsBreakdown
    rag_metrics: MetricsBreakdown
    precision_delta: float
    recall_delta: float
    f1_delta: float
    hallucination_delta: float
    precision_improvement_pct: float
    recall_improvement_pct: float
    f1_improvement_pct: float
    meets_threshold: bool
    improvement_threshold: float

    def summary(self) -> str:
        """Generate a human-readable comparison summary."""
        status = "✓ MEETS" if self.meets_threshold else "✗ DOES NOT MEET"
        threshold_pct = (self.improvement_threshold - 1) * 100

        return (
            f"RAG vs Baseline Comparison:\n"
            f"\n"
            f"                    Baseline    RAG         Delta       Improvement\n"
            f"  Precision:        {self.baseline_metrics.precision:>6.2%}      {self.rag_metrics.precision:>6.2%}      {self.precision_delta:>+7.2%}     {self.precision_improvement_pct:>+6.1f}%\n"
            f"  Recall:           {self.baseline_metrics.recall:>6.2%}      {self.rag_metrics.recall:>6.2%}      {self.recall_delta:>+7.2%}     {self.recall_improvement_pct:>+6.1f}%\n"
            f"  F1 Score:         {self.baseline_metrics.f1_score:>6.2%}      {self.rag_metrics.f1_score:>6.2%}      {self.f1_delta:>+7.2%}     {self.f1_improvement_pct:>+6.1f}%\n"
            f"  Hallucination:    {self.baseline_metrics.hallucination_rate:>6.2%}      {self.rag_metrics.hallucination_rate:>6.2%}      {self.hallucination_delta:>+7.2%}\n"
            f"\n"
            f"  Thesis Target ({threshold_pct:.0f}% F1 improvement): {status}\n"
        )


class MetricsCalculator:
    """Calculator for evaluation metrics from match results.

    Computes Precision, Recall, F1, and hallucination rate from the
    MatchResult objects produced by SemanticMatcher. Also provides
    comparison utilities for RAG vs baseline analysis.

    Example:
        >>> calculator = MetricsCalculator()
        >>> matches = matcher.match_requirements(generated, ground_truth)
        >>> metrics = calculator.calculate(matches, len(ground_truth))
        >>> print(metrics.summary())
    """

    def calculate(
        self,
        matches: list[MatchResult],
        total_ground_truth: int,
    ) -> MetricsBreakdown:
        """Calculate metrics from match results.

        Args:
            matches: List of MatchResult objects from SemanticMatcher.
            total_ground_truth: Total number of ground truth requirements.
                This is needed because some GT may not be matched at all.

        Returns:
            MetricsBreakdown with all computed metrics.

        Note:
            - TP = count of MATCH results (similarity >= match_threshold)
            - FP = count of NO_MATCH results (hallucinations)
            - FN = total_ground_truth - number of unique GT matched
            - Partial matches are counted separately (not in TP or FP)
        """
        if not matches and total_ground_truth == 0:
            # Edge case: no generated, no ground truth
            return MetricsBreakdown(
                true_positives=0,
                false_positives=0,
                false_negatives=0,
                partial_matches=0,
                total_generated=0,
                total_ground_truth=0,
                precision=1.0,  # No FP when nothing generated
                recall=1.0,  # No FN when no GT exists
                f1_score=1.0,
                hallucination_rate=0.0,
                matched_pairs=[],
            )

        # Count match types
        true_positives = 0
        false_positives = 0
        partial_matches = 0
        matched_pairs: list[tuple[str, str, float]] = []
        matched_gt_ids: set[str] = set()

        for match in matches:
            if match.match_type == MatchType.MATCH:
                true_positives += 1
                if match.ground_truth_id:
                    matched_gt_ids.add(match.ground_truth_id)
                    matched_pairs.append(
                        (match.generated_id, match.ground_truth_id, match.similarity_score)
                    )
            elif match.match_type == MatchType.PARTIAL:
                partial_matches += 1
                # Partial matches also consume a GT
                if match.ground_truth_id:
                    matched_gt_ids.add(match.ground_truth_id)
            else:  # NO_MATCH
                false_positives += 1

        # False negatives = GT requirements not matched by any generated
        # Note: Both MATCH and PARTIAL consume GT, so FN excludes both
        false_negatives = total_ground_truth - len(matched_gt_ids)

        total_generated = len(matches)

        # Calculate metrics with division-by-zero protection
        precision = self._safe_divide(true_positives, true_positives + false_positives)
        recall = self._safe_divide(true_positives, true_positives + false_negatives)
        f1_score = self._safe_divide(2 * precision * recall, precision + recall)
        hallucination_rate = self._safe_divide(false_positives, total_generated)

        return MetricsBreakdown(
            true_positives=true_positives,
            false_positives=false_positives,
            false_negatives=false_negatives,
            partial_matches=partial_matches,
            total_generated=total_generated,
            total_ground_truth=total_ground_truth,
            precision=precision,
            recall=recall,
            f1_score=f1_score,
            hallucination_rate=hallucination_rate,
            matched_pairs=matched_pairs,
        )

    def compare_conditions(
        self,
        baseline: MetricsBreakdown,
        rag: MetricsBreakdown,
        improvement_threshold: float = 1.20,
    ) -> ComparisonResult:
        """Compare RAG metrics against baseline metrics.

        Args:
            baseline: Metrics from baseline (zero-shot) generation.
            rag: Metrics from RAG-enhanced generation.
            improvement_threshold: Required F1 improvement factor (default 1.20 = 20%).

        Returns:
            ComparisonResult with deltas, improvements, and threshold check.
        """
        # Calculate deltas (positive = RAG is better, except for hallucination)
        precision_delta = rag.precision - baseline.precision
        recall_delta = rag.recall - baseline.recall
        f1_delta = rag.f1_score - baseline.f1_score
        hallucination_delta = rag.hallucination_rate - baseline.hallucination_rate

        # Calculate percentage improvements
        precision_improvement_pct = self._percentage_change(
            baseline.precision, rag.precision
        )
        recall_improvement_pct = self._percentage_change(baseline.recall, rag.recall)
        f1_improvement_pct = self._percentage_change(baseline.f1_score, rag.f1_score)

        # Check if RAG meets the improvement threshold
        # Thesis target: RAG F1 >= Baseline F1 * 1.20 (20% improvement)
        if baseline.f1_score == 0:
            # If baseline is 0, any positive RAG F1 meets threshold
            meets_threshold = rag.f1_score > 0
        else:
            meets_threshold = rag.f1_score >= baseline.f1_score * improvement_threshold

        return ComparisonResult(
            baseline_metrics=baseline,
            rag_metrics=rag,
            precision_delta=precision_delta,
            recall_delta=recall_delta,
            f1_delta=f1_delta,
            hallucination_delta=hallucination_delta,
            precision_improvement_pct=precision_improvement_pct,
            recall_improvement_pct=recall_improvement_pct,
            f1_improvement_pct=f1_improvement_pct,
            meets_threshold=meets_threshold,
            improvement_threshold=improvement_threshold,
        )

    @staticmethod
    def _safe_divide(numerator: float, denominator: float) -> float:
        """Safely divide, returning 0.0 if denominator is 0."""
        if denominator == 0:
            return 0.0
        return numerator / denominator

    @staticmethod
    def _percentage_change(old_value: float, new_value: float) -> float:
        """Calculate percentage change from old to new value.

        Returns:
            Percentage change (e.g., 20.0 for 20% improvement).
            Returns 0.0 if old_value is 0 and new_value is also 0.
            Returns 100.0 if old_value is 0 but new_value is positive.
        """
        if old_value == 0:
            if new_value == 0:
                return 0.0
            return 100.0  # Infinite improvement, cap at 100%
        return ((new_value - old_value) / old_value) * 100

```

---

## src/secreqgen/evaluation/report.py (349 lines)

```python
"""Evaluation report generator.

Generates detailed reports from evaluation pipeline results for
thesis documentation and analysis.
"""

from __future__ import annotations

import json
import logging
from datetime import datetime
from pathlib import Path
from typing import TYPE_CHECKING, Any, Optional

if TYPE_CHECKING:
    from secreqgen.evaluation.pipeline import EvaluationPipelineResult, StoryEvaluationResult

logger = logging.getLogger(__name__)


class EvaluationReportGenerator:
    """Generates evaluation reports in multiple formats.

    Creates detailed reports from EvaluationPipelineResult for:
    - Human review (Markdown)
    - Data analysis (JSON)
    - Quick summary (text)

    Reports include:
    - Per-story breakdown with metrics
    - Aggregate metrics comparison
    - Partial matches flagged for manual review
    - Sample generated requirements for qualitative analysis

    Example:
        >>> generator = EvaluationReportGenerator(Path("docs/evaluation_results"))
        >>> paths = generator.generate_full_report(result, "bitwarden_eval")
        >>> print(f"Reports written to: {paths}")
    """

    def __init__(
        self,
        output_dir: Path,
        create_dirs: bool = True,
    ) -> None:
        """Initialize the report generator.

        Args:
            output_dir: Directory for report output.
            create_dirs: Whether to create directories if missing.
        """
        self.output_dir = Path(output_dir)
        self.create_dirs = create_dirs

    def generate_full_report(
        self,
        result: EvaluationPipelineResult,
        base_filename: str,
        include_samples: bool = True,
        max_samples_per_story: int = 3,
    ) -> list[Path]:
        """Generate complete reports in multiple formats.

        Args:
            result: The evaluation pipeline result.
            base_filename: Base name for report files.
            include_samples: Whether to include sample requirements.
            max_samples_per_story: Max samples to include per story.

        Returns:
            List of paths to generated report files.
        """
        if self.create_dirs:
            self.output_dir.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename_base = f"{base_filename}_{timestamp}"

        paths = []

        # Generate Markdown report (human-readable)
        md_path = self._write_markdown_report(
            result, filename_base, include_samples, max_samples_per_story
        )
        paths.append(md_path)

        # Generate JSON report (data analysis)
        json_path = self._write_json_report(result, filename_base)
        paths.append(json_path)

        logger.info(f"Generated {len(paths)} report files in {self.output_dir}")
        return paths

    def _write_markdown_report(
        self,
        result: EvaluationPipelineResult,
        filename_base: str,
        include_samples: bool,
        max_samples: int,
    ) -> Path:
        """Generate Markdown report for human review."""
        lines = []

        # Header
        lines.append("# Evaluation Report: RAG vs Baseline Comparison")
        lines.append("")
        lines.append(f"**Generated:** {result.run_timestamp.strftime('%Y-%m-%d %H:%M:%S')}")
        lines.append(f"**Stories Evaluated:** {result.total_stories}")
        lines.append("")

        # Thesis result summary
        if result.meets_thesis_target:
            lines.append("> **THESIS TARGET MET** - RAG shows significant improvement over baseline")
        else:
            lines.append("> **THESIS TARGET NOT MET** - RAG does not meet 20% F1 improvement threshold")
        lines.append("")

        # Aggregate metrics table
        lines.append("## Aggregate Metrics")
        lines.append("")
        lines.append("| Metric | Baseline | RAG | Delta | Improvement |")
        lines.append("|--------|----------|-----|-------|-------------|")

        comp = result.comparison
        lines.append(
            f"| Precision | {result.aggregate_baseline_metrics.precision:.2%} | "
            f"{result.aggregate_rag_metrics.precision:.2%} | "
            f"{comp.precision_delta:+.2%} | {comp.precision_improvement_pct:+.1f}% |"
        )
        lines.append(
            f"| Recall | {result.aggregate_baseline_metrics.recall:.2%} | "
            f"{result.aggregate_rag_metrics.recall:.2%} | "
            f"{comp.recall_delta:+.2%} | {comp.recall_improvement_pct:+.1f}% |"
        )
        lines.append(
            f"| F1 Score | {result.aggregate_baseline_metrics.f1_score:.2%} | "
            f"{result.aggregate_rag_metrics.f1_score:.2%} | "
            f"{comp.f1_delta:+.2%} | {comp.f1_improvement_pct:+.1f}% |"
        )
        lines.append(
            f"| Hallucination Rate | {result.aggregate_baseline_metrics.hallucination_rate:.2%} | "
            f"{result.aggregate_rag_metrics.hallucination_rate:.2%} | "
            f"{comp.hallucination_delta:+.2%} | - |"
        )
        lines.append("")

        # Generation counts
        lines.append("### Generation Summary")
        lines.append("")
        lines.append(f"- **Baseline Requirements Generated:** {result.aggregate_baseline_metrics.total_generated}")
        lines.append(f"- **RAG Requirements Generated:** {result.aggregate_rag_metrics.total_generated}")
        lines.append(f"- **Ground Truth Requirements:** {result.aggregate_baseline_metrics.total_ground_truth}")
        lines.append("")

        # Per-story breakdown
        lines.append("## Per-Story Results")
        lines.append("")

        for story_result in result.per_story_results:
            lines.append(f"### {story_result.story_id}: {story_result.story_title}")
            lines.append("")
            lines.append(f"**Ground Truth:** {story_result.ground_truth_count} requirements")
            lines.append("")

            # Story metrics table
            lines.append("| Mode | Generated | TP | FP | FN | Precision | Recall | F1 |")
            lines.append("|------|-----------|----|----|----|-----------|---------|----|")

            bm = story_result.baseline_metrics
            lines.append(
                f"| Baseline | {bm.total_generated} | {bm.true_positives} | "
                f"{bm.false_positives} | {bm.false_negatives} | "
                f"{bm.precision:.2%} | {bm.recall:.2%} | {bm.f1_score:.2%} |"
            )

            rm = story_result.rag_metrics
            lines.append(
                f"| RAG | {rm.total_generated} | {rm.true_positives} | "
                f"{rm.false_positives} | {rm.false_negatives} | "
                f"{rm.precision:.2%} | {rm.recall:.2%} | {rm.f1_score:.2%} |"
            )
            lines.append("")

            # Sample requirements (if enabled)
            if include_samples and story_result.rag_result:
                lines.append("**Sample RAG Requirements:**")
                lines.append("")
                for req in story_result.rag_result.requirements[:max_samples]:
                    lines.append(f"- **{req.title}** ({req.asvs_category.value})")
                    lines.append(f"  - {req.description[:200]}...")
                lines.append("")

        # Partial matches section
        partials = result.get_partial_matches()
        if partials:
            lines.append("## Partial Matches (Manual Review Required)")
            lines.append("")
            lines.append("These matches scored between 0.70-0.85 similarity and need human review:")
            lines.append("")
            lines.append("| Story | Generated | Ground Truth | Similarity |")
            lines.append("|-------|-----------|--------------|------------|")

            for story_id, match in partials:
                gen_text = match.generated_text[:50] + "..." if len(match.generated_text) > 50 else match.generated_text
                gt_text = (match.ground_truth_text[:50] + "...") if match.ground_truth_text and len(match.ground_truth_text) > 50 else (match.ground_truth_text or "N/A")
                lines.append(f"| {story_id} | {gen_text} | {gt_text} | {match.similarity_score:.3f} |")
            lines.append("")

        # Configuration used
        lines.append("## Configuration")
        lines.append("")
        lines.append("```yaml")
        for key, value in result.config.items():
            lines.append(f"{key}: {value}")
        lines.append("```")
        lines.append("")

        # Write file
        path = self.output_dir / f"{filename_base}.md"
        path.write_text("\n".join(lines), encoding="utf-8")
        logger.info(f"Wrote Markdown report: {path}")
        return path

    def _write_json_report(
        self,
        result: EvaluationPipelineResult,
        filename_base: str,
    ) -> Path:
        """Generate JSON report for data analysis."""
        data = self._result_to_dict(result)

        path = self.output_dir / f"{filename_base}.json"
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, default=str)

        logger.info(f"Wrote JSON report: {path}")
        return path

    def _result_to_dict(self, result: EvaluationPipelineResult) -> dict[str, Any]:
        """Convert evaluation result to a serializable dictionary."""
        return {
            "run_timestamp": result.run_timestamp.isoformat(),
            "total_stories": result.total_stories,
            "meets_thesis_target": result.meets_thesis_target,
            "config": result.config,
            "aggregate_metrics": {
                "baseline": self._metrics_to_dict(result.aggregate_baseline_metrics),
                "rag": self._metrics_to_dict(result.aggregate_rag_metrics),
            },
            "comparison": {
                "precision_delta": result.comparison.precision_delta,
                "recall_delta": result.comparison.recall_delta,
                "f1_delta": result.comparison.f1_delta,
                "hallucination_delta": result.comparison.hallucination_delta,
                "precision_improvement_pct": result.comparison.precision_improvement_pct,
                "recall_improvement_pct": result.comparison.recall_improvement_pct,
                "f1_improvement_pct": result.comparison.f1_improvement_pct,
                "improvement_threshold": result.comparison.improvement_threshold,
            },
            "per_story_results": [
                self._story_result_to_dict(sr) for sr in result.per_story_results
            ],
            "partial_matches": [
                {
                    "story_id": story_id,
                    "generated_id": match.generated_id,
                    "generated_text": match.generated_text,
                    "ground_truth_id": match.ground_truth_id,
                    "ground_truth_text": match.ground_truth_text,
                    "similarity_score": match.similarity_score,
                }
                for story_id, match in result.get_partial_matches()
            ],
        }

    def _metrics_to_dict(self, metrics) -> dict[str, Any]:
        """Convert MetricsBreakdown to dictionary."""
        return {
            "true_positives": metrics.true_positives,
            "false_positives": metrics.false_positives,
            "false_negatives": metrics.false_negatives,
            "partial_matches": metrics.partial_matches,
            "total_generated": metrics.total_generated,
            "total_ground_truth": metrics.total_ground_truth,
            "precision": metrics.precision,
            "recall": metrics.recall,
            "f1_score": metrics.f1_score,
            "hallucination_rate": metrics.hallucination_rate,
        }

    def _story_result_to_dict(self, sr: StoryEvaluationResult) -> dict[str, Any]:
        """Convert StoryEvaluationResult to dictionary."""
        return {
            "story_id": sr.story_id,
            "story_title": sr.story_title,
            "ground_truth_count": sr.ground_truth_count,
            "baseline_requirement_count": sr.baseline_requirement_count,
            "rag_requirement_count": sr.rag_requirement_count,
            "baseline_metrics": self._metrics_to_dict(sr.baseline_metrics),
            "rag_metrics": self._metrics_to_dict(sr.rag_metrics),
            "baseline_matches": [
                {
                    "generated_id": m.generated_id,
                    "ground_truth_id": m.ground_truth_id,
                    "similarity_score": m.similarity_score,
                    "match_type": m.match_type.value,
                }
                for m in sr.baseline_matches
            ],
            "rag_matches": [
                {
                    "generated_id": m.generated_id,
                    "ground_truth_id": m.ground_truth_id,
                    "similarity_score": m.similarity_score,
                    "match_type": m.match_type.value,
                }
                for m in sr.rag_matches
            ],
        }

    def generate_summary(self, result: EvaluationPipelineResult) -> str:
        """Generate a quick text summary suitable for console output.

        Args:
            result: The evaluation pipeline result.

        Returns:
            Multi-line summary string.
        """
        return result.summary()


def write_evaluation_report(
    result: EvaluationPipelineResult,
    output_dir: str | Path,
    base_filename: str = "evaluation",
) -> list[Path]:
    """Convenience function to write evaluation reports.

    Args:
        result: The evaluation pipeline result.
        output_dir: Directory for report output.
        base_filename: Base name for report files.

    Returns:
        List of paths to generated files.
    """
    generator = EvaluationReportGenerator(Path(output_dir))
    return generator.generate_full_report(result, base_filename)

```
