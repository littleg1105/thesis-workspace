#!/usr/bin/env python3
"""Per-project isolated evaluation script.

This script runs evaluation for each project with an ISOLATED knowledge base:
1. Clears the KB before each project
2. Ingests only that project's documentation
3. Runs RAG vs Baseline evaluation
4. Saves results to project-specific folder

Usage:
    python run_isolated_evaluation.py [--projects PROJECT1,PROJECT2] [--threshold 0.80]
"""

import argparse
import json
import subprocess
import sys
from pathlib import Path
from datetime import datetime

# Project list
ALL_PROJECTS = [
    "bitwarden", "discourse", "gitlab", "grafana", "joomla",
    "keycloak", "mastodon", "mattermost", "nextcloud", "strapi"
]

# Paths
BASE_DIR = Path(__file__).parent
EXTRACTED_DOCS_DIR = BASE_DIR / "extracted_docs_md"
SECREQGEN_DIR = BASE_DIR.parent / "secreqgen"


def run_command(cmd: list[str], description: str) -> tuple[int, str]:
    """Run a command and return exit code and output."""
    print(f"  → {description}...")
    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        cwd=SECREQGEN_DIR,
        env={
            **dict(__import__('os').environ),
            "PYTHONPATH": str(SECREQGEN_DIR / "src")
        }
    )
    if result.returncode != 0:
        print(f"    ✗ Failed: {result.stderr[:200]}")
    return result.returncode, result.stdout + result.stderr


def clear_kb() -> bool:
    """Clear the knowledge base."""
    cmd = [
        sys.executable, "-m", "secreqgen", "ingest", "clear", "--force"
    ]
    code, _ = run_command(cmd, "Clearing KB")
    return code == 0


def ingest_system_context(project_dir: Path) -> bool:
    """Ingest the project's system_context.yaml."""
    context_file = project_dir / "system_context.yaml"
    if not context_file.exists():
        print(f"    ⚠ No system_context.yaml found")
        return True  # Not an error, just no context

    cmd = [
        sys.executable, "-m", "secreqgen", "ingest", "system-context",
        str(context_file)
    ]
    code, _ = run_command(cmd, f"Ingesting {context_file.name}")
    return code == 0


def ingest_project_docs(project: str) -> int:
    """Ingest project-specific documentation. Returns chunk count."""
    docs_dir = EXTRACTED_DOCS_DIR / project
    if not docs_dir.exists():
        print(f"    ⚠ No extracted docs for {project}")
        return 0

    md_files = list(docs_dir.glob("*.md"))
    if not md_files:
        print(f"    ⚠ No markdown files in {docs_dir}")
        return 0

    cmd = [
        sys.executable, "-m", "secreqgen", "ingest", "documents",
        str(docs_dir), "--type", "architecture"
    ]
    code, output = run_command(cmd, f"Ingesting {len(md_files)} docs from {project}")

    # Try to extract chunk count from output
    if "chunks" in output.lower():
        import re
        match = re.search(r'(\d+)\s*chunks?', output.lower())
        if match:
            return int(match.group(1))

    return len(md_files) * 5  # Estimate ~5 chunks per doc


def run_evaluation(project: str, project_dir: Path, output_dir: Path, threshold: float) -> dict:
    """Run evaluation for a project."""
    stories_file = project_dir / "user_stories.json"
    gt_file = project_dir / "ground_truth.json"

    if not stories_file.exists() or not gt_file.exists():
        return {"error": "Missing stories or ground truth files"}

    output_dir.mkdir(parents=True, exist_ok=True)

    cmd = [
        sys.executable, "-m", "secreqgen", "evaluate", "run",
        str(stories_file),
        str(gt_file),
        "-o", str(output_dir),
        "--match-threshold", str(threshold),
        "-n", f"{project}_isolated"
    ]

    code, output = run_command(cmd, f"Running evaluation")

    # Parse results from output
    result = {
        "success": code == 0,
        "output": output[-500:] if len(output) > 500 else output
    }

    # Try to find the JSON result file
    json_files = list(output_dir.glob(f"{project}_isolated_*.json"))
    if json_files:
        latest = max(json_files, key=lambda f: f.stat().st_mtime)
        with open(latest) as f:
            result["data"] = json.load(f)

    return result


