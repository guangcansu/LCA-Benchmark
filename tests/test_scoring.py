from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from llm_lca_benchmark.pipeline import evaluate_predictions
from llm_lca_benchmark.scoring import score_extraction_task, score_recommendation_task


class ScoringTests(unittest.TestCase):
    def test_extraction_scoring(self) -> None:
        gold = {
            "task_id": "ext",
            "task_type": "extraction",
            "gold_output": {
                "rows": [
                    {
                        "flow_name": "electricity",
                        "value": 100.0,
                        "unit": "kWh/t",
                        "process": "cement",
                        "evidence": "Electricity demand was 100 kWh per tonne.",
                    }
                ]
            },
        }
        pred = {
            "task_id": "ext",
            "predicted_output": {
                "rows": [
                    {
                        "flow_name": "electricity",
                        "value": 102.0,
                        "unit": "kWh/t",
                        "process": "cement",
                        "evidence": "The article states electricity demand of 100 kWh per tonne.",
                    }
                ]
            },
        }
        metrics = score_extraction_task(gold, pred)
        self.assertGreater(metrics["f1"], 0.9)

    def test_recommendation_scoring(self) -> None:
        gold = {
            "task_id": "ef",
            "task_type": "ef_recommendation",
            "gold_output": {
                "gold_id": "a",
                "ranked_acceptable": ["a", "b"],
                "explanation_keywords": ["china", "electricity"],
            },
        }
        pred = {
            "task_id": "ef",
            "predicted_output": {
                "top_choice_id": "b",
                "ranked_ids": ["b", "a"],
                "explanation": "This is a China electricity factor.",
            },
        }
        metrics = score_recommendation_task(gold, pred)
        self.assertGreater(metrics["task_score"], 0.4)


class PipelineTests(unittest.TestCase):
    def test_evaluate_predictions(self) -> None:
        gold_content = (
            '{"task_id":"ef_001","task_type":"ef_recommendation","gold_output":{"gold_id":"a","ranked_acceptable":["a","b"],"explanation_keywords":["china"]}}\n'
        )
        pred_content = (
            '{"task_id":"ef_001","predicted_output":{"top_choice_id":"a","ranked_ids":["a","b"],"explanation":"Use China factor."}}\n'
        )
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp = Path(tmpdir)
            gold_path = tmp / "gold.jsonl"
            pred_path = tmp / "pred.jsonl"
            gold_path.write_text(gold_content, encoding="utf-8")
            pred_path.write_text(pred_content, encoding="utf-8")
            report = evaluate_predictions(gold_path, pred_path)

        self.assertEqual(report["summary"]["num_gold_tasks"], 1)
        self.assertGreater(report["summary"]["overall_score"], 0.7)


if __name__ == "__main__":
    unittest.main()
