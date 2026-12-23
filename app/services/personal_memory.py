
from typing import Any

from app.core.supabase import get_user_supabase_client


class PersonalMemory:

    @staticmethod
    def save_memory(
        access_token: str,
        user_id: str,
        content: str,
        memory_type: str = "personal",
        importance: int = 3,
        source: str = "conversation"
    ) -> dict[str, Any]:

        client = get_user_supabase_client(access_token)

        response = client.table("memories").insert({
            "user_id": user_id,
            "content": content,
            "memory_type": memory_type,
            "importance": importance,
            "source": source
        }).execute()

        if not response.data:
            raise RuntimeError("Could not save memory.")

        return response.data[0]

    @staticmethod
    def get_memories(
        access_token: str,
        user_id: str,
        limit: int = 20
    ) -> list[dict[str, Any]]:

        client = get_user_supabase_client(access_token)

        response = (
            client.table("memories")
            .select("*")
            .eq("user_id", user_id)
            .order("importance", desc=True)
            .limit(limit)
            .execute()
        )

        return response.data
