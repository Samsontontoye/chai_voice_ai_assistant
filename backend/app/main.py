from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.chat import router as chat_router
from app.core.config import settings


app = FastAPI(
    title=settings.app_name,
    description=(
        "Voice-enabled health worker decision-support "
        "and operational intelligence assistant."
    ),
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health_check():

    return {
        "status": "healthy",
        "application": settings.app_name,
        "environment": settings.app_env,
    }

@app.get("/")
async def root():
    return {
        "application": "CHAI Voice",
        "message": "Health Worker Assistant API is running",
        "docs": "/docs",
        "health": "/health",
    }


app.include_router(chat_router)