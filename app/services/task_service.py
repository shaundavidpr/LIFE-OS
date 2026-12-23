
from typing import Any

from app.core.supabase import supabase


class TaskService:

    @staticmethod
    def create_task(
        user_id: str,
        title: str,
        description: str | None = None,
        priority: int = 3
    ) -> dict[str, Any]:

        task_data = {
            "user_id": user_id,
            "title": title,
            "description": description,
            "priority": priority
        }

        response = (
            supabase
            .table("tasks")
            .insert(task_data)
            .execute()
        )

        return response.data[0]

    @staticmethod
    def get_tasks(user_id: str) -> list[dict[str, Any]]:

        response = (
            supabase
            .table("tasks")
            .select("*")
            .eq("user_id", user_id)
            .order("created_at", desc=True)
            .execute()
        )

        return response.data

    @staticmethod
    def update_task_status(
        task_id: str,
        user_id: str,
        status: str
    ) -> dict[str, Any]:

        response = (
            supabase
            .table("tasks")
            .update({"status": status})
            .eq("id", task_id)
            .eq("user_id", user_id)
            .execute()
        )

        if not response.data:
            raise ValueError("Task not found.")

        return response.data[0]

    @staticmethod
    def delete_task(task_id: str, user_id: str) -> bool:

        response = (
            supabase
            .table("tasks")
            .delete()
            .eq("id", task_id)
            .eq("user_id", user_id)
            .execute()
        )

        return bool(response.data)
