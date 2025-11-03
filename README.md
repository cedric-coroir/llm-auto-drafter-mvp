# LLM Auto-Drafter MVP

Production-focused blueprint for an LLM-powered assistant that drafts responses to inbound requests using retrieval, multi-agent orchestration, and compliance guardrails. Designed as a showcase of how to bring an AI MVP from concept to resilient deployment.

## Capabilities
- Multi-agent workflow coordinating retrieval, drafting, reviewer, and compliance agents.
- Retrieval augmented generation with topic-aware prompting and metadata filters.
- Evaluation harness scoring accuracy, tone, policy adherence, and hallucination risk.
- Observability and audit logging with trace IDs for every response.

## Architecture
```mermaid
flowchart TD
    I[Inbound Request Queue] --> P[Prefilter & Classification]
    P --> R[Retriever Agent]
    R --> C[Context Packager]
    C --> D[Drafter Agent]
    D --> V[Verifier Agent]
    V -->|High Confidence| O[Response API]
    V -->|Low Confidence| H[Human Review Queue]
    H --> O
    O --> L[Audit Trail + Metrics]
```

![Agent sequence](docs/assets/agent-sequence.svg)

## Repository Layout
- `app/` — FastAPI service exposing REST endpoints and wiring telemetry.
- `orchestration/` — Agent router, prompt builders, policy enforcement hooks.
- `evaluation/` — Offline and online evaluation harness with scenario coverage.
- `docs/` — System overview, deployment notes, playbooks.
- `config/` — Environment-specific settings and feature toggles.
- `tests/` — Pytest suites covering critical workflows.
- `scripts/` — CLI helpers for evaluation and operational tasks.
- `scripts/render_diagrams.sh` — convenience wrapper to render Mermaid sequence diagrams.
- `deploy/` — Docker Compose and deployment scaffolding for demos.
- `docs/assets/` — Diagrams, demo recordings, and dashboard snapshots for stakeholder reviews (`docs/assets/agent-sequence.mmd` + `.svg` rendered via `scripts/render_diagrams.sh`).

## Quick Start
1. Install dependencies with `pip install -r requirements.txt`.
2. Run `uvicorn app.main:app --reload` to start the API.
3. Execute `pytest` to exercise the evaluation harness and contract tests.
4. Run `scripts/evaluate.py evaluation/scenarios/pilot.json` to validate scorecard thresholds prior to deployment.
5. Optionally use `docker-compose -f deploy/docker-compose.yaml up` for containerised demos.
6. Script your recording with `docs/demo-script.md` to showcase the MVP end-to-end.

## Delivery Notes
- Start with sandboxed corpuses and iterate with compliance partners.
- Capture decision logs for prompt templates, agent autonomy, and human escalation.
- Integrate the evaluation harness into CI to prevent regressions before promotion.
- Align with `docs/compliance-checklist.md` and `docs/operating-model.md` to keep governance and delivery in sync.
- Use the `Makefile` targets (`install`, `test`, `run`, `eval`) for fast developer workflows.

## Deployment
- `docs/deployment.md` outlines container usage, production readiness, and scaling levers.
- `deploy/docker-compose.yaml` + root `Dockerfile` enable quick demos or local integration tests.

## Configuration
- `config/settings.yaml` controls retrieval topology, model selection, and evaluation thresholds.
- `llm_auto_drafter_mvp/configuration.py` loads settings with typed access for routers and agents.
- Override via environment-specific YAML files and set `LLM_AUTODRAFTER_SETTINGS` to the desired path.
