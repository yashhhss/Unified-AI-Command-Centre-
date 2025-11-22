from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict, Any
from app.services.workflow_worker import start_workflow

router = APIRouter()

class StartReq(BaseModel):
    workflow_id: str
    user_id: str
    variables: Dict[str, Any] = {}

@router.post("/start")
async def start(req: StartReq):
    instance_id = await start_workflow(req.workflow_id, req.user_id, req.variables)
    return {"instance_id": instance_id}
