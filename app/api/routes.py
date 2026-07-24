from fastapi import APIRouter

from app.core.config import get_settings
from app.schemas.chat import ChatRequest, ChatResponse, ToolInfo
from app.services.agent import run_agent
from app.services.chat import chat
from app.tools.registry import get_tools

router = APIRouter()


@router.get("/health", tags=["system"])
def health() -> dict[str, str | bool]:
    settings = get_settings()
    return {"status": "ok", "environment": settings.app_env, "demo_mode": settings.demo_mode}


@router.get("/tools", response_model=list[ToolInfo], tags=["agent"])
def tools() -> list[ToolInfo]:
    return [ToolInfo(name=item.name, description=item.description) for item in get_tools()]


@router.post("/chat", response_model=ChatResponse, tags=["chat"])
def create_chat(request: ChatRequest) -> ChatResponse:
    answer, mode = chat(request.message, request.session_id)
    return ChatResponse(answer=answer, session_id=request.session_id, mode=mode)


@router.post("/agent/run", response_model=ChatResponse, tags=["agent"])
def create_agent_run(request: ChatRequest) -> ChatResponse:
    answer, mode = run_agent(request.message, request.session_id)
    return ChatResponse(answer=answer, session_id=request.session_id, mode=mode)
