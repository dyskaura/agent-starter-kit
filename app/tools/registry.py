from langchain_core.tools import BaseTool

from app.tools.builtin import calculator, current_time


def get_tools() -> list[BaseTool]:
    """集中注册工具，便于教学和后续扩展。"""
    return [calculator, current_time]
