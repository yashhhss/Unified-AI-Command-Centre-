from fastapi import APIRouter
from pydantic import BaseModel
from typing import List, Optional
from app.services.workflow_worker import enqueue_notification

router = APIRouter()

class SendRequest(BaseModel):
    user_ids: List[str]
    template_id: str
    channel: str
    variables: Optional[dict] = {}

@router.post("/send")
async def send_notification(req: SendRequest):
    for uid in req.user_ids:
        await enqueue_notification(user_id=uid, template_id=req.template_id, channel=req.channel, variables=req.variables)
    return {"status":"queued", "count": len(req.user_ids)}
