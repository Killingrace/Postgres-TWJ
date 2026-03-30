from fastapi.exceptions import HTTPException
from app.db.models.user import UserORM
from app.db.repository.user_repo import UserRepository
from app.db.schemas.user import UserCreate, UserLogin, Tokens
from app.core.security.hash_helper import HashHelper
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.config import settings
from app.core.security.auth_handler import AuthHandler


class UserService:
    def __init__(self, session: AsyncSession) -> None:
        self.__userRepository = UserRepository(session=session)

    async def signup(self, user_details: UserCreate) -> UserORM:
        if await self.__userRepository.get_user_by_email(email=user_details.email):
            raise HTTPException(status_code=400, detail="Please Login!")
        
        return await self.__userRepository.create_user(user_data=user_details)
    

    async def login(self, login_details: UserLogin) -> Tokens:
        user = await self.__userRepository.get_user_by_email(email=login_details.email)

        if not user:
            raise HTTPException(status_code=400, detail="No account!")
        
        if not HashHelper.verify_password(login_details.password, user.password):
            raise HTTPException(status_code=400, detail="Incorrect password!")
        
        access_token = AuthHandler.create_token(user_id=user.id, exp_time=settings.ACCESS_TOKEN_EXP, token_type="access")
        refresh_token = AuthHandler.create_token(user_id=user.id, exp_time=settings.REFRESH_TOKEN_EXP, token_type="refresh")

        if not access_token or not refresh_token:
            raise HTTPException(status_code=500, detail="Unable to process request!")

        return Tokens(
            access_token=access_token,
            refresh_token=refresh_token
        )