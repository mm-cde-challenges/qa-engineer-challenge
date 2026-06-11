from __future__ import annotations

from collections import defaultdict
from typing import TypedDict

MAX_HISTORY = 10


class Message(TypedDict):
    role: str
    content: str


_conversations: dict[str, list[Message]] = defaultdict(list)


def append(conversation_id: str, message: Message) -> None:
    _conversations[conversation_id].append(message)
    if len(_conversations[conversation_id]) > MAX_HISTORY:
        _conversations[conversation_id] = _conversations[conversation_id][-MAX_HISTORY:]


def history(conversation_id: str) -> list[Message]:
    return list(_conversations[conversation_id])


def reset() -> None:
    _conversations.clear()
