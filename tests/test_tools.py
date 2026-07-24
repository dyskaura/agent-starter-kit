import pytest

from app.tools.builtin import safe_calculate


def test_safe_calculate() -> None:
    assert safe_calculate("(12 + 8) * 3") == 60


def test_safe_calculate_rejects_code() -> None:
    with pytest.raises(ValueError):
        safe_calculate("__import__('os').getcwd()")
