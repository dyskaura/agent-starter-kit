from collections import defaultdict, deque
from threading import Lock

from app.core.config import get_settings


class ConversationMemory:
    """A small in-memory store; replace with Redis/DB in production."""

    def __init__(self) -> None:
        self._messages: dict[str, deque[tuple[str, str]]] = defaultdict(
            lambda: deque(maxlen=get_settings().memory_max_messages)
        )
        self._lock = Lock()

    def add(self, session_id: str, role: str, content: str) -> None:
        with self._lock:
            self._messages[session_id].append((role, content))

    def history(self, session_id: str) -> list[tuple[str, str]]:
        with self._lock:
            return list(self._messages[session_id])


memory = ConversationMemory()
