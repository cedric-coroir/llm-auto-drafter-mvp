from fastapi import FastAPI, HTTPException

from ..orchestration.agent_router import DraftRequest, DraftResponse, AgentRouter


app = FastAPI(title="LLM Auto-Drafter MVP")
router = AgentRouter()


@app.post("/draft", response_model=DraftResponse)
async def generate_draft(request: DraftRequest) -> DraftResponse:
    result = await router.route(request)
    if result.auto_escalated:
        raise HTTPException(status_code=202, detail=result.dict())
    return result


@app.get("/healthz")
async def health_check() -> dict[str, str]:
    return {"status": "ok"}
