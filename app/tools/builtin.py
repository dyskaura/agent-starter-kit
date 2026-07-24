import ast
import operator
from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from langchain_core.tools import tool

_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def safe_calculate(expression: str) -> int | float:
    """Evaluate arithmetic without executing arbitrary Python code."""

    def evaluate(node: ast.AST) -> int | float:
        if isinstance(node, ast.Expression):
            return evaluate(node.body)
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in _OPERATORS:
            return _OPERATORS[type(node.op)](evaluate(node.left), evaluate(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in _OPERATORS:
            return _OPERATORS[type(node.op)](evaluate(node.operand))
        raise ValueError("只支持数字、括号和 + - * / // % ** 运算")

    if len(expression) > 200:
        raise ValueError("表达式过长")
    return evaluate(ast.parse(expression, mode="eval"))


@tool
def calculator(expression: str) -> str:
    """计算数学表达式。适合加减乘除、取模和乘方，不适合文字问答。"""
    try:
        return str(safe_calculate(expression))
    except (SyntaxError, ValueError, ZeroDivisionError, OverflowError) as exc:
        return f"计算失败：{exc}"


@tool
def current_time(timezone: str = "Asia/Shanghai") -> str:
    """查询指定 IANA 时区的当前日期和时间，例如 Asia/Shanghai。"""
    try:
        now = datetime.now(ZoneInfo(timezone))
        return now.strftime("%Y-%m-%d %H:%M:%S %Z")
    except ZoneInfoNotFoundError:
        return "时区无效，请使用 Asia/Shanghai、UTC 等 IANA 时区名称。"
