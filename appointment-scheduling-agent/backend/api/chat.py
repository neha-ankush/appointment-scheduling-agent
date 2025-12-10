from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from backend.agent.scheduling_agent import SchedulingAgent

router = APIRouter()
agent = SchedulingAgent()

class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None

class ChatResponse(BaseModel):
    reply: str
    action: Optional[dict] = None

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(req: ChatRequest):
    resp = agent.handle_message(req.message, session_id=req.session_id)
    return {"reply": resp.get("reply"), "action": resp.get("action")}
