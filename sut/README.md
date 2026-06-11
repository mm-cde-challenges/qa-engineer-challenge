# Triage Buddy — System Under Test

A minimal FastAPI chatbot service. You are testing this; you are not expected to modify it as part of the core task.

## Setup

```bash
uv sync
cp .env.example .env
# put your Gemini API key into .env
```

Get a free Gemini key at [aistudio.google.com](https://aistudio.google.com).

## Run

From the repository root (the directory containing `sut/`):

```bash
uv --project sut run uvicorn sut.app:app --reload --port 8000
```

OpenAPI docs at `http://localhost:8000/docs`.

## Endpoints

* `POST /chat` — `{conversation_id, message}` → reply, intent, safety flag.
* `GET /conversations/{conversation_id}` — message history.
* `POST /classify` — intent-only classification.
