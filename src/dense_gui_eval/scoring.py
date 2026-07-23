from __future__ import annotations

from collections import defaultdict


def point_in_box(point: dict, bbox: dict) -> bool:
    return bbox["x"] <= point.get("x", -1) <= bbox["x"] + bbox["width"] and bbox["y"] <= point.get("y", -1) <= bbox["y"] + bbox["height"]


def iou(a: dict, b: dict) -> float:
    ax2, ay2 = a["x"] + a["width"], a["y"] + a["height"]
    bx2, by2 = b["x"] + b["width"], b["y"] + b["height"]
    inter_w = max(0, min(ax2, bx2) - max(a["x"], b["x"]))
    inter_h = max(0, min(ay2, by2) - max(a["y"], b["y"]))
    inter = inter_w * inter_h
    union = a["width"] * a["height"] + b["width"] * b["height"] - inter
    return inter / union if union else 0.0


def score_prediction(task: dict, prediction: dict) -> dict:
    action_ok = prediction.get("action_type") == task["action_type"]
    location_ok = False
    if "point" in prediction:
        location_ok = point_in_box(prediction["point"], task["target_bbox"])
    if "bbox" in prediction:
        location_ok = location_ok or iou(prediction["bbox"], task["target_bbox"]) >= 0.5
    text_ok = True
    if task.get("answer_text") is not None:
        text_ok = str(prediction.get("answer_text", "")).strip().lower() == str(task["answer_text"]).strip().lower()
    return {"task_id": task["task_id"], "action_ok": action_ok, "location_ok": location_ok, "text_ok": text_ok, "success": action_ok and location_ok and text_ok}


def score_tasks(tasks: list[dict], predictions: list[dict]) -> dict:
    by_id = {item["task_id"]: item for item in predictions}
    rows = [score_prediction(task, by_id.get(task["task_id"], {})) for task in tasks]
    tag_stats = defaultdict(lambda: {"total": 0, "success": 0})
    for task, row in zip(tasks, rows):
        for tag in task["difficulty_tags"]:
            tag_stats[tag]["total"] += 1
            tag_stats[tag]["success"] += int(row["success"])
    return {
        "task_count": len(tasks),
        "accuracy": round(sum(row["success"] for row in rows) / len(rows), 4) if rows else 0,
        "rows": rows,
        "by_tag": {tag: {"total": data["total"], "accuracy": round(data["success"] / data["total"], 4)} for tag, data in sorted(tag_stats.items())},
    }
