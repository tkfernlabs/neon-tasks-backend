# Neon Tasks Backend

FastAPI + SQLAlchemy (async) backend with PostgreSQL (Neon). Provides CRUD endpoints for tasks.

- DB: Neon (PostgreSQL)
- ORM: SQLAlchemy 2.0 with async
- Server: Uvicorn

Env vars:
- DATABASE_URL: postgres connection string (e.g., postgresql+asyncpg://user:pass@host/db)
- PORT: optional http port (default 8000)
- CORS_ORIGINS: comma-separated allowed origins

Run locally:
```
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

