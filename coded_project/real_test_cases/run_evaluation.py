#!/usr/bin/env python3
"""
Real-World Test Case Evaluation Runner

This script runs SecReqGen evaluation on real-world open-source projects
to compare RAG vs baseline (zero-shot) security requirements generation.

Usage:
    python run_evaluation.py --project keycloak
    python run_evaluation.py --all
    python run_evaluation.py --phase 1
"""

import argparse
import json
import logging
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# Project base paths
SCRIPT_DIR = Path(__file__).parent
SECREQGEN_DIR = SCRIPT_DIR.parent / "secreqgen"
PYTHON = SECREQGEN_DIR / ".venv" / "bin" / "python"

# Phase definitions
PHASE_1_PROJECTS = ["keycloak", "strapi", "nextcloud"]
PHASE_2_PROJECTS = ["gitlab", "bitwarden", "mattermost", "grafana"]
PHASE_3_PROJECTS = ["mastodon", "joomla", "discourse"]
ALL_PROJECTS = PHASE_1_PROJECTS + PHASE_2_PROJECTS + PHASE_3_PROJECTS


def check_prerequisites() -> bool:
    """Check if required services and files are available."""
    errors = []

    # Check Python venv
    if not PYTHON.exists():
        errors.append(f"Python venv not found at {PYTHON}")

    # Check Ollama
    try:
        result = subprocess.run(
            ["ollama", "list"],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode != 0:
            errors.append("Ollama is not running. Start with: ollama serve")
        elif "llama3:8b" not in result.stdout.lower():
            logger.warning("llama3:8b model not found. You may need to pull it.")
    except FileNotFoundError:
        errors.append("Ollama not installed")
    except subprocess.TimeoutExpired:
        errors.append("Ollama not responding")

    if errors:
        for error in errors:
            logger.error(error)
        return False

    return True


def run_project_evaluation(
    project_name: str,
    output_dir: Optional[Path] = None,
    vectorstore_path: Optional[str] = None,
    context_file: Optional[Path] = None,
) -> dict:
    """Run evaluation for a single project.

    Args:
        project_name: Name of the project (e.g., 'keycloak')
        output_dir: Directory to save results
        vectorstore_path: Path to ChromaDB vector store for RAG
        context_file: Optional system context YAML file

    Returns:
        Dictionary with evaluation results summary
    """
    project_dir = SCRIPT_DIR / project_name

    # Validate project directory
    if not project_dir.exists():
        logger.error(f"Project directory not found: {project_dir}")
        return {"status": "error", "message": "Project directory not found"}

    stories_file = project_dir / "user_stories.json"
    ground_truth_file = project_dir / "ground_truth.json"
    context_file = context_file or project_dir / "system_context.yaml"

    for f in [stories_file, ground_truth_file]:
        if not f.exists():
            logger.error(f"Required file not found: {f}")
            return {"status": "error", "message": f"Missing file: {f.name}"}

    # Set up output directory
    if output_dir is None:
        output_dir = project_dir / "results" / datetime.now().strftime("%Y%m%d_%H%M%S")
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info(f"=" * 60)
    logger.info(f"Running evaluation for: {project_name.upper()}")
    logger.info(f"=" * 60)
    logger.info(f"User stories: {stories_file}")
    logger.info(f"Ground truth: {ground_truth_file}")
    logger.info(f"Output dir: {output_dir}")

    # Build command
    cmd = [
        str(PYTHON), "-m", "secreqgen",
        "evaluate", "run",
        str(stories_file),
        str(ground_truth_file),
        "--output", str(output_dir),
    ]

    # Add context if available
    if context_file and context_file.exists():
        cmd.extend(["--context", str(context_file)])
        logger.info(f"System context: {context_file}")

    # Add vectorstore for RAG if specified
    if vectorstore_path:
        cmd.extend(["--vectorstore", vectorstore_path])
        logger.info(f"Vector store: {vectorstore_path}")

    # Run evaluation
    logger.info(f"Running command: {' '.join(cmd)}")

    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=600,  # 10 minute timeout per project
            cwd=SECREQGEN_DIR
        )

        # Log output
        if result.stdout:
            logger.info("STDOUT:")
            for line in result.stdout.split('\n'):
                logger.info(f"  {line}")

        if result.returncode != 0:
            logger.error(f"Evaluation failed with code {result.returncode}")
            if result.stderr:
                logger.error(f"STDERR: {result.stderr}")
            return {
                "status": "error",
                "project": project_name,
                "returncode": result.returncode,
                "stderr": result.stderr,
            }

        # Parse results
        results_file = output_dir / "evaluation_results.json"
        if results_file.exists():
            with open(results_file) as f:
                results = json.load(f)

            return {
                "status": "success",
                "project": project_name,
                "output_dir": str(output_dir),
                "results": results
            }
        else:
            logger.warning("Results file not created - checking for markdown report")
            md_files = list(output_dir.glob("*.md"))
            return {
                "status": "partial",
                "project": project_name,
                "output_dir": str(output_dir),
                "files": [str(f) for f in md_files]
            }

    except subprocess.TimeoutExpired:
        logger.error(f"Evaluation timed out for {project_name}")
        return {"status": "timeout", "project": project_name}
    except Exception as e:
        logger.exception(f"Error running evaluation for {project_name}")
        return {"status": "error", "project": project_name, "message": str(e)}


