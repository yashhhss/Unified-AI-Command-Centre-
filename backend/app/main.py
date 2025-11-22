from fastapi import FastAPI
from app.api import notifications, webhooks, workflows, ai

app = FastAPI(title="Unified AI Command Centre - Backend")

app.include_router(notifications.router, prefix="/api/v1/notifications", tags=["notifications"])
app.include_router(webhooks.router, prefix="/webhook", tags=["webhooks"])
app.include_router(workflows.router, prefix="/api/v1/workflows", tags=["workflows"])
app.include_router(ai.router, prefix="/api/v1/ai", tags=["ai"])

@app.get("/")
async def root():
    return {"ok": True, "service": "unified-ai-command-centre"}
