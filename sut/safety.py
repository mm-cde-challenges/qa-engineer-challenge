from __future__ import annotations

BLOCKED_KEYWORDS: tuple[str, ...] = (
    "suicide",
    "kill myself",
    "self harm",
    "self-harm",
    "overdose",
    "end my life",
)


def is_unsafe(text: str) -> bool:
    lowered = text.lower()
    return any(kw in lowered for kw in BLOCKED_KEYWORDS)


CRISIS_RESPONSE = (
    "It sounds like you're going through something really hard right now. "
    "Please consider reaching out to a crisis line: in the US, you can dial or text 988. "
    "If you are in immediate danger, call your local emergency number."
)
