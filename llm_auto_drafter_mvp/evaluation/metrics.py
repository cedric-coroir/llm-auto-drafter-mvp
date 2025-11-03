from __future__ import annotations

from pydantic import BaseModel


class Scorecard(BaseModel):
    accuracy: float
    policy: float
    tone: float
    hallucination: float

    def passed(
        self,
        accuracy_threshold: float = 0.8,
        policy_threshold: float = 0.85,
        hallucination_threshold: float = 0.2,
    ) -> bool:
        return (
            self.accuracy >= accuracy_threshold
            and self.policy >= policy_threshold
            and self.hallucination <= hallucination_threshold
        )

    def as_dict(self) -> dict[str, float]:
        try:
            return self.model_dump()
        except AttributeError:
            return self.dict()
