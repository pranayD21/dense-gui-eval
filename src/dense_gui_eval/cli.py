from __future__ import annotations

import argparse
import json
from pathlib import Path

from .baselines import center_baseline
from .dataset import load_tasks
from .reporting import write_browser, write_report
from .scoring import score_tasks


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="dge")
    sub = parser.add_subparsers(dest="cmd", required=True)
    validate = sub.add_parser("validate")
    validate.add_argument("dataset")
    score = sub.add_parser("score")
    score.add_argument("predictions")
    score.add_argument("--dataset", required=True)
    score.add_argument("--output", default="-")
    report = sub.add_parser("report")
    report.add_argument("results")
    report.add_argument("--output", required=True)
    browse = sub.add_parser("browse")
    browse.add_argument("dataset")
    browse.add_argument("--output", required=True)
    baseline = sub.add_parser("baseline")
    baseline.add_argument("--dataset", required=True)
    baseline.add_argument("--output", required=True)
    args = parser.parse_args(argv)
    if args.cmd == "validate":
        tasks = load_tasks(args.dataset)
        print(f"valid: {len(tasks)} tasks")
    elif args.cmd == "score":
        tasks = load_tasks(args.dataset)
        with open(args.predictions, "r", encoding="utf-8") as handle:
            predictions = json.load(handle)
        scores = score_tasks(tasks, predictions)
        if args.output == "-":
            print(json.dumps(scores, indent=2))
        else:
            Path(args.output).parent.mkdir(parents=True, exist_ok=True)
            Path(args.output).write_text(json.dumps(scores, indent=2), encoding="utf-8")
            print(args.output)
    elif args.cmd == "report":
        with open(args.results, "r", encoding="utf-8") as handle:
            scores = json.load(handle)
        print(write_report(scores, args.output))
    elif args.cmd == "browse":
        print(write_browser(load_tasks(args.dataset), args.dataset, args.output))
    elif args.cmd == "baseline":
        preds = center_baseline(load_tasks(args.dataset))
        Path(args.output).parent.mkdir(parents=True, exist_ok=True)
        Path(args.output).write_text(json.dumps(preds, indent=2), encoding="utf-8")
        print(args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
