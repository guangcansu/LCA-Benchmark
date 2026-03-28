#!/bin/sh
set -eu

REPO="guangcansu/LCA-Benchmark"
REMOTE_URL="https://github.com/$REPO.git"

set_origin() {
  if git remote get-url origin >/dev/null 2>&1; then
    git remote set-url origin "$REMOTE_URL"
  else
    git remote add origin "$REMOTE_URL"
  fi
}

PYTHONPATH=src python3 -m unittest discover -s tests -v
PYTHONPATH=src python3 -m llm_lca_benchmark evaluate \
  --gold examples/gold.jsonl \
  --predictions examples/predictions_example.jsonl \
  --output examples/evaluation_report.json

if gh repo view "$REPO" >/dev/null 2>&1; then
  set_origin
  git push -u origin main
else
  gh repo create "$REPO" \
    --public \
    --description "Evaluation toolkit and example tasks for benchmarking AI on LCA extraction and recommendation workflows."
  set_origin
  git push -u origin main
fi
