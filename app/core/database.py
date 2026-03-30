from typing import AsyncGenerator, Annotated
from contextlib import asynccontextmanager
from fastapi import Depends
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine, AsyncSession
from app.core.config import settings
from sqlalchemy.orm import DeclarativeBase

engine = create_async_engine(
    settings.DATABASE_URL
)

SessionLocal = async_sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

class BaseORM(DeclarativeBase):
    pass


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        await db.close() # type: ignore

DataBase = Annotated[AsyncSession, Depends(get_db)]