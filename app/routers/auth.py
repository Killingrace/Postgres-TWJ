from fastapi.responses import Response
from app.core.config import settings
from fastapi import APIRouter
from app.db.schemas.user import UserCreate, UserLogin, UserOutput
from app.core.database import DataBase
from app.service.user_service import UserService
router = APIRouter()



@router.post("/signup", response_model=UserOutput, status_code=201)
async def sign_up(user: UserCreate, db: DataBase):
    return await UserService(session=db).signup(user_details=user)

@router.post("/login", status_code=201)
async def login(user: UserLogin, db: DataBase, response: Response):
    result = await UserService(session=db).login(login_details=user)
    response.set_cookie(
        key=settings.COOKIE_NAME,
        value=result.refresh_token,
        httponly=True,
        secure=False, # change after
        samesite="lax",
        max_age=settings.REFRESH_TOKEN_EXP
    )
    return {
        "token_type": "Bearer",
        "token": result.access_token
    }


