from app.core.database import engine, BaseORM
from app.db.models.user import UserORM

async def create_tables():
    async with engine.begin() as conn:
        await conn.run_sync(BaseORM.metadata.create_all)
