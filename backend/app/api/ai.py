from fastapi import APIRouter
from pydantic import BaseModel
from app.services.ai_service import analyze_text, generate_reply

router = APIRouter()

class AnalyzeReq(BaseModel):
    text: str
    user_id: str = None

@router.post("/process_message")
async def process_message(req: AnalyzeReq):
    return analyze_text(req.text)

class GenerateReq(BaseModel):
    intent: str
    language: str
    variables: dict = {}

@router.post("/generate_reply")
async def gen(req: GenerateReq):
    return generate_reply(req.intent, req.language, req.variables)
