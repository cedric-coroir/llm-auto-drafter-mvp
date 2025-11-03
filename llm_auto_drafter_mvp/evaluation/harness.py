from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

from .metrics import Scorecard


@dataclass
class Scenario:
    name: str
    ground_truth: str
    draft: str
    policy_flags: list[str]

    @classmethod
    def from_dict(cls, data: dict) -> "Scenario":
        return cls(
            name=data["name"],
            ground_truth=data["ground_truth"],
            draft=data["draft"],
            policy_flags=data.get("policy_flags", []),
        )


def load_scenarios(path: Path) -> list[Scenario]:
    raw = json.loads(path.read_text())
    return [Scenario.from_dict(item) for item in raw]


def evaluate_scenarios(scenarios: Iterable[Scenario]) -> Scorecard:
    total = 0
    accuracy_hits = 0
    policy_hits = 0
    hallucination_hits = 0
    for scenario in scenarios:
        total += 1
        if scenario.ground_truth.lower() in scenario.draft.lower():
            accuracy_hits += 1
        if not scenario.policy_flags:
            policy_hits += 1
        if "hallucination" not in scenario.policy_flags:
            hallucination_hits += 1
    if total == 0:
        return Scorecard(accuracy=1.0, policy=1.0, tone=1.0, hallucination=0.0)
    accuracy = accuracy_hits / total
    policy = policy_hits / total
    hallucination = 1 - (hallucination_hits / total)
    tone = accuracy
    return Scorecard(accuracy=accuracy, policy=policy, tone=tone, hallucination=hallucination)


def evaluate_file(path: Path) -> Scorecard:
    scenarios = load_scenarios(path)
    return evaluate_scenarios(scenarios)
