
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Literal

from app.services.task_service import TaskService

router = APIRouter(prefix="/tasks", tags=["Tasks"])


class TaskCreate(BaseModel):
    user_id: str
    title: str = Field(min_length=1, max_length=200)
    description: str | None = None
    priority: int = Field(default=3, ge=1, le=5)


class TaskStatusUpdate(BaseModel):
    user_id: str
    status: Literal["pending", "in_progress", "completed", "cancelled"]


@router.post("/")
async def create_task(task: TaskCreate):
    try:
        return TaskService.create_task(
            user_id=task.user_id,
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
async def get_tasks(user_id: str):
    try:
        return TaskService.get_tasks(user_id)
    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Unable to retrieve tasks."
        )


@router.patch("/{task_id}")
async def update_task(task_id: str, update: TaskStatusUpdate):
    try:
        return TaskService.update_task_status(
            task_id=task_id,
            user_id=update.user_id,
            status=update.status
        )
    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error))
    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Unable to update task."
        )


@router.delete("/{task_id}")
async def delete_task(task_id: str, user_id: str):
    try:
        deleted = TaskService.delete_task(task_id, user_id)

        if not deleted:
            raise HTTPException(status_code=404, detail="Task not found.")

        return {"message": "Task deleted successfully."}
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Unable to delete task."
        )
