from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.routers.auth import router as auth_router
from app.routers.protect import router as protect_router
from app.util.init import create_tables

@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_tables() # init db
    yield

app = FastAPI(lifespan=lifespan)
app.include_router(auth_router, tags=["auth"], prefix="/auth")
app.include_router(protect_router, tags=["protected"], prefix="/protect")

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
