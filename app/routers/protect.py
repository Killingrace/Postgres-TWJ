from fastapi import APIRouter
from app.db.schemas.user import Tokens
from fastapi import Depends
from app.core.config import settings
from fastapi.responses import Response
from typing import Annotated
from app.db.schemas.user import UserOutput
from app.util.protect_route import get_user_from_access_token, update_access_token

router = APIRouter()


@router.get("/protected")
async def read_protected(current_user: Annotated[UserOutput, Depends(get_user_from_access_token)]) -> UserOutput:
    return current_user


@router.post("/refresh")
async def refresh_access_token(
    tokens: Annotated[Tokens, Depends(update_access_token)],
    response: Response
):
    response.set_cookie(
        key=settings.COOKIE_NAME,
        value=tokens.refresh_token,
        httponly=True,
        secure=True,
        samesite="lax",
        max_age=settings.REFRESH_TOKEN_EXP
    )
    return{
        "acces_token_type": "Bearer",
        "token": tokens.access_token
    }
