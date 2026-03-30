from app.core.config import settings
from fastapi import Depends, HTTPException, Cookie
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from typing import Annotated
from app.db.schemas.user import Tokens
from app.db.repository.user_repo import UserRepository
from app.core.security.auth_handler import AuthHandler
from app.core.database import DataBase
from app.db.schemas.user import UserOutput

auth_exception = HTTPException(status_code=401, detail="Invalid auth creds!")
security = HTTPBearer()

async def get_user_from_access_token(
    db: DataBase,
    creds: Annotated[HTTPAuthorizationCredentials | None, Depends(security)] = None,
) -> UserOutput:

    if not creds:
        raise auth_exception

    access_token = creds.credentials

    payload = AuthHandler.decode_token(token=access_token)

    if not payload:
        raise auth_exception
    
    user_id = payload.get("user_id")

    if not user_id:
        raise auth_exception
    
    user = await UserRepository(session=db).get_user_by_id(id=user_id)

    if not user:
        raise auth_exception

    return UserOutput(
        id=user.id,
        first_name=user.first_name,
        last_name=user.last_name,
        email=user.email,
    )


async def update_access_token(
    db: DataBase,
    refresh_token: Annotated[str | None, Cookie(alias=settings.COOKIE_NAME)] = None
) -> Tokens:
    if not refresh_token:
        raise auth_exception
    
    payload = AuthHandler.decode_token(token=refresh_token)

    if not payload:
        raise auth_exception
    
    if payload.get("token_type") != "refresh":
        raise auth_exception

    user_id = payload.get("user_id")

    if not user_id:
        raise auth_exception
    
    user = await UserRepository(session=db).get_user_by_id(id=user_id)

    if not user:
        raise auth_exception
    
    access_token = AuthHandler.create_token(user_id=user.id, exp_time=settings.ACCESS_TOKEN_EXP, token_type="access")
    new_refresh_token = AuthHandler.create_token(user_id=user.id, exp_time=settings.REFRESH_TOKEN_EXP, token_type="refresh")

    return Tokens(
        access_token=access_token,
        refresh_token=new_refresh_token,
    )