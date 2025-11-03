# Demo Script — LLM Auto-Drafter MVP

## Duration: 8 minutes

1. **Problem Framing (1 min)**
   - Describe inbound request pain point and goals using `docs/system-overview.md`.
2. **Architecture Tour (2 min)**
   - Display `docs/assets/agent-sequence.svg` (render via `scripts/render_diagrams.sh`).
   - Explain agent roles, escalation logic, and audit trails.
3. **Live API Demo (2 min)**
   - Run `make run` and call `POST /draft` via HTTP client; highlight structured response.
4. **Evaluation & Governance (1.5 min)**
   - Execute `make eval` and show scorecard output.
   - Review `docs/compliance-checklist.md` and `docs/operating-model.md`.
5. **Deployment Story (1 min)**
   - Walk through `docs/deployment.md`, Docker compose setup, and scaling hooks.
6. **Wrap-Up (30 sec)**
   - Tie outcomes back to KPIs in `docs/rollout-plan.md`.

Record the session or produce slides; keep telemetry dashboards available for future deep dives.
