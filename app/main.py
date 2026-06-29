from fastapi import FastAPI

from app.api.routes.health import router as health_router

app = FastAPI(
    title="AI Support Assistant Backend",
    description="Production-style backend for AI document Q&A with RAG.",
    version="0.1.0",
)

app.include_router(health_router, prefix="/api")