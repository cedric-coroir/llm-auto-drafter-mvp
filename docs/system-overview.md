# System Overview

## Context
- Teams receive a high volume of inbound requests requiring rapid, consistent, and compliant responses.
- Manual drafting is costly and inconsistent; existing automation lacks context awareness.
- The MVP must deliver measurable accuracy improvements while satisfying data privacy and audit requirements.

## Components
- **API Layer (`app/`):** FastAPI service exposing endpoints for draft generation, feedback, and health checks. Instruments traces and pushes metrics to Prometheus.
- **Agent Orchestrator (`orchestration/`):** Coordinates classification, retrieval, drafting, verification, and escalation logic.
- **Retrieval Engine:** Vector store (e.g., pgvector, Azure Cognitive Search) with metadata filters for document freshness and sensitivity.
- **LLM Provider Abstraction:** Supports swapping providers (OpenAI, Azure OpenAI, local models) with feature flags for failover.
- **Human-in-the-Loop:** Integration hooks for escalation to reviewers via queue or collaboration tool.
- **Evaluation Harness (`evaluation/`):** Offline tests and online monitors measuring accuracy, style, policy compliance.
- **Observability:** Structured logging, tracing, and audit trails accessible to compliance and ops teams.

## Sequence
1. Request ingested via API or message queue.
2. Classifier agent predicts intent, priority, sensitivity.
3. Retriever agent assembles context slices with citations.
4. Drafter agent composes response using templated prompting.
5. Verifier agent checks intent alignment, tone, compliance policies.
6. If high confidence, response returned with metadata and audit ID; otherwise escalated.

## Data Flow Notes
- All prompts and context fragments tagged with PII classification labels.
- Responses store provenance (document IDs, embedding versions) for traceability.
- Feedback loop feeds evaluation dataset for continuous improvement.

## Non-Functional Considerations
- Target latency < 3 seconds for 80% of drafts with median token budget < 2k tokens.
- Enforce region-specific data residency through configuration and policy checks.
- High availability through multi-region inference endpoints with circuit breakers.
