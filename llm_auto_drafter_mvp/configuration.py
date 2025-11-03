from __future__ import annotations

from dataclasses import dataclass
import os
from pathlib import Path
from typing import Any

import yaml


@dataclass
class LLMConfig:
    provider: str
    model: str
    temperature: float


@dataclass
class EvaluationConfig:
    accuracy_threshold: float
    policy_threshold: float


@dataclass
class Settings:
    environment: str
    retrieval: dict[str, Any]
    llm: LLMConfig
    evaluation: EvaluationConfig
    observability: dict[str, Any]


def load_settings(path: Path | None = None) -> Settings:
    if path is None:
        env_override = os.environ.get("LLM_AUTODRAFTER_SETTINGS")
        if env_override:
            path = Path(env_override)
        else:
            path = Path(__file__).resolve().parents[1] / "config" / "settings.yaml"
    data = yaml.safe_load(path.read_text())
    return Settings(
        environment=data.get("environment", "sandbox"),
        retrieval=data.get("retrieval", {}),
        llm=LLMConfig(**data.get("llm", {})),
        evaluation=EvaluationConfig(**data.get("evaluation", {})),
        observability=data.get("observability", {}),
    )
