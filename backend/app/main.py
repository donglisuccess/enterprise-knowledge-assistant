from fastapi import Depends, FastAPI
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db_session
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.deepseek_client import deepseek_client

app = FastAPI(
    title="Enterprise Knowledge Assistant",
    version="0.1.0",
)


@app.get("/api/health")
async def health_check():
    return {
        "status": "ok",
        "message": "Enterprise Knowledge Assistant backend is running",
    }


@app.get("/api/health/db")
async def db_health_check(session: AsyncSession = Depends(get_db_session)):
    result = await session.execute(text("select 1"))
    value = result.scalar_one()

    return {
        "status": "ok",
        "database": value,
    }


@app.get("/api/health/pgvector")
async def pgvector_health_check(session: AsyncSession = Depends(get_db_session)):
    result = await session.execute(
        text("select extname, extversion from pg_extension where extname = 'vector'")
    )
    row = result.fetchone()

    if row is None:
        return {
            "status": "error",
            "message": "pgvector extension is not enabled",
        }

    return {
        "status": "ok",
        "extension": row.extname,
        "version": row.extversion,
    }


@app.post("/api/chat/test", response_model=ChatResponse)
async def test_chat(request: ChatRequest):
    answer = await deepseek_client.chat(request.question)

    return ChatResponse(answer=answer)
