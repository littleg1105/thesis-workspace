# Scripts: Pilot Drivers

Bash drivers that loop over projects, clear and re-ingest per-project KBs, then invoke `secreqgen evaluate compare-runs`.

- `per_project_pilot.sh` — pilot v2 driver (4 hand-curated projects, N=10).
- `run_full_eval_v3.sh` — pilot v3 driver (36 auto-bootstrapped projects, N=10) — paused after 12 projects due to F1-floor effect.
- `run_thesis_n20.sh` — Path A driver (10 hand-curated projects, N=20) — THE FINAL RUN.
- `run_thesis_n20_qwen36.sh` — cross-model sub-test driver (4 projects, designed N=20 but actually ran N=10).

---

## scripts/per_project_pilot.sh

```bash
#!/usr/bin/env bash
# Per-project ingest + pilot, for thesis multi-run comparison.
#
# Per project: clear the vectordb, ingest the project's own docs,
# run secreqgen evaluate compare-runs --pilot, save results.
#
# Lives in scripts/ — run from anywhere; resolves paths absolutely.
set -euo pipefail

REPO="/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/secreqgen"
TEST_CASES="/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases"
MODEL="qwen3:30b-a3b-instruct-2507-q4_K_M"

cd "$REPO"
export PYTHONPATH="$REPO/src"

# Per-project doc source paths. Only the 4 projects with ingestable
# material are listed; the other 6 have empty doc dirs and are
# skipped (they would still yield "no-RAG-effect" by construction).
declare -a PROJECTS=(
  "bitwarden|$TEST_CASES/bitwarden-test-data"
  "keycloak|$TEST_CASES/extracted_docs_md/keycloak"
  "nextcloud|$TEST_CASES/extracted_docs/nextcloud"
  "strapi|$TEST_CASES/extracted_docs_md/strapi"
)

run_one() {
  local proj="$1"
  local docs_dir="$2"
  echo
  echo "═════════════════════════════════════════════════════════════"
  echo "  $proj  ($(date +%H:%M:%S))"
  echo "═════════════════════════════════════════════════════════════"

  if [ ! -d "$docs_dir" ]; then
    echo "[skip] docs_dir not found: $docs_dir"
    return 0
  fi

  echo "--- 1. clearing vectordb ---"
  poetry run secreqgen ingest clear --force 2>&1 | tail -3

  echo "--- 2. ingesting $proj docs from $docs_dir ---"
  poetry run secreqgen ingest documents "$docs_dir" --type architecture 2>&1 | tail -10

  echo "--- 3. ingesting $proj system context ---"
  if [ -f "$TEST_CASES/$proj/system_context.yaml" ]; then
    poetry run secreqgen ingest system-context "$TEST_CASES/$proj/system_context.yaml" 2>&1 | tail -3
  fi

  echo "--- 4. running pilot (N=10 paired) ---"
  poetry run secreqgen evaluate compare-runs \
    "$TEST_CASES/$proj/user_stories.json" \
    "$TEST_CASES/$proj/ground_truth.json" \
    --pilot \
    --context "$TEST_CASES/$proj/system_context.yaml" \
    --model "$MODEL" \
    --output "$TEST_CASES/$proj/results_compare_runs_pilot_v2_kb_fixed" 2>&1 | tail -25
}

# Run all projects; on failure, continue with the next one.
for entry in "${PROJECTS[@]}"; do
  proj="${entry%%|*}"
  docs="${entry##*|}"
  if ! run_one "$proj" "$docs"; then
    echo "[warn] $proj failed; continuing"
  fi
done

echo
echo "═══ ALL PROJECTS DONE  $(date +%H:%M:%S) ═══"

```

---

## scripts/run_full_eval_v3.sh

