
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

from app.core.security import get_current_user
from app.services.personal_memory import PersonalMemory


router = APIRouter(prefix="/memories", tags=["Personal Memory"])


class MemoryCreate(BaseModel):
    content: str = Field(min_length=1, max_length=5000)
    memory_type: str = Field(default="personal", max_length=50)
    importance: int = Field(default=3, ge=1, le=5)


@router.post("/")
def create_memory(
    request: MemoryCreate,
    current_user: dict = Depends(get_current_user)
):
    try:
        memory = PersonalMemory.save_memory(
            access_token=current_user["access_token"],
            user_id=current_user["id"],
            content=request.content,
            memory_type=request.memory_type,
            importance=request.importance
        )

        return {
            "status": "success",
            "memory": memory
        }

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Could not save memory."
        )


@router.get("/")
def list_memories(
    current_user: dict = Depends(get_current_user)
):
    try:
        memories = PersonalMemory.get_memories(
            access_token=current_user["access_token"],
            user_id=current_user["id"]
        )

        return {
            "status": "success",
            "memories": memories
        }

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Could not retrieve memories."
        )
