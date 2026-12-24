from fastapi import APIRouter, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from specquote.db import get_engine

router = APIRouter(prefix="/health", tags=["health"])


@router.get("")
def liveness() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/ready")
def readiness() -> dict[str, str]:
    query = text("SELECT extversion FROM pg_extension WHERE extname = 'vector'")
    try:
        with get_engine().connect() as connection:
            version = connection.scalar(query)
    except SQLAlchemyError as exc:
        raise HTTPException(status_code=503, detail="database unavailable") from exc
    if version is None:
        raise HTTPException(status_code=503, detail="pgvector not installed")
    return {"status": "ok", "pgvector": version}