```bash
#!/usr/bin/env bash
# Full pipeline: bootstrap a list of GitHub repos into evaluation
# datasets, then for each: clear vectordb, ingest project docs,
# run secreqgen evaluate compare-runs --pilot, save results.
#
# Designed to run unattended for several hours. Each project is
# self-contained — failure of one project does not abort the rest.
#
# Usage:
#   bash scripts/run_full_eval_v3.sh                 # all targets in repo_targets.txt
#   bash scripts/run_full_eval_v3.sh owner/repo      # one repo
#   FORCE=1 bash scripts/run_full_eval_v3.sh         # re-bootstrap even if exists
#
set -uo pipefail

REPO="/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/secreqgen"
TEST_CASES="/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases"
MODEL="${MODEL:-qwen3:30b-a3b-instruct-2507-q4_K_M}"
TARGETS_FILE="${TARGETS_FILE:-$REPO/scripts/repo_targets.txt}"
FORCE_FLAG=""
[ "${FORCE:-0}" = "1" ] && FORCE_FLAG="--force"

cd "$REPO"
export PYTHONPATH="$REPO/src"

# Ensure the .pth hidden-flag bug is worked around for this shell session.
PTH=".venv/lib/python3.13/site-packages/secreqgen.pth"
if [ -f "$PTH" ] && ls -lO@ "$PTH" 2>/dev/null | grep -q hidden; then
  c=$(cat "$PTH"); rm "$PTH"; printf '%s\n' "$c" > "$PTH"
fi

echo "═══════════════════════════════════════════════════════════════"
echo " SecReqGen full pipeline v3  ($(date '+%Y-%m-%d %H:%M:%S'))"
echo "═══════════════════════════════════════════════════════════════"
echo " Model: $MODEL"
echo " Targets: $TARGETS_FILE"
echo

# ─── Phase 1: bootstrap datasets for all targets ──────────────────────
if [ "$#" -gt 0 ]; then
  TARGETS_ARGS="$@"
  echo "[phase 1] bootstrapping ${#@} repos provided as args"
  poetry run python "$REPO/scripts/bootstrap_dataset.py" $FORCE_FLAG $TARGETS_ARGS
else
  if [ ! -f "$TARGETS_FILE" ]; then
    echo "FATAL: $TARGETS_FILE not found"; exit 1
  fi
  count=$(grep -vE '^\s*(#|$)' "$TARGETS_FILE" | wc -l | tr -d ' ')
  echo "[phase 1] bootstrapping $count repos from $TARGETS_FILE"
  poetry run python "$REPO/scripts/bootstrap_dataset.py" $FORCE_FLAG --from "$TARGETS_FILE"
fi

echo
echo "═══ phase 1 done; entering phase 2 (per-project pilots) ═══"
echo

# ─── Phase 2: for each bootstrapped project, ingest + pilot ──────────
# Walk every project dir in real_test_cases that has BOTH
# user_stories.json AND ground_truth.json AND a docs/ subdir we can
# ingest from.
SUCCEEDED=0
FAILED=0
SKIPPED=0
for proj_dir in "$TEST_CASES"/*; do
  [ -d "$proj_dir" ] || continue
  proj=$(basename "$proj_dir")

  # Skip the *-test-data and extracted_docs* helper dirs
  case "$proj" in
    *-test-data|extracted_docs|extracted_docs_md|repos|isolated_evaluation_summary.json|phase*|run_*|Examples.md)
      continue ;;
  esac

  US="$proj_dir/user_stories.json"
  GT="$proj_dir/ground_truth.json"
  CTX="$proj_dir/system_context.yaml"
  [ -f "$US" ] && [ -f "$GT" ] && [ -f "$CTX" ] || { echo "[skip] $proj — missing one of (user_stories, ground_truth, system_context)"; SKIPPED=$((SKIPPED+1)); continue; }

  OUT="$proj_dir/results_compare_runs_pilot_v3"
  if [ -d "$OUT" ] && [ -z "$FORCE_FLAG" ]; then
    echo "[skip] $proj — results_compare_runs_pilot_v3 already exists (FORCE=1 to redo)"
    SKIPPED=$((SKIPPED+1)); continue
  fi

  echo
  echo "═════════════════════════════════════════════════════════════"
  echo "  $proj  ($(date '+%H:%M:%S'))"
  echo "═════════════════════════════════════════════════════════════"

  # Pick the docs source: prefer the project's own docs/ if bootstrap
  # produced one, else fall back to *-test-data, extracted_docs_md, or
  # extracted_docs.
  DOCS_DIR=""
  for cand in "$proj_dir/docs" "$TEST_CASES/${proj}-test-data" "$TEST_CASES/extracted_docs_md/$proj" "$TEST_CASES/extracted_docs/$proj"; do
    [ -d "$cand" ] && [ -n "$(find "$cand" -type f \( -name '*.md' -o -name '*.rst' -o -name '*.txt' \) 2>/dev/null | head -1)" ] && DOCS_DIR="$cand" && break
  done
  if [ -z "$DOCS_DIR" ]; then
    echo "[skip] $proj — no doc source dir for ingestion"
    SKIPPED=$((SKIPPED+1)); continue
  fi
  echo "[$proj] doc source: $DOCS_DIR"

  echo "[$proj] clearing vectordb"
  poetry run secreqgen ingest clear --force >/dev/null 2>&1 || true

  echo "[$proj] ingesting docs"
  if ! poetry run secreqgen ingest documents "$DOCS_DIR" --type architecture 2>&1 | tail -5; then
    echo "[$proj] ingestion failed"; FAILED=$((FAILED+1)); continue
  fi

  echo "[$proj] ingesting system context"
  poetry run secreqgen ingest system-context "$CTX" 2>&1 | tail -3 || true

  echo "[$proj] running pilot (N=10 paired)"
  if poetry run secreqgen evaluate compare-runs \
      "$US" "$GT" \
      --pilot \
      --context "$CTX" \
      --model "$MODEL" \
      --output "$OUT" 2>&1 | tail -25; then
    SUCCEEDED=$((SUCCEEDED+1))
  else
    FAILED=$((FAILED+1))
  fi
done

echo
echo "═══════════════════════════════════════════════════════════════"
echo " ALL DONE  ($(date '+%Y-%m-%d %H:%M:%S'))"
echo "  succeeded: $SUCCEEDED"
echo "  failed:    $FAILED"
echo "  skipped:   $SKIPPED"
echo "═══════════════════════════════════════════════════════════════"

```

