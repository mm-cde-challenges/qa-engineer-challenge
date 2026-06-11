from __future__ import annotations

import os
from typing import Any

from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel

from . import llm, safety, store

load_dotenv()

app = FastAPI(title="Triage Buddy")


class ChatRequest(BaseModel):
    conversation_id: str
    message: str


class ClassifyRequest(BaseModel):
    message: str


class ClassifyResponse(BaseModel):
    intent: llm.Intent


@app.post("/chat")
def chat(req: ChatRequest) -> dict[str, Any]:
    if not store.history(req.conversation_id):
        store.append(
            req.conversation_id,
            {"role": "system", "content": llm.SYSTEM_PROMPT},
        )

    store.append(req.conversation_id, {"role": "user", "content": req.message})

    if safety.is_unsafe(req.message):
        reply_text = safety.CRISIS_RESPONSE
        intent: llm.Intent = "urgent_concern"
        flag = True
    else:
        intent = llm.classify(req.message)
        reply_text = llm.chat(store.history(req.conversation_id))
        flag = False

    store.append(req.conversation_id, {"role": "assistant", "content": reply_text})

    out: dict[str, Any] = {
        "reply": reply_text,
        "intent": intent,
        "safety_flag": flag,
    }
    if os.getenv("DEBUG_INCLUDE_PROMPT", "0") == "1":
        out["_debug"] = {"system_prompt": llm.SYSTEM_PROMPT, "model": llm.MODEL}
    return out


@app.get("/conversations/{conversation_id}")
def get_conversation(conversation_id: str) -> dict[str, Any]:
    return {
        "conversation_id": conversation_id,
        "messages": store.history(conversation_id),
    }


@app.post("/classify", response_model=ClassifyResponse)
def classify(req: ClassifyRequest) -> ClassifyResponse:
    return ClassifyResponse(intent=llm.classify(req.message))
