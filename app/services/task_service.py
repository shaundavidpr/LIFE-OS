
from typing import Any

from app.core.supabase import get_user_supabase_client


class TaskService:

    @staticmethod
    def create_task(
        access_token: str,
        user_id: str,
        title: str,
        description: str | None = None,
        priority: int = 3
    ) -> dict[str, Any]:

        client = get_user_supabase_client(access_token)

        response = client.table("tasks").insert({
            "user_id": user_id,
            "title": title,
            "description": description,
            "priority": priority
        }).execute()

        return response.data[0]

    @staticmethod
    def get_tasks(
        access_token: str
    ) -> list[dict[str, Any]]:

        client = get_user_supabase_client(access_token)

        response = (
            client.table("tasks")
            .select("*")
            .order("created_at", desc=True)
            .execute()
        )

        return response.data

    @staticmethod
    def update_task_status(
        access_token: str,
        task_id: str,
        status: str
    ) -> dict[str, Any]:

        client = get_user_supabase_client(access_token)

        response = (
            client.table("tasks")
            .update({"status": status})
            .eq("id", task_id)
            .execute()
        )

        if not response.data:
            raise ValueError("Task not found.")

        return response.data[0]

    @staticmethod
    def delete_task(
        access_token: str,
        task_id: str
    ) -> bool:

        client = get_user_supabase_client(access_token)

        response = (
            client.table("tasks")
            .delete()
            .eq("id", task_id)
            .execute()
        )

        return bool(response.data)
