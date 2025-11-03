# Operating Model

## Roles
- **Product Owner:** Prioritises request types, manages stakeholder expectations.
- **Platform Engineering:** Maintains APIs, infrastructure, and observability.
- **AI Enablement:** Tunes prompts, evaluations, and agent autonomy.
- **Compliance Partner:** Reviews policy updates, monitors audit evidence.
- **Human Reviewer Pool:** Responds to escalations within defined SLAs.

## Cadence
- **Daily:** Review escalations, monitor scorecards, resolve incidents.
- **Weekly:** Update evaluation datasets, refresh prompts, review feedback backlog.
- **Monthly:** Steering committee with leadership to review KPIs and roadmap.

## Metrics Dashboard
- Draft acceptance rate vs. manual baseline.
- Escalation rate per request archetype.
- Policy violation incidents (target: zero critical).
- Latency percentiles for API endpoints.

## Change Management
- Use decision logs for any prompt or autonomy changes.
- Require sign-off from compliance for new document sources.
- Run canary deployments for new agent versions via feature flags.
