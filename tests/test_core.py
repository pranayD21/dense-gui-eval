import json
import tempfile
import unittest
from pathlib import Path

from dense_gui_eval.dataset import load_tasks
from dense_gui_eval.reporting import write_browser, write_report
from dense_gui_eval.scoring import iou, point_in_box, score_tasks

ROOT = Path(__file__).resolve().parents[1]


class DenseGuiEvalTests(unittest.TestCase):
    def test_dataset_validation(self):
        self.assertEqual(len(load_tasks(ROOT / "dataset" / "seed")), 20)

    def test_bbox_scoring(self):
        self.assertTrue(point_in_box({"x": 5, "y": 5}, {"x": 0, "y": 0, "width": 10, "height": 10}))
        self.assertGreater(iou({"x": 0, "y": 0, "width": 10, "height": 10}, {"x": 5, "y": 5, "width": 10, "height": 10}), 0)

    def test_report(self):
        tasks = load_tasks(ROOT / "dataset" / "seed")
        with open(ROOT / "examples" / "mock_predictions.json", encoding="utf-8") as handle:
            preds = json.load(handle)
        scores = score_tasks(tasks, preds)
        self.assertLess(scores["accuracy"], 1)
        with tempfile.TemporaryDirectory() as td:
            self.assertIn("Dense GUI", write_report(scores, Path(td) / "r.html").read_text())
            self.assertIn("Seed dataset", write_browser(tasks, ROOT / "dataset" / "seed", Path(td) / "b.html").read_text())


if __name__ == "__main__":
    unittest.main()
