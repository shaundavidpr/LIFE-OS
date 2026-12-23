from fastapi import FastAPI

from app.core.config import settings
from app.api.routes.system import router as system_router
from app.api.routes.tasks import router as tasks_router

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Central Intelligence Infrastructure for LIFE OS"
)


app.include_router(system_router, prefix="/api/v1")
app.include_router(tasks_router, prefix="/api/v1")

@app.get("/")
async def root():

    return {
        "application": "LIFE OS",
        "message": "Central system initialized.",
        "status": "online"
    }
