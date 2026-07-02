# AGENTS.md

## Cursor Cloud specific instructions

### Overview
Single Python service: a FastAPI webhook chatbot for "Lange Plumbing & Fire Protection".
- `main.py` — FastAPI app (`GET /` health check, `POST /webhook`).
- `bot_logic.py` — intent routing (emergency / fire / plumbing / default menu).
- `ai_handler.py` — Pinecone + OpenAI helpers are **mocked** (hardcoded responses); no API keys or network calls are required to run or test.
- No database, no external services, no environment variables/secrets needed.

### Environment
- Dependencies are installed into a virtualenv at `.venv/` (Debian's system pip is externally-managed, so a venv is required). The startup update script creates/refreshes `.venv`.
- `pytest` is installed by the update script; it is intentionally not listed in `requirements.txt` (that file holds runtime deps only).
- Activate with `. .venv/bin/activate` before running commands, or call binaries directly (e.g. `.venv/bin/pytest`).

### Run / test / lint / build
- Tests: `.venv/bin/pytest` (5 tests in `test_chatbot.py`, run against the app in-process via `TestClient` — no running server needed).
- Dev server: `.venv/bin/uvicorn main:app --host 0.0.0.0 --port 8000 --reload` (or `.venv/bin/python main.py`). Serves on port 8000; interactive Swagger UI at `/docs`.
- Lint: none configured. Build: none (plain Python, no build step).

### Quick manual check
```
curl http://localhost:8000/
curl -X POST http://localhost:8000/webhook -H "Content-Type: application/json" -d '{"message":"my toilet is running"}'
```
