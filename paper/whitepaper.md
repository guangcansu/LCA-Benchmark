# LLM-LCA-Benchmark Whitepaper

## Title

**LLM-LCA-Benchmark: A Reusable Evaluation Layer for LLM-Assisted Life Cycle Assessment Workflows**

## Abstract

Large language models (LLMs) are increasingly used to retrieve, structure, and recommend information for life cycle assessment (LCA). However, evaluation remains fragmented across isolated case studies, task definitions, and metrics. `LLM-LCA-Benchmark` is an open-source repository that provides a lightweight benchmark schema, example tasks, and reproducible scoring code for three practical task families: literature-to-LCI extraction, emission-factor recommendation, and background-dataset recommendation. The project aims to support more rigorous comparison of LLM-assisted LCA workflows by scoring not only accuracy, but also evidence grounding and explanation quality.

## Motivation

The recent literature suggests that LLMs can materially accelerate parts of the LCA workflow. At the same time, three problems remain:

1. there is no widely adopted benchmark format for these tasks;
2. models are often compared using inconsistent metrics;
3. explanation quality and evidence grounding are still under-evaluated.

This repository addresses those gaps by defining a small, extensible benchmark that can grow with the field.

## Project introduction

`LLM-LCA-Benchmark` currently includes:

- a task schema for extraction and recommendation
- example gold labels and predictions
- extraction F1 scoring with numeric tolerance
- top-k recommendation scoring
- simple explanation-grounding metrics
- machine-readable reports

The current dataset is intentionally small and synthetic, serving as a seed for larger expert-curated benchmark releases.

## Future work

- larger annotated benchmark corpora
- sector-specific challenge sets
- evaluation of OCR, tables, and multilingual extraction
- calibration metrics
- cost and latency benchmarking

## References

The bibliography for this project is maintained in [references.bib](references.bib).