def evaluate_project(project: str, threshold: float) -> dict:
    """Run complete isolated evaluation for a single project."""
    print(f"\n{'='*60}")
    print(f"EVALUATING: {project.upper()}")
    print(f"{'='*60}")

    project_dir = BASE_DIR / project
    output_dir = project_dir / "results_isolated"

    result = {
        "project": project,
        "timestamp": datetime.now().isoformat(),
        "threshold": threshold,
        "kb_chunks": 0,
        "has_docs": False,
    }

    # Step 1: Clear KB
    if not clear_kb():
        result["error"] = "Failed to clear KB"
        return result

    # Step 2: Ingest system context
    ingest_system_context(project_dir)

    # Step 3: Ingest project docs (if available)
    chunk_count = ingest_project_docs(project)
    result["kb_chunks"] = chunk_count
    result["has_docs"] = chunk_count > 0

    # Step 4: Run evaluation
    eval_result = run_evaluation(project, project_dir, output_dir, threshold)
    result.update(eval_result)

    # Extract key metrics if available
    if "data" in result:
        data = result["data"]
        agg = data.get("aggregate_metrics", {})
        baseline = agg.get("baseline", {})
        rag = agg.get("rag", {})

        result["baseline_f1"] = baseline.get("f1_score", 0) * 100
        result["rag_f1"] = rag.get("f1_score", 0) * 100

        if result["baseline_f1"] > 0:
            result["improvement"] = ((result["rag_f1"] - result["baseline_f1"]) / result["baseline_f1"]) * 100
        elif result["rag_f1"] > 0:
            result["improvement"] = 100.0
        else:
            result["improvement"] = 0.0

        result["meets_target"] = result["improvement"] >= 20

        print(f"\n  Results:")
        print(f"    KB Chunks: {result['kb_chunks']}")
        print(f"    Baseline F1: {result['baseline_f1']:.1f}%")
        print(f"    RAG F1: {result['rag_f1']:.1f}%")
        print(f"    Improvement: {result['improvement']:+.1f}%")
        print(f"    Target Met: {'✓' if result['meets_target'] else '✗'}")

    return result


def main():
    parser = argparse.ArgumentParser(description="Run isolated per-project evaluation")
    parser.add_argument(
        "--projects",
        type=str,
        default=",".join(ALL_PROJECTS),
        help="Comma-separated list of projects to evaluate"
    )
    parser.add_argument(
        "--threshold",
        type=float,
        default=0.80,
        help="Match threshold for evaluation (default: 0.80)"
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=BASE_DIR / "isolated_evaluation_summary.json",
        help="Output file for summary"
    )

    args = parser.parse_args()
    projects = [p.strip() for p in args.projects.split(",")]

    print(f"Running isolated evaluation for {len(projects)} projects")
    print(f"Match threshold: {args.threshold}")
    print(f"Output: {args.output}")

    results = []
    for project in projects:
        if project not in ALL_PROJECTS:
            print(f"⚠ Unknown project: {project}, skipping")
            continue

        result = evaluate_project(project, args.threshold)
        results.append(result)

    # Summary
    print(f"\n{'='*60}")
    print("SUMMARY")
    print(f"{'='*60}")
    print(f"\n{'Project':<15} {'KB Chunks':>10} {'Baseline':>10} {'RAG':>10} {'Improve':>10} {'Target':>8}")
    print("-" * 70)

    for r in results:
        if "baseline_f1" in r:
            print(f"{r['project']:<15} {r['kb_chunks']:>10} {r['baseline_f1']:>9.1f}% {r['rag_f1']:>9.1f}% {r['improvement']:>+9.1f}% {'✓' if r['meets_target'] else '✗':>8}")
        else:
            print(f"{r['project']:<15} {'ERROR':>10}")

    # Save summary
    summary = {
        "timestamp": datetime.now().isoformat(),
        "threshold": args.threshold,
        "results": results
    }

    with open(args.output, "w") as f:
        json.dump(summary, f, indent=2, default=str)

    print(f"\nSummary saved to: {args.output}")


if __name__ == "__main__":
    main()
