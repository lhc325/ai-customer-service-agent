from fastapi import APIRouter
from pydantic import BaseModel
from app.agents.orchestrator import Orchestrator

router = APIRouter(prefix="/api")

orchestrator = Orchestrator()

class ChatRequest(BaseModel):
    user_id: str
    message: str

@router.post("/chat")
async def chat(req: ChatRequest):
    result = await orchestrator.handle(
        user_id=req.user_id,
        message=req.message
    )

    return result