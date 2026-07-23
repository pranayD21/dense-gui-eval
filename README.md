# dense-gui-eval

`dense-gui-eval` is a static screenshot benchmark for GUI and computer-use agents. It focuses on dense, ugly, high-stakes interfaces: nested tables, tiny text, ambiguous controls, old ERP screens, dialogs, disabled states, and dashboard clutter.

## Quickstart

```bash
python -m pip install -e .
dge validate dataset/seed
dge score examples/mock_predictions.json --dataset dataset/seed --output scores.json
dge report scores.json --output report.html
dge browse dataset/seed --output dataset_browser.html
python -m unittest discover -s tests
```

## Dataset Schema

Each JSONL task includes `task_id`, `image`, `instruction`, `target_bbox`, `action_type`, optional `answer_text`, `difficulty_tags`, `source`, `license`, and `rationale`. The scorer refuses tasks without license metadata.

## Scoring

Click and target localization are scored with point-in-box or IoU. Action type must match. Results include per-tag breakdowns so failures on tiny text, modals, old ERP layouts, and dense dashboards are visible.

## Contribution Guide

Add images under `dataset/seed/images`, add rows to `tasks.jsonl`, include source and license, and verify with `dge validate dataset/seed`.

## Landscape Notes

The project is scoped around hard static screenshots rather than browser task completion, so it complements OSWorld, WebArena, AndroidWorld, MiniWoB-style environments, and GUI screenshot evaluation work without claiming to replace them.
