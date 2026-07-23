from __future__ import annotations

import json
from pathlib import Path

REQUIRED = {"task_id", "image", "instruction", "target_bbox", "action_type", "difficulty_tags", "source", "license"}
ACTIONS = {"click", "type", "select", "inspect"}


def load_tasks(dataset_dir: str | Path) -> list[dict]:
    dataset_dir = Path(dataset_dir)
    tasks = []
    with (dataset_dir / "tasks.jsonl").open("r", encoding="utf-8") as handle:
        for line_no, line in enumerate(handle, 1):
            if not line.strip():
                continue
            task = json.loads(line)
            validate_task(task, dataset_dir, line_no)
            tasks.append(task)
    return tasks


def validate_task(task: dict, dataset_dir: Path, line_no: int | None = None) -> None:
    prefix = f"line {line_no}: " if line_no else ""
    missing = REQUIRED - set(task)
    if missing:
        raise ValueError(prefix + "missing " + ", ".join(sorted(missing)))
    if task["action_type"] not in ACTIONS:
        raise ValueError(prefix + "invalid action_type")
    bbox = task["target_bbox"]
    if any(key not in bbox for key in ("x", "y", "width", "height")):
        raise ValueError(prefix + "bbox missing fields")
    if bbox["width"] <= 0 or bbox["height"] <= 0:
        raise ValueError(prefix + "bbox must have positive dimensions")
    if not task.get("license"):
        raise ValueError(prefix + "license metadata is required")
    if not (dataset_dir / task["image"]).exists():
        raise ValueError(prefix + f"image not found: {task['image']}")