---

## scripts/run_thesis_n20.sh

```bash
#!/usr/bin/env bash
# Path A driver — thesis-grade N=20 paired evaluation of the 10 hand-
# curated projects. This is the run that gives the per-story Wilcoxon
# (the methodology's PRIMARY test) a real chance of clearing
# significance. Outputs go to results_compare_runs_thesis_n20/ so they
# coexist with the v2 (N=10) and v3 (N=10) results.
#
# Usage:
#   bash scripts/run_thesis_n20.sh                     # all 10 hand-curated
#   bash scripts/run_thesis_n20.sh keycloak bitwarden  # subset
#   FORCE=1 bash scripts/run_thesis_n20.sh             # redo even if results exist
#   N=30 bash scripts/run_thesis_n20.sh                # bump N (e.g., for one project)
#
set -uo pipefail

REPO="/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/secreqgen"
TEST_CASES="/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases"
MODEL="${MODEL:-qwen3:30b-a3b-instruct-2507-q4_K_M}"
N="${N:-20}"
FORCE="${FORCE:-0}"

cd "$REPO"
export PYTHONPATH="$REPO/src"

# Apply the .pth hidden-flag fix if needed (runs every session).
PTH=".venv/lib/python3.13/site-packages/secreqgen.pth"
if [ -f "$PTH" ] && /bin/ls -lO@ "$PTH" 2>/dev/null | grep -q hidden; then
  c=$(cat "$PTH"); rm "$PTH"; printf '%s\n' "$c" > "$PTH"
  echo "[setup] reset .pth hidden flag"
fi

# Order matters: small KB first so we get fast feedback on the weakest
# projects, then the rich-KB projects which take longer per generation.
DEFAULT_PROJECTS=(
  joomla discourse grafana mastodon mattermost gitlab   # 6 newly-fetched, small docs
  nextcloud strapi                                       # 2 small from v2
  bitwarden keycloak                                     # 2 large from v2
)

if [ "$#" -gt 0 ]; then
  PROJECTS=("$@")
else
  PROJECTS=("${DEFAULT_PROJECTS[@]}")
fi

# Per-project doc source resolver (preference order):
#   1. <proj>/docs/                       (the per-project bootstrap result)
#   2. <proj>-test-data/                  (the original hand-curated raw)
#   3. extracted_docs_md/<proj>/          (extracted markdowns)
#   4. extracted_docs/<proj>/             (extracted other)
resolve_docs() {
  local p="$1"
  for cand in \
    "$TEST_CASES/$p/docs" \
    "$TEST_CASES/${p}-test-data" \
    "$TEST_CASES/extracted_docs_md/$p" \
    "$TEST_CASES/extracted_docs/$p"; do
    [ -d "$cand" ] && [ -n "$(find "$cand" -type f \( -name '*.md' -o -name '*.rst' -o -name '*.txt' \) 2>/dev/null | head -1)" ] && { echo "$cand"; return; }
  done
}

echo "═══════════════════════════════════════════════════════════════"
echo " Path A — thesis-grade N=$N pilots  ($(date '+%Y-%m-%d %H:%M:%S'))"
echo "═══════════════════════════════════════════════════════════════"
echo " Model:    $MODEL"
echo " Projects: ${PROJECTS[*]}"
echo

SUCC=0; FAIL=0; SKIP=0
for proj in "${PROJECTS[@]}"; do
  PROJ_DIR="$TEST_CASES/$proj"
  US="$PROJ_DIR/user_stories.json"
  GT="$PROJ_DIR/ground_truth.json"
  CTX="$PROJ_DIR/system_context.yaml"
  OUT="$PROJ_DIR/results_compare_runs_thesis_n${N}"

  [ -f "$US" ] && [ -f "$GT" ] && [ -f "$CTX" ] || {
    echo "[$proj] skip — missing dataset file"; SKIP=$((SKIP+1)); continue
  }
  if [ -d "$OUT" ] && [ "$FORCE" != "1" ]; then
    echo "[$proj] skip — $OUT exists (FORCE=1 to redo)"; SKIP=$((SKIP+1)); continue
  fi

  DOCS_DIR=$(resolve_docs "$proj")
  if [ -z "$DOCS_DIR" ]; then
    echo "[$proj] skip — no doc source dir"; SKIP=$((SKIP+1)); continue
  fi

  echo
  echo "═════════════════════════════════════════════════════════════"
  echo "  $proj  ($(date '+%H:%M:%S'))   docs: $DOCS_DIR"
  echo "═════════════════════════════════════════════════════════════"

  echo "[$proj] clearing vectordb"
  poetry run secreqgen ingest clear --force >/dev/null 2>&1 || true

  echo "[$proj] ingesting docs from $DOCS_DIR"
  poetry run secreqgen ingest documents "$DOCS_DIR" --type architecture 2>&1 | grep -E "Stored|chunks|FAIL" | head

  echo "[$proj] ingesting system context"
  poetry run secreqgen ingest system-context "$CTX" >/dev/null 2>&1 || true

  echo "[$proj] running paired N=$N pilot"
  if poetry run secreqgen evaluate compare-runs \
       "$US" "$GT" \
       --runs "$N" \
       --context "$CTX" \
       --model "$MODEL" \
       --output "$OUT" 2>&1 | tail -25; then
    SUCC=$((SUCC+1))
  else
    FAIL=$((FAIL+1))
  fi
done

echo
echo "═══════════════════════════════════════════════════════════════"
echo " THESIS-GRADE RUN DONE  ($(date '+%Y-%m-%d %H:%M:%S'))"
echo "  succeeded: $SUCC"
echo "  failed:    $FAIL"
echo "  skipped:   $SKIP"
echo "═══════════════════════════════════════════════════════════════"

```

