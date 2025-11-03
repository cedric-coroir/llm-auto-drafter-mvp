import asyncio

from llm_auto_drafter_mvp.evaluation.metrics import Scorecard
from llm_auto_drafter_mvp.orchestration.agent_router import AgentRouter, DraftRequest
from llm_auto_drafter_mvp.orchestration.agents import Classification, ClassificationAgent, VerificationAgent


class HighRiskClassifier(ClassificationAgent):
    async def predict(self, request):  # type: ignore[override]
        return Classification(intent="sensitive", sensitivity="high", priority="urgent")


class LowScoreVerifier(VerificationAgent):
    def __init__(self) -> None:
        super().__init__(policy_terms=[])

    async def evaluate(self, request, draft, classification):  # type: ignore[override]
        return Scorecard(accuracy=0.4, policy=0.4, tone=0.5, hallucination=0.1)


def test_router_returns_draft():
    router = AgentRouter()
    request = DraftRequest(
        request_id="req-1",
        channel="email",
        locale="en-US",
        subject="Pricing inquiry",
        body="Please share the latest pricing sheet.",
    )

    result = asyncio.run(router.route(request))

    assert result.request_id == request.request_id
    assert result.auto_escalated is False
    assert result.draft is not None


def test_high_sensitivity_requests_escalate():
    router = AgentRouter()
    router.classifier = HighRiskClassifier()

    request = DraftRequest(
        request_id="req-2",
        channel="email",
        locale="en-US",
        subject="Sensitive inquiry",
        body="Please update the confidential file.",
    )

    result = asyncio.run(router.route(request))

    assert result.auto_escalated is True
    assert result.draft is None
    assert result.escalation_reason == "sensitivity_requires_review"


def test_low_score_triggers_escalation():
    router = AgentRouter()
    router.verifier = LowScoreVerifier()

    request = DraftRequest(
        request_id="req-3",
        channel="email",
        locale="en-US",
        subject="Complex inquiry",
        body="Request requiring careful compliance.",
    )

    result = asyncio.run(router.route(request))

    assert result.auto_escalated is True
    assert "accuracy_below_threshold" in result.escalation_reason
