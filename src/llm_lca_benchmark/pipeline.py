from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .dataset import load_jsonl
from .scoring import score_extraction_task, score_recommendation_task


def evaluate_predictions(gold_path: str | Path, predictions_path: str | Path) -> dict[str, Any]:
    gold_tasks = {task["task_id"]: task for task in load_jsonl(gold_path)}
    pred_tasks = {task["task_id"]: task for task in load_jsonl(predictions_path)}

    task_results: list[dict[str, Any]] = []
    grouped_scores: dict[str, list[float]] = {}

    for task_id, gold in gold_tasks.items():
        pred = pred_tasks.get(task_id)
        if pred is None:
            score = {"task_score": 0.0, "missing_prediction": 1.0}
        elif gold["task_type"] == "extraction":
            score = score_extraction_task(gold, pred)
        else:
            score = score_recommendation_task(gold, pred)

        task_results.append(
            {
                "task_id": task_id,
                "task_type": gold["task_type"],
                "metrics": score,
            }
        )
        grouped_scores.setdefault(gold["task_type"], []).append(score["task_score"])

    aggregate = {
        task_type: round(sum(scores) / len(scores), 4)
        for task_type, scores in grouped_scores.items()
    }
    overall = round(sum(aggregate.values()) / len(aggregate), 4) if aggregate else 0.0

    return {
        "summary": {
            "num_gold_tasks": len(gold_tasks),
            "num_prediction_tasks": len(pred_tasks),
            "aggregate_by_task_type": aggregate,
            "overall_score": overall,
        },
        "task_results": task_results,
    }


def save_json(data: dict[str, Any], output_path: str | Path) -> None:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=2, ensure_ascii=True)
        handle.write("\n")


def render_summary(data: dict[str, Any]) -> str:
    summary = data["summary"]
    lines = [
        f"Gold tasks: {summary['num_gold_tasks']}",
        f"Prediction tasks: {summary['num_prediction_tasks']}",
        f"Overall score: {summary['overall_score']}",
        "Aggregate by task type:",
    ]
    lines.extend(
        f"- {task_type}: {score}"
        for task_type, score in summary["aggregate_by_task_type"].items()
    )
    return "\n".join(lines)
