from fastapi import APIRouter, Request
from app.services.ai_service import analyze_text
from app.services.workflow_worker import on_inbound

router = APIRouter()

@router.post("/whatsapp")
async def whatsapp_webhook(request: Request):
    payload = await request.json()
    # Normalize payload (this is a simplified demo)
    phone = payload.get('phone') or payload.get('from') or payload.get('sender')
    text = payload.get('text') or payload.get('message') or ''
    audio_url = payload.get('audio_url')
    inbound = { "phone": phone, "text": text, "audio_url": audio_url }
    result = analyze_text(text or "")
    # Attach metadata
    result["phone"] = phone
    await on_inbound(result)
    return {"status":"processed", "result": result}
