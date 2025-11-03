# Deployment Notes

## Containerised Demo
- Build and run via `docker-compose -f deploy/docker-compose.yaml up --build`.
- API exposed on `http://localhost:8000`; evaluator container runs scorecard checks post-start.

## Production Considerations
- Replace `config/settings.yaml` with environment-specific configuration and set `LLM_AUTODRAFTER_SETTINGS`.
- Mount secrets (API keys, vector store credentials) via Kubernetes secrets or cloud secret managers.
- Instrument OTLP exporters defined in `config/settings.yaml` into your observability stack.
- Configure CI to run `make test` and `make eval` before promoting images.

## Scaling Hooks
- Horizontal pod autoscaler based on request latency / queue depth.
- Optional streaming interface using message queue (extend `app/main.py`).
- Canary deployments managed via service mesh or progressive delivery tool (e.g., Argo Rollouts).
