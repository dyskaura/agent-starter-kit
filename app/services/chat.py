from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI

from app.core.config import get_settings
from app.services.memory import memory


def _model() -> ChatOpenAI:
    settings = get_settings()
    kwargs = {
        "model": settings.openai_model,
        "api_key": settings.openai_api_key,
        "temperature": 0.2,
    }
    if settings.openai_base_url:
        kwargs["base_url"] = settings.openai_base_url
    return ChatOpenAI(**kwargs)


def chat(message: str, session_id: str) -> tuple[str, str]:
    settings = get_settings()
    memory.add(session_id, "user", message)
    if settings.demo_mode:
        answer = (
            "[Demo 模式] 我已收到你的问题。配置 OPENAI_API_KEY 后，我会连接真实大模型。"
            f"\n\n你说的是：{message}"
        )
        mode = "demo"
    else:
        messages = [SystemMessage(content="你是耐心的 Python 与 AI 编程老师，回答清晰、简洁。")]
        for role, content in memory.history(session_id)[:-1]:
            messages.append(
                HumanMessage(content=content) if role == "user" else AIMessage(content=content)
            )
        messages.append(HumanMessage(content=message))
        response = _model().invoke(messages)
        answer = str(response.content)
        mode = "model"
    memory.add(session_id, "assistant", answer)
    return answer, mode
