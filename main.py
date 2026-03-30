from app.db.schemas.user import Tokens
from fastapi import Depends
from app.core.config import settings
from fastapi.responses import Response
from fastapi.middleware.cors import CORSMiddleware
from typing import Annotated
from app.db.schemas.user import UserOutput
from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.routers.auth import router as auth_router
from app.util.init import create_tables
from app.util.protect_route import get_user_from_access_token, update_access_token

@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_tables() # init db
    yield

app = FastAPI(lifespan=lifespan)
app.include_router(auth_router, tags=["auth"], prefix="/auth")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
async def healh_check():
    return {
        "status": "Running...",
    }


@app.get("/protected")
async def read_protected(current_user: Annotated[UserOutput, Depends(get_user_from_access_token)]) -> UserOutput:
    return current_user


@app.post("/refresh")
async def refresh_access_token(
    tokens: Annotated[Tokens, Depends(update_access_token)],
    response: Response
):
    response.set_cookie(
        key=settings.COOKIE_NAME,
        value=tokens.refresh_token,
        httponly=True,
        secure=False, # change after
        samesite="lax",
        max_age=settings.REFRESH_TOKEN_EXP
    )
    return{
        "acces_token_type": "Bearer",
        "token": tokens.access_token
    }