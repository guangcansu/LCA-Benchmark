#!/bin/sh
set -eu

REPO="guangcansu/LCA-Benchmark"

PYTHONPATH=src python3 -m unittest discover -s tests -v
PYTHONPATH=src python3 -m llm_lca_benchmark evaluate \
  --gold examples/gold.jsonl \
  --predictions examples/predictions_example.jsonl \
  --output examples/evaluation_report.json

if gh repo view "$REPO" >/dev/null 2>&1; then
  if git remote get-url origin >/dev/null 2>&1; then
    git remote set-url origin "https://github.com/$REPO.git"
  else
    git remote add origin "https://github.com/$REPO.git"
  fi
  git push -u origin main
else
  gh repo create "$REPO" \
    --public \
    --description "Evaluation toolkit and example tasks for benchmarking AI on LCA extraction and recommendation workflows." \
    --source=. \
    --remote=origin \
    --push
fi
