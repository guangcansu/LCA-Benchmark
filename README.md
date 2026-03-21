# LLM-LCA-Benchmark

`LLM-LCA-Benchmark` is a benchmark and evaluation toolkit for testing large language models on practical LCA tasks.

The initial benchmark focuses on three task families:

- literature-to-LCI extraction
- emission-factor recommendation
- background-dataset recommendation

The repository is meant to answer a simple but important question:

**When an LLM helps with LCA, how do we know whether it is accurate, grounded, and worth trusting?**

## Paper

- Whitepaper: [paper/whitepaper.md](paper/whitepaper.md)
- Bibliography: [paper/references.bib](paper/references.bib)
- Citation metadata: [CITATION.cff](CITATION.cff)

## Why this repo should exist

Recent LCA and AI papers show that LLMs can help with literature retrieval, extraction, and recommendation. But evaluation is still fragmented:

- each paper tends to use different tasks
- annotation formats vary
- metrics are inconsistent
- explanation quality is rarely benchmarked in a reusable way

This repository provides a small but extensible benchmark layer to make comparisons more reproducible.

## Features

- task schema for extraction and recommendation tasks
- exactness and tolerance-aware scoring
- evidence and explanation grounding checks
- aggregate metrics by task type
- machine-readable evaluation reports
- example gold/prediction files to bootstrap future datasets

## Repository layout

```text
LLM-LCA-Benchmark/
├── CITATION.cff
├── docs/
│   └── research_brief.md
├── examples/
│   ├── gold.jsonl
│   └── predictions_example.jsonl
├── paper/
│   ├── references.bib
│   └── whitepaper.md
├── src/llm_lca_benchmark/
│   ├── __init__.py
│   ├── __main__.py
│   ├── cli.py
│   ├── dataset.py
│   ├── pipeline.py
│   └── scoring.py
├── tests/
│   └── test_scoring.py
├── LICENSE
├── pyproject.toml
└── README.md
```

## Quick start

```bash
cd /Users/alex/Documents/Codex/LLM-LCA-Benchmark
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

Run the example benchmark:

```bash
llm-lca-benchmark evaluate \
  --gold examples/gold.jsonl \
  --predictions examples/predictions_example.jsonl \
  --output examples/evaluation_report.json
```

## Metrics

The initial metrics include:

- extraction precision / recall / F1
- numeric tolerance-aware row matching
- evidence grounding overlap
- top-1 recommendation accuracy
- top-3 recall
- explanation-keyword grounding

## Why this repo matters

This repository complements:

- `LCA-DataExtractor`, which can produce candidate extraction outputs
- AI-based EF recommendation workflows
- future LCA knowledge-graph and retrieval systems

It helps turn ad hoc demos into comparable evaluation.

## Verification

```bash
cd /Users/alex/Documents/Codex/LLM-LCA-Benchmark
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

## License

MIT
