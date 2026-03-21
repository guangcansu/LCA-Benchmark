<p align="center">
  <img src="assets/logo.svg" alt="LLM-LCA-Benchmark logo" width="124">
</p>

# 🤖 LLM-LCA-Benchmark — Test Before You Trust

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/status-research%20prototype-orange.svg)](paper/whitepaper.md)

> **A reusable benchmark for checking whether LLMs are actually good at LCA work.**

LLMs can now extract inventory rows, recommend emission factors, and suggest background datasets. That is exciting. It is also risky if evaluation stays ad hoc.

**LLM-LCA-Benchmark** gives you a common evaluation layer for LCA-focused language-model tasks, with scoring for accuracy, evidence grounding, recommendation quality, and explanation quality.

---

## ✨ Key Features

| Feature | What it does |
|---------|--------------|
| Extraction evaluation | Scores predicted LCI rows against gold labels with numeric tolerance |
| Recommendation scoring | Evaluates top-1 and top-3 emission-factor or dataset recommendations |
| Grounding checks | Measures evidence overlap and explanation keyword grounding |
| Task grouping | Aggregates scores by extraction, EF recommendation, and dataset recommendation |
| Machine-readable reports | Saves benchmark results as JSON |
| Example datasets | Includes starter gold and prediction files for quick testing |

---

## 🚀 Quick Start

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

---

## 🔬 Why It Matters

The LCA + AI space is moving fast, but benchmarks are still scattered. Different papers use:

- different task definitions
- different datasets
- different metrics
- different prompt assumptions

That makes it hard to answer a basic question:

**Which model is actually more useful for LCA workflows?**

This repository turns that question into something measurable.

---

## 📊 What It Scores

- extraction precision / recall / F1
- numeric tolerance-aware row matching
- evidence grounding overlap
- top-1 recommendation accuracy
- top-3 recall
- explanation keyword grounding

Example report:

- [examples/evaluation_report.json](examples/evaluation_report.json)

---

## 📄 Paper

- Whitepaper: [paper/whitepaper.md](paper/whitepaper.md)
- Bibliography: [paper/references.bib](paper/references.bib)
- Citation metadata: [CITATION.cff](CITATION.cff)

The motivation comes from recent AI-for-LCA work, including Balaji et al. (2025), Kumar et al. (2025), and Peng et al. (2024).

---

## 🧪 Included Task Families

- literature-to-LCI extraction
- emission-factor recommendation
- background-dataset recommendation

The current examples are intentionally small and synthetic so the framework is easy to inspect, extend, and replace with expert-curated benchmark sets later.

---

## 🗺️ Roadmap

- [x] Extraction task schema
- [x] Recommendation task schema
- [x] Grounding-aware scoring
- [x] Machine-readable benchmark reports
- [ ] Larger expert-labeled datasets
- [ ] Leaderboard support
- [ ] Multi-model batch runner
- [ ] OCR / table extraction challenge sets

---

## 🔗 Best With

- `LCA-DataExtractor` for extraction-system evaluation
- EF recommendation prototypes
- future LCA knowledge-graph and retrieval pipelines

---

## ✅ Verification

```bash
cd /Users/alex/Documents/Codex/LLM-LCA-Benchmark
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

---

## 📄 License

MIT
