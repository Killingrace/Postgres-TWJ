from sqlalchemy import select
from .base_repo import BaseRepository
from app.core.security.hash_helper import HashHelper
from app.db.models.user import UserORM
from app.db.schemas.user import UserCreate, UserOutput


class UserRepository(BaseRepository):
    async def create_user(self, user_data: UserCreate) -> UserORM:
        new_user = UserORM(
            first_name=user_data.first_name,
            last_name=user_data.last_name,
            email=user_data.email,
            password=HashHelper.hash_password(user_data.password)
        )

        self.session.add(new_user)
        await self.session.commit()
        await self.session.refresh(new_user)

        return new_user


    async def get_user_by_email(self, email: str) -> UserORM | None:
        query = (
            select(UserORM)
            .where(UserORM.email == email)
        )
        user = await self.session.execute(query)
        return user.scalar_one_or_none()


    async def get_user_by_id(self, id: int) -> UserORM | None:
        query = (
            select(UserORM)
            .where(UserORM.id == id)
        )
        user = await self.session.execute(query)
        return user.scalar_one_or_none()