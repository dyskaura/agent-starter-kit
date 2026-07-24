from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse

from app.api.routes import router
from app.core.config import get_settings

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    description="面向新手的 Python + LangChain + Agent 学习型 API",
    version="0.1.0",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(router, prefix="/api/v1")


@app.get("/", response_class=HTMLResponse, include_in_schema=False)
def home() -> str:
    return """
    <main style="font-family:system-ui;max-width:760px;margin:60px auto;padding:20px">
      <h1>🤖 Agent Starter Kit</h1>
      <p>服务已启动。这里是你的 Python、LangChain 与 Agent 学习起点。</p>
      <p><a href="/docs">打开 Swagger API 文档 →</a></p>
    </main>
    """
