from fastapi import APIRouter
from app.core.config import settings

router = APIRouter(prefix="/system", tags=["System"])


@router.get("/status")
async def system_status():

    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "operational"
    }


@router.get("/health")
async def health_check():

    return {
        "status": "healthy",
        "service": "life-os-api"
    }