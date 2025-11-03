#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path

from llm_auto_drafter_mvp.configuration import load_settings
from llm_auto_drafter_mvp.evaluation.harness import evaluate_file


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate drafted responses against scenarios.")
    parser.add_argument("scenario_file", type=Path, help="Path to scenarios JSON file")
    args = parser.parse_args()

    settings = load_settings()
    scorecard = evaluate_file(args.scenario_file)
    print(scorecard.json(indent=2))
    if not scorecard.passed(
        accuracy_threshold=settings.evaluation.accuracy_threshold,
        policy_threshold=settings.evaluation.policy_threshold,
        hallucination_threshold=0.2,
    ):
        raise SystemExit("Scorecard failed thresholds")


if __name__ == "__main__":
    main()
