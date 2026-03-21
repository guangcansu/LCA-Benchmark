from __future__ import annotations

import argparse

from .pipeline import evaluate_predictions, render_summary, save_json


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="llm-lca-benchmark",
        description="Evaluate LLM predictions on LCA extraction and recommendation tasks.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    evaluate = subparsers.add_parser("evaluate", help="Evaluate predictions against gold labels.")
    evaluate.add_argument("--gold", required=True, help="Path to gold JSONL.")
    evaluate.add_argument("--predictions", required=True, help="Path to prediction JSONL.")
    evaluate.add_argument("--output", help="Optional JSON output path.")

    return parser


def main() -> None:
    parser = _build_parser()
    args = parser.parse_args()

    if args.command == "evaluate":
        report = evaluate_predictions(args.gold, args.predictions)
        print(render_summary(report))
        if args.output:
            save_json(report, args.output)
            print(f"Saved evaluation report to {args.output}")
