from __future__ import annotations

import asyncio
from dataclasses import dataclass
from typing import Any, Iterable

from ..configuration import load_settings
from ..evaluation.metrics import Scorecard


@dataclass
class Classification:
    intent: str
    sensitivity: str
    priority: str


@dataclass
class DraftResult:
    content: str
    citations: list[str]
    scorecard: Scorecard | None = None


class ClassificationAgent:
    async def predict(self, request: Any) -> Classification:
        await asyncio.sleep(0)
        text = f"{request.subject} {request.body}".lower()
        sensitivity = "high" if any(keyword in text for keyword in ["confidential", "pii", "legal"]) else "low"
        intent = "complaint" if "complaint" in text else "general"
        priority = "urgent" if request.metadata.get("priority") == "high" else "standard"
        return Classification(intent=intent, sensitivity=sensitivity, priority=priority)


class RetrievalAgent:
    def __init__(self, top_k: int = 5) -> None:
        self.top_k = top_k

    async def retrieve(self, request: Any, classification: Classification) -> dict[str, Any]:
        await asyncio.sleep(0)
        documents = [
            {"id": "doc-a", "content": "Pricing policy section 3.2", "score": 0.92},
            {"id": "doc-b", "content": "Complaint handling standard", "score": 0.87},
            {"id": "doc-c", "content": "General FAQ", "score": 0.74},
        ]
        top_docs = documents[: self.top_k]
        citations = [f"{doc['id']}#L1" for doc in top_docs]
        context = [doc["content"] for doc in top_docs]
        return {"context": context, "citations": citations}


class DraftingAgent:
    async def compose(self, request: Any, retrieval: dict[str, Any]) -> DraftResult:
        await asyncio.sleep(0)
        context_summary = "; ".join(retrieval["context"][:2])
        draft = (
            f"Hello,\n\nBased on our records ({context_summary}), here is the response to your request. "
            "Please reach out if further clarification is needed.\n"
        )
        return DraftResult(content=draft, citations=retrieval["citations"])


class VerificationAgent:
    def __init__(self, policy_terms: Iterable[str] | None = None) -> None:
        self.policy_terms = list(policy_terms or ["confidential", "internal use only"])

    async def evaluate(self, request: Any, draft: DraftResult, classification: Classification) -> Scorecard:
        await asyncio.sleep(0)
        body = draft.content.lower()
        subject_terms = set(request.subject.lower().split())
        accuracy_hits = sum(1 for term in subject_terms if term and term in body)
        accuracy = min(1.0, 0.75 + 0.1 * accuracy_hits)
        policy_breaches = sum(1 for term in self.policy_terms if term in body)
        policy_score = 1.0 if policy_breaches == 0 else max(0.5, 1 - 0.2 * policy_breaches)
        tone = 0.9 if "please" in body else 0.75
        hallucination = 0.1 if "records" in body else 0.2
        return Scorecard(accuracy=accuracy, policy=policy_score, tone=tone, hallucination=hallucination)


@dataclass
class EscalationStrategy:
    accuracy_threshold: float = 0.8
    policy_threshold: float = 0.85

    def requires_human(self, scorecard: Scorecard, classification: Classification) -> bool:
        if classification.sensitivity == "high":
            return True
        return scorecard.accuracy < self.accuracy_threshold or scorecard.policy < self.policy_threshold

    def reason(self, scorecard: Scorecard, classification: Classification) -> str:
        if classification.sensitivity == "high":
            return "sensitivity_requires_review"
        reasons: list[str] = []
        if scorecard.accuracy < self.accuracy_threshold:
            reasons.append("accuracy_below_threshold")
        if scorecard.policy < self.policy_threshold:
            reasons.append("policy_below_threshold")
        return ", ".join(reasons) if reasons else "sensitivity_requires_review"

    def audit_reference(self, request: Any) -> str:
        return f"audit-{request.request_id}"


def build_default_agents() -> dict[str, Any]:
    settings = load_settings()
    retrieval_conf = settings.retrieval
    return {
        "classifier": ClassificationAgent(),
        "retriever": RetrievalAgent(top_k=int(retrieval_conf.get("top_k", 5))),
        "drafter": DraftingAgent(),
        "verifier": VerificationAgent(policy_terms=retrieval_conf.get("restricted_terms", [])),
    }
