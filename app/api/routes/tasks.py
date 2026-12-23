
from typing import Literal

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

from app.core.security import get_current_user
from app.services.task_service import TaskService

router = APIRouter(prefix="/tasks", tags=["Tasks"])


class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: str | None = None
    priority: int = Field(default=3, ge=1, le=5)


class TaskStatusUpdate(BaseModel):
    status: Literal[
        "pending",
        "in_progress",
        "completed",
        "cancelled"
    ]


@router.post("/")
async def create_task(
    task: TaskCreate,
    current_user: dict = Depends(get_current_user)
):
    try:
        return TaskService.create_task(
            access_token=current_user["access_token"],
            user_id=current_user["id"],
            title=task.title,
            description=task.description,
            priority=task.priority
        )
    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Unable to create task."
        )


@router.get("/")
async def get_tasks(
    current_user: dict = Depends(get_current_user)
):
    try:
        return TaskService.get_tasks(
            access_token=current_user["access_token"]
        )
    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Unable to retrieve tasks."
        )


@router.patch("/{task_id}")
async def update_task(
    task_id: str,
    update: TaskStatusUpdate,
    current_user: dict = Depends(get_current_user)
):
    try:
        return TaskService.update_task_status(
            access_token=current_user["access_token"],
            task_id=task_id,
            status=update.status
        )
    except ValueError:
        raise HTTPException(
            status_code=404,
            detail="Task not found."
        )
    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Unable to update task."
        )


@router.delete("/{task_id}")
async def delete_task(
    task_id: str,
    current_user: dict = Depends(get_current_user)
):
    try:
        deleted = TaskService.delete_task(
            access_token=current_user["access_token"],
            task_id=task_id
        )

        if not deleted:
            raise HTTPException(
                status_code=404,
                detail="Task not found."
            )

        return {"message": "Task deleted successfully."}

    except HTTPException:
        raise
    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Unable to delete task."
        )
