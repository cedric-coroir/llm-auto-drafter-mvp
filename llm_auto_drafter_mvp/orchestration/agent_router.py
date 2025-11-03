from __future__ import annotations

from dataclasses import dataclass, field

from pydantic import BaseModel, Field

from ..configuration import Settings, load_settings
from .agents import (
    ClassificationAgent,
    RetrievalAgent,
    DraftingAgent,
    VerificationAgent,
    EscalationStrategy,
    build_default_agents,
)


class DraftRequest(BaseModel):
    request_id: str = Field(..., description="Unique identifier for traceability.")
    channel: str = Field(..., description="Originating channel such as email, chat, ticket.")
    locale: str = Field(default="en-US", description="Locale for tone and compliance rules.")
    subject: str
    body: str
    metadata: dict[str, str] = Field(default_factory=dict)


class DraftResponse(BaseModel):
    request_id: str
    draft: str | None = None
    citations: list[str] = Field(default_factory=list)
    scorecard: dict[str, float] = Field(default_factory=dict)
    auto_escalated: bool = False
    escalation_reason: str | None = None
    audit_reference: str


@dataclass
class AgentRouter:
    settings: Settings = field(default_factory=load_settings)
    classifier: ClassificationAgent | None = None
    retriever: RetrievalAgent | None = None
    drafter: DraftingAgent | None = None
    verifier: VerificationAgent | None = None
    escalation: EscalationStrategy = field(init=False)

    def __post_init__(self) -> None:
        if not all([self.classifier, self.retriever, self.drafter, self.verifier]):
            agents = build_default_agents()
            self.classifier = self.classifier or agents["classifier"]
            self.retriever = self.retriever or agents["retriever"]
            self.drafter = self.drafter or agents["drafter"]
            self.verifier = self.verifier or agents["verifier"]
        self.escalation = EscalationStrategy(
            accuracy_threshold=self.settings.evaluation.accuracy_threshold,
            policy_threshold=self.settings.evaluation.policy_threshold,
        )

    async def route(self, request: DraftRequest) -> DraftResponse:
        assert self.classifier and self.retriever and self.drafter and self.verifier
        classification = await self.classifier.predict(request)
        retrieval = await self.retriever.retrieve(request, classification)
        draft = await self.drafter.compose(request, retrieval)
        scorecard = await self.verifier.evaluate(request, draft, classification)
        draft.scorecard = scorecard
        scorecard_dict = scorecard.as_dict()
        if self.escalation.requires_human(scorecard, classification):
            return DraftResponse(
                request_id=request.request_id,
                auto_escalated=True,
                escalation_reason=self.escalation.reason(scorecard, classification),
                audit_reference=self.escalation.audit_reference(request),
                scorecard=scorecard_dict,
            )
        return DraftResponse(
            request_id=request.request_id,
            draft=draft.content,
            citations=draft.citations,
            scorecard=scorecard_dict,
            auto_escalated=False,
            audit_reference=self.escalation.audit_reference(request),
        )
