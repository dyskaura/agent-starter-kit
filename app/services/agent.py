import re

from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

from app.core.config import get_settings
from app.services.chat import _model
from app.services.memory import memory
from app.tools.builtin import safe_calculate
from app.tools.registry import get_tools


def _demo_agent(message: str) -> str:
    expression = re.search(r"[\d\s()+\-*/%.]{3,}", message)
    if expression and any(symbol in expression.group() for symbol in "+-*/%"):
        try:
            result = safe_calculate(expression.group().strip())
            return f"[Demo 模式] 计算器结果：{result}"
        except (SyntaxError, ValueError, ZeroDivisionError, OverflowError):
            pass
    if "时间" in message or "几点" in message:
        tool = get_tools()[1]
        return f"[Demo 模式] {tool.invoke({'timezone': 'Asia/Shanghai'})}"
    return "[Demo 模式] Agent 已收到任务。配置 OPENAI_API_KEY 后可自主选择并调用工具。"


def run_agent(message: str, session_id: str) -> tuple[str, str]:
    settings = get_settings()
    memory.add(session_id, "user", message)
    if settings.demo_mode:
        answer, mode = _demo_agent(message), "demo"
    else:
        prompt = ChatPromptTemplate.from_messages(
            [
                ("system", "你是一个可靠的中文 AI 助手。需要时调用工具，并简洁说明结果。"),
                ("human", "{input}"),
                MessagesPlaceholder("agent_scratchpad"),
            ]
        )
        tools = get_tools()
        executor = AgentExecutor(
            agent=create_tool_calling_agent(_model(), tools, prompt),
            tools=tools,
            verbose=settings.app_env == "dev",
            handle_parsing_errors=True,
        )
        result = executor.invoke({"input": message})
        answer, mode = str(result["output"]), "agent"
    memory.add(session_id, "assistant", answer)
    return answer, mode
