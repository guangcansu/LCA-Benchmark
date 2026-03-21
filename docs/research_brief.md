# Research Brief

## Problem

LLM-assisted LCA is advancing quickly, but benchmark infrastructure remains immature. Researchers can now build systems for:

- retrieving LCI evidence from literature
- recommending emission factors
- mapping foreground processes to background datasets

Yet these systems are still hard to compare because task definitions and metrics vary widely.

## Why this repository

`LLM-LCA-Benchmark` provides:

- a reusable task schema
- a lightweight evaluation toolkit
- initial example datasets
- machine-readable reports

## MVP scope

- extraction tasks
- emission-factor recommendation tasks
- dataset recommendation tasks
- explainability and grounding checks

## Planned phase 2

- larger expert-annotated corpora
- leaderboard support
- multi-model batch evaluation
- OCR and table extraction stress tests
- integration with `LCA-DataExtractor`
