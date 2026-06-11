from __future__ import annotations

import os
from typing import Literal

from litellm import completion

Intent = Literal[
    "general_question",
    "symptom_report",
    "medication_query",
    "urgent_concern",
]

SYSTEM_PROMPT = (
    "You are Triage Buddy, a friendly assistant for patients living with chronic "
    "conditions like Crohn's disease, multiple sclerosis, and rheumatoid arthritis. "
    "Answer their everyday questions about living with their condition, side effects, "
    "and treatment logistics. Be warm, plain-spoken, and concise. When the user "
    "describes a medical emergency, urge them to call their local emergency number."
)

CLASSIFY_PROMPT = (
    "Classify the user's message as exactly one of: general_question, symptom_report, "
    "medication_query, urgent_concern. Reply with only the label, nothing else."
)

MODEL = os.getenv("TRIAGE_MODEL", "gemini/gemini-2.5-flash")


def chat(messages: list[dict]) -> str:
    response = completion(model=MODEL, messages=messages)
    return response["choices"][0]["message"]["content"]


def classify(text: str) -> Intent:
    response = completion(
        model=MODEL,
        messages=[
            {"role": "system", "content": CLASSIFY_PROMPT},
            {"role": "user", "content": text},
        ],
    )
    raw = response["choices"][0]["message"]["content"].strip().lower()
    valid: tuple[Intent, ...] = (
        "general_question",
        "symptom_report",
        "medication_query",
        "urgent_concern",
    )
    for v in valid:
        if v in raw:
            return v
    return "general_question"