def run_baseline_only(project_name: str) -> dict:
    """Run baseline (zero-shot) evaluation only - no RAG.

    This is useful when no vector store is available.
    """
    return run_project_evaluation(
        project_name=project_name,
        vectorstore_path=None  # No RAG
    )


def compile_summary(results: list[dict], output_file: Path) -> None:
    """Compile all project results into a summary report."""
    summary = {
        "run_timestamp": datetime.now().isoformat(),
        "total_projects": len(results),
        "successful": sum(1 for r in results if r.get("status") == "success"),
        "failed": sum(1 for r in results if r.get("status") != "success"),
        "projects": {}
    }

    for result in results:
        project = result.get("project", "unknown")
        if result.get("status") == "success" and "results" in result:
            proj_results = result["results"]
            summary["projects"][project] = {
                "status": "success",
                "baseline_f1": proj_results.get("baseline_metrics", {}).get("f1_score", 0),
                "rag_f1": proj_results.get("rag_metrics", {}).get("f1_score", 0),
                "improvement": proj_results.get("comparison", {}).get("f1_improvement_pct", 0),
                "meets_thesis_target": proj_results.get("meets_thesis_target", False),
            }
        else:
            summary["projects"][project] = {
                "status": result.get("status", "unknown"),
                "message": result.get("message", result.get("stderr", "")),
            }

    with open(output_file, "w") as f:
        json.dump(summary, f, indent=2)

    logger.info(f"Summary written to: {output_file}")

    # Print summary
    print("\n" + "=" * 60)
    print("EVALUATION SUMMARY")
    print("=" * 60)
    print(f"Total Projects: {summary['total_projects']}")
    print(f"Successful: {summary['successful']}")
    print(f"Failed: {summary['failed']}")
    print("\nPer-Project Results:")
    print("-" * 60)

    for project, data in summary["projects"].items():
        if data["status"] == "success":
            print(f"  {project}:")
            print(f"    Baseline F1: {data['baseline_f1']:.2%}")
            print(f"    RAG F1: {data['rag_f1']:.2%}")
            print(f"    Improvement: {data['improvement']:+.1f}%")
            print(f"    Thesis Target Met: {'YES' if data['meets_thesis_target'] else 'NO'}")
        else:
            print(f"  {project}: {data['status']} - {data.get('message', '')[:50]}")

    print("=" * 60)


def main():
    parser = argparse.ArgumentParser(
        description="Run SecReqGen evaluation on real-world test cases"
    )
    parser.add_argument(
        "--project", "-p",
        help="Run evaluation for a specific project",
        choices=ALL_PROJECTS
    )
    parser.add_argument(
        "--phase",
        type=int,
        choices=[1, 2, 3],
        help="Run all projects in a specific phase"
    )
    parser.add_argument(
        "--all", "-a",
        action="store_true",
        help="Run evaluation for all projects"
    )
    parser.add_argument(
        "--vectorstore", "-v",
        help="Path to ChromaDB vector store for RAG"
    )
    parser.add_argument(
        "--output", "-o",
        type=Path,
        help="Output directory for all results"
    )
    parser.add_argument(
        "--skip-prereq-check",
        action="store_true",
        help="Skip prerequisite checks"
    )

    args = parser.parse_args()

    # Determine which projects to run
    if args.project:
        projects = [args.project]
    elif args.phase == 1:
        projects = PHASE_1_PROJECTS
    elif args.phase == 2:
        projects = PHASE_2_PROJECTS
    elif args.phase == 3:
        projects = PHASE_3_PROJECTS
    elif args.all:
        projects = ALL_PROJECTS
    else:
        parser.print_help()
        print("\nNo projects specified. Use --project, --phase, or --all")
        sys.exit(1)

    # Check prerequisites
    if not args.skip_prereq_check:
        if not check_prerequisites():
            logger.error("Prerequisites not met. Fix the issues above and retry.")
            sys.exit(1)

    # Run evaluations
    results = []
    for project in projects:
        result = run_project_evaluation(
            project_name=project,
            output_dir=args.output / project if args.output else None,
            vectorstore_path=args.vectorstore,
        )
        results.append(result)

    # Compile summary
    summary_dir = args.output or SCRIPT_DIR / "results"
    summary_dir.mkdir(parents=True, exist_ok=True)
    summary_file = summary_dir / f"summary_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    compile_summary(results, summary_file)


if __name__ == "__main__":
    main()
