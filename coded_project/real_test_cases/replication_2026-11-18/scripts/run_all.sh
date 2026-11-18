#!/bin/zsh
# Replication of 18 November 2026: the reproducible run of both methods for one or more products.
#
#   scripts/run_all.sh <python of the tested environment> <product> [<product> ...]
#
# For each product, in this order: the old search (method OLD), the word search (method NEW), a check of the
# generation plan with no network call, the generations of both methods on the hosted models. It stops at the
# first step that fails. A step that is complete is not repeated (no file is replaced). Ollama must run for the
# old search. The key of OpenRouter comes from the environment (OPENROUTER_API_KEY) or from the macOS Keychain.
# Never start it while another experiment script runs. The protocol (PROTOCOL.md) must exist.
#
# After the runs:
#   repl_judging.py batches  -> the blind sample and the folder of the judges
#   (the judges label the items)
#   repl_judging.py merge / final -> the final labels
#   repl_review_sheet.py     -> the blinded sheet for a human reviewer
#   repl_analysis.py         -> tables and the figure
set -e
PY="$1"; shift
HERE="${0:A:h}"                      # .../replication_2026-11-18/scripts
LAB="${HERE:h:h:h}/secreqgen"         # .../coded_project/secreqgen
cd "$LAB"
export PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts TOKENIZERS_PARALLELISM=false PYTHONHASHSEED=0
mkdir -p "${HERE:h}/logs"
for product in "$@"; do
  echo "=== $product: old search ==="
  "$PY" "$HERE/repl_old_search.py" --product "$product" 2>&1 | tee -a "${HERE:h}/logs/old_search_$product.log"
  [ ${pipestatus[1]} -eq 0 ] || { echo "old search failed for $product"; exit 1; }
  echo "=== $product: word search ==="
  "$PY" "$HERE/repl_word_search.py" --product "$product" 2>&1 | tee -a "${HERE:h}/logs/word_search_$product.log"
  [ ${pipestatus[1]} -eq 0 ] || { echo "word search failed for $product"; exit 1; }
  if [ -f "${HERE:h}/runs/rp_$product/manifest.json" ] && grep -q '"state": "complete"' "${HERE:h}/runs/rp_$product/manifest.json"; then
    echo "=== $product: the generations are complete already ==="
    continue
  fi
  RESUME=""
  [ -d "${HERE:h}/runs/rp_$product" ] && RESUME="--resume"
  echo "=== $product: plan check (no network call) ==="
  "$PY" "$HERE/repl_run.py" --product "$product" --dry-run $RESUME 2>&1 | tee -a "${HERE:h}/logs/run_$product.log"
  [ ${pipestatus[1]} -eq 0 ] || { echo "plan check failed for $product"; exit 1; }
  echo "=== $product: generations ==="
  "$PY" "$HERE/repl_run.py" --product "$product" $RESUME 2>&1 | tee -a "${HERE:h}/logs/run_$product.log"
  [ ${pipestatus[1]} -eq 0 ] || { echo "generations failed or stopped for $product"; exit 1; }
done
echo "done: $*"
