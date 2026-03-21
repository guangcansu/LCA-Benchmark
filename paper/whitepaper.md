# LCA-Benchmark Whitepaper

## Title

**LCA-Benchmark: A Reusable Evaluation Layer for AI-Assisted Life Cycle Assessment Workflows**

## Series context

`LCA-Benchmark` is part of the **Open LCA Systems Series**, a coordinated set of open-source research repositories:

- `LCA-Harmonizer` for evidence cleanup and comparability
- `LCA-Uncertainty` for uncertainty propagation and confidence analysis
- `GIS-LCA` for geography-aware factor selection and fallback logic
- `LCA-Benchmark` for evaluating AI-assisted LCA workflows

Within that stack, `LCA-Benchmark` is the repository that asks whether AI support is accurate and grounded enough to trust inside the other layers.

## Abstract

Large language models (LLMs) are increasingly used to retrieve, structure, and recommend information for life cycle assessment (LCA). However, evaluation remains fragmented across isolated case studies, task definitions, and metrics. `LCA-Benchmark` is an open-source repository that provides a lightweight benchmark schema, example tasks, and reproducible scoring code for three practical task families: literature-to-LCI extraction, emission-factor recommendation, and background-dataset recommendation. The project aims to support more rigorous comparison of AI-assisted LCA workflows by scoring not only accuracy, but also evidence grounding and explanation quality.

## Motivation

The recent literature suggests that AI systems can materially accelerate parts of the LCA workflow. At the same time, three problems remain:

1. there is no widely adopted benchmark format for these tasks;
2. models are often compared using inconsistent metrics;
3. explanation quality and evidence grounding are still under-evaluated.

This repository addresses those gaps by defining a small, extensible benchmark that can grow with the field.

## Repository role in the series

The Open LCA Systems Series is intentionally modular:

- `LCA-Harmonizer` answers: *Is this evidence clean enough to use?*
- `LCA-Uncertainty` answers: *How stable is the result under uncertain inputs?*
- `GIS-LCA` answers: *What changes when geography matters?*
- `LCA-Benchmark` answers: *How should AI support for these tasks be evaluated?*

`LCA-Benchmark` is the evaluation guardrail around the rest of the stack.

## Project introduction

`LCA-Benchmark` currently includes:

- a task schema for extraction and recommendation
- example gold labels and predictions
- extraction F1 scoring with numeric tolerance
- top-k recommendation scoring
- simple explanation-grounding metrics
- machine-readable reports

The current dataset is intentionally small and synthetic, serving as a seed for larger expert-curated benchmark releases.

## Interfaces with sibling repositories

- `LCA-Harmonizer` provides a target data structure for extraction-oriented systems.
- `LCA-Uncertainty` and `GIS-LCA` define advanced downstream tasks whose inputs should also be benchmarked in future.
- benchmark outputs can guide which AI tools are safe enough to place in the series workflow.

## Future work

- larger annotated benchmark corpora
- sector-specific challenge sets
- evaluation of OCR, tables, and multilingual extraction
- calibration metrics
- cost and latency benchmarking

## References

The bibliography for this project is maintained in [references.bib](references.bib).
