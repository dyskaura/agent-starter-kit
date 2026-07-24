from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000, examples=["什么是 Python 列表？"])
    session_id: str = Field(default="default", min_length=1, max_length=80)


class ChatResponse(BaseModel):
    answer: str
    session_id: str
    mode: str


class ToolInfo(BaseModel):
    name: str
    description: str
