from __future__ import annotations

from typing import Any


def _norm_text(value: str | None) -> str:
    if not value:
        return ""
    return " ".join(str(value).lower().strip().split())


def _token_overlap(left: str | None, right: str | None) -> float:
    left_tokens = set(_norm_text(left).split())
    right_tokens = set(_norm_text(right).split())
    if not left_tokens or not right_tokens:
        return 0.0
    return len(left_tokens & right_tokens) / len(left_tokens | right_tokens)


def _row_match(gold_row: dict[str, Any], pred_row: dict[str, Any], tolerance: float = 0.05) -> bool:
    if _norm_text(gold_row.get("flow_name")) != _norm_text(pred_row.get("flow_name")):
        return False
    if _norm_text(gold_row.get("unit")) != _norm_text(pred_row.get("unit")):
        return False
    if _norm_text(gold_row.get("process")) != _norm_text(pred_row.get("process")):
        return False

    gold_value = float(gold_row.get("value", 0))
    pred_value = float(pred_row.get("value", 0))
    if gold_value == 0:
        return pred_value == 0
    return abs(pred_value - gold_value) / abs(gold_value) <= tolerance


def score_extraction_task(gold: dict[str, Any], pred: dict[str, Any]) -> dict[str, float]:
    gold_rows = gold["gold_output"]["rows"]
    pred_rows = pred["predicted_output"]["rows"]

    matched_gold: set[int] = set()
    matched_pred: set[int] = set()
    evidence_scores: list[float] = []

    for pred_index, pred_row in enumerate(pred_rows):
        for gold_index, gold_row in enumerate(gold_rows):
            if gold_index in matched_gold:
                continue
            if _row_match(gold_row, pred_row):
                matched_gold.add(gold_index)
                matched_pred.add(pred_index)
                evidence_scores.append(_token_overlap(gold_row.get("evidence"), pred_row.get("evidence")))
                break

    precision = len(matched_pred) / len(pred_rows) if pred_rows else 0.0
    recall = len(matched_gold) / len(gold_rows) if gold_rows else 0.0
    f1 = (2 * precision * recall / (precision + recall)) if (precision + recall) else 0.0
    evidence = sum(evidence_scores) / len(evidence_scores) if evidence_scores else 0.0

    return {
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1": round(f1, 4),
        "evidence_grounding": round(evidence, 4),
        "task_score": round(0.7 * f1 + 0.3 * evidence, 4),
    }


def score_recommendation_task(gold: dict[str, Any], pred: dict[str, Any]) -> dict[str, float]:
    gold_output = gold["gold_output"]
    pred_output = pred["predicted_output"]
    gold_id = gold_output["gold_id"]
    ranked_ids = pred_output.get("ranked_ids", [])
    top_choice = pred_output.get("top_choice_id")
    explanation = pred_output.get("explanation")

    top1 = 1.0 if top_choice == gold_id else 0.0
    recall3 = 1.0 if gold_id in ranked_ids[:3] or top_choice == gold_id else 0.0

    keyword_scores = []
    for keyword in gold_output.get("explanation_keywords", []):
        keyword_scores.append(1.0 if _norm_text(keyword) in _norm_text(explanation) else 0.0)
    grounding = sum(keyword_scores) / len(keyword_scores) if keyword_scores else 0.0

    acceptable = set(gold_output.get("ranked_acceptable", []))
    acceptable_bonus = 1.0 if top_choice in acceptable else 0.0

    return {
        "top1_accuracy": round(top1, 4),
        "recall_at_3": round(recall3, 4),
        "explanation_grounding": round(grounding, 4),
        "acceptable_choice": round(acceptable_bonus, 4),
        "task_score": round(0.5 * top1 + 0.2 * recall3 + 0.2 * grounding + 0.1 * acceptable_bonus, 4),
    }
