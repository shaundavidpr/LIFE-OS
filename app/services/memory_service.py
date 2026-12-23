
from typing import Any

from app.core.supabase import get_user_supabase_client


class MemoryService:

    @staticmethod
    def create_conversation(
        access_token: str,
        user_id: str,
        title: str = "New conversation"
    ) -> dict[str, Any]:

        client = get_user_supabase_client(access_token)

        response = client.table("conversations").insert({
            "user_id": user_id,
            "title": title
        }).execute()

        if not response.data:
            raise RuntimeError("Could not create conversation.")

        return response.data[0]

    @staticmethod
    def get_conversation(
        access_token: str,
        user_id: str,
        conversation_id: str
    ) -> dict[str, Any] | None:

        client = get_user_supabase_client(access_token)

        response = (
            client.table("conversations")
            .select("*")
            .eq("id", conversation_id)
            .eq("user_id", user_id)
            .maybe_single()
            .execute()
        )

        return response.data

    @staticmethod
    def save_message(
        access_token: str,
        user_id: str,
        conversation_id: str,
        role: str,
        content: str
    ) -> dict[str, Any]:

        client = get_user_supabase_client(access_token)

        response = client.table("messages").insert({
            "conversation_id": conversation_id,
            "user_id": user_id,
            "role": role,
            "content": content
        }).execute()

        if not response.data:
            raise RuntimeError("Could not save message.")

        return response.data[0]

    @staticmethod
    def get_messages(
        access_token: str,
        user_id: str,
        conversation_id: str,
        limit: int = 20
    ) -> list[dict[str, Any]]:

        client = get_user_supabase_client(access_token)

        response = (
            client.table("messages")
            .select("role, content, created_at")
            .eq("conversation_id", conversation_id)
            .eq("user_id", user_id)
            .order("created_at", desc=True)
            .limit(limit)
            .execute()
        )

        return list(reversed(response.data))
