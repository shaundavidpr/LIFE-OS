
from fastapi import FastAPI

from app.core.config import settings
from app.api.routes.system import router as system_router
from app.api.routes.tasks import router as tasks_router
from app.api.routes.auth import router as auth_router
from app.api.routes.ai import router as ai_router
from app.api.routes.memories import router as memories_router

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Central Intelligence Infrastructure for LIFE OS"
)


# Register API routes
app.include_router(system_router, prefix="/api/v1")
app.include_router(tasks_router, prefix="/api/v1")
app.include_router(auth_router, prefix="/api/v1")
app.include_router(ai_router, prefix="/api/v1")
app.include_router(memories_router, prefix="/api/v1")


@app.get("/")
async def root():
    return {
        "application": "LIFE OS",
        "message": "Central system initialized.",
        "status": "online"
    }
