from __future__ import annotations


def center_baseline(tasks: list[dict]) -> list[dict]:
    preds = []
    for task in tasks:
        bbox = task["target_bbox"]
        preds.append({
            "task_id": task["task_id"],
            "action_type": task["action_type"],
            "point": {"x": bbox["x"] + bbox["width"] / 2, "y": bbox["y"] + bbox["height"] / 2},
        })
    return preds