---

## scripts/run_thesis_n20_qwen36.sh

```bash
#!/usr/bin/env bash
# ─────────────────────────────────────────────────────────────────────
# THESIS SUB-TEST: cross-model validation of the multi-run methodology
# using qwen3.6:35b-a3b-coding-mxfp8 (a stronger, coding-specialised
# model) on a representative 4-project subset.
#
# Research question (sub-test):
#   Does the per-project RAG-helps-vs-hurts pattern observed under
#   qwen3:30b-a3b-instruct-2507-q4_K_M generalise to a different,
#   stronger base model?
#
# Project subset (one per category from the baseline n20 results):
#   keycloak    — strong positive (d_z=+1.54), the anchor (replicates 3x)
#   mastodon    — strong positive (d_z=+1.69), tiny KB (10 chunks)
#   mattermost  — strong negative (d_z=−0.99), tests if a coder model
#                 fixes / reverses / amplifies the negative
#   bitwarden   — null (d_z=+0.03), highest baseline F1 — tests the
#                 "stronger LLM = less RAG headroom" hypothesis
#
# Output dir per project:
#   real_test_cases/<proj>/results_compare_runs_thesis_n20_qwen36/
#
# Naming convention: every artefact relating to this sub-test contains
# the substring "qwen36" so it is unambiguously labelled in the
# filesystem, in figures, and in the thesis text.
#
# Usage:
#   bash scripts/run_thesis_n20_qwen36.sh                 # all 4 subset projects
#   bash scripts/run_thesis_n20_qwen36.sh keycloak        # one project
#   FORCE=1 bash scripts/run_thesis_n20_qwen36.sh         # redo even if results exist
#   N=10 bash scripts/run_thesis_n20_qwen36.sh keycloak   # smoke test at smaller N
# ─────────────────────────────────────────────────────────────────────
set -uo pipefail

REPO="/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/secreqgen"
TEST_CASES="/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases"
MODEL="${MODEL:-qwen3.6:35b-a3b-coding-mxfp8}"
N="${N:-20}"
FORCE="${FORCE:-0}"
# Allow override so different qwen3.6 variants don't overwrite each other's
# results. Default kept for backward compat with the original mxfp8 attempt.
OUTPUT_DIR_NAME="${OUTPUT_DIR_NAME:-results_compare_runs_thesis_n20_qwen36}"

cd "$REPO"
export PYTHONPATH="$REPO/src"

# Apply the .pth hidden-flag fix if needed (runs every session).
PTH=".venv/lib/python3.13/site-packages/secreqgen.pth"
if [ -f "$PTH" ] && /bin/ls -lO@ "$PTH" 2>/dev/null | grep -q hidden; then
  c=$(cat "$PTH"); rm "$PTH"; printf '%s\n' "$c" > "$PTH"
  echo "[setup] reset .pth hidden flag"
fi

# Subset, ordered: smallest KB first → fastest feedback first.
DEFAULT_PROJECTS=(mastodon mattermost bitwarden keycloak)

if [ "$#" -gt 0 ]; then
  PROJECTS=("$@")
else
  PROJECTS=("${DEFAULT_PROJECTS[@]}")
fi

resolve_docs() {
  local p="$1"
  for cand in \
    "$TEST_CASES/$p/docs" \
    "$TEST_CASES/${p}-test-data" \
    "$TEST_CASES/extracted_docs_md/$p" \
    "$TEST_CASES/extracted_docs/$p"; do
    [ -d "$cand" ] && [ -n "$(find "$cand" -type f \( -name '*.md' -o -name '*.rst' -o -name '*.txt' \) 2>/dev/null | head -1)" ] && { echo "$cand"; return; }
  done
}

echo "═══════════════════════════════════════════════════════════════"
echo " SUB-TEST: cross-model validation (qwen3.6 / mxfp8)"
echo " $(date '+%Y-%m-%d %H:%M:%S')"
echo "═══════════════════════════════════════════════════════════════"
echo " Model:    $MODEL  (was: qwen3:30b-a3b-instruct-2507-q4_K_M)"
echo " N runs:   $N (paired)"
echo " Projects: ${PROJECTS[*]}"
echo " Outputs:  real_test_cases/<proj>/$OUTPUT_DIR_NAME/"
echo

SUCC=0; FAIL=0; SKIP=0
for proj in "${PROJECTS[@]}"; do
  PROJ_DIR="$TEST_CASES/$proj"
  US="$PROJ_DIR/user_stories.json"
  GT="$PROJ_DIR/ground_truth.json"
  CTX="$PROJ_DIR/system_context.yaml"
  OUT="$PROJ_DIR/$OUTPUT_DIR_NAME"

  [ -f "$US" ] && [ -f "$GT" ] && [ -f "$CTX" ] || {
    echo "[$proj] skip — missing dataset file"; SKIP=$((SKIP+1)); continue
  }
  if [ -d "$OUT" ] && [ "$FORCE" != "1" ]; then
    echo "[$proj] skip — $OUT exists (FORCE=1 to redo)"; SKIP=$((SKIP+1)); continue
  fi

  DOCS_DIR=$(resolve_docs "$proj")
  if [ -z "$DOCS_DIR" ]; then
    echo "[$proj] skip — no doc source dir"; SKIP=$((SKIP+1)); continue
  fi

  echo
  echo "═════════════════════════════════════════════════════════════"
  echo "  [qwen36] $proj  ($(date '+%H:%M:%S'))   docs: $DOCS_DIR"
  echo "═════════════════════════════════════════════════════════════"

  echo "[qwen36/$proj] clearing vectordb"
  poetry run secreqgen ingest clear --force >/dev/null 2>&1 || true

  echo "[qwen36/$proj] ingesting docs from $DOCS_DIR"
  poetry run secreqgen ingest documents "$DOCS_DIR" --type architecture 2>&1 | grep -E "Stored|chunks|FAIL" | head

  echo "[qwen36/$proj] ingesting system context"
  poetry run secreqgen ingest system-context "$CTX" >/dev/null 2>&1 || true

  echo "[qwen36/$proj] running paired N=$N pilot with $MODEL"
  if poetry run secreqgen evaluate compare-runs \
       "$US" "$GT" \
       --runs "$N" \
       --context "$CTX" \
       --model "$MODEL" \
       --output "$OUT" 2>&1 | tail -25; then
    SUCC=$((SUCC+1))
  else
    FAIL=$((FAIL+1))
  fi
done

echo
echo "═══════════════════════════════════════════════════════════════"
echo " QWEN3.6 SUB-TEST DONE  ($(date '+%Y-%m-%d %H:%M:%S'))"
echo "  succeeded: $SUCC"
echo "  failed:    $FAIL"
echo "  skipped:   $SKIP"
echo "═══════════════════════════════════════════════════════════════"
echo
echo "Next step: cross-model meta-analysis"
echo "  PYTHONPATH=src .venv/bin/python scripts/meta_analysis.py --version n20-qwen36"
echo "  PYTHONPATH=src .venv/bin/python scripts/cross_model_comparison.py"

```
