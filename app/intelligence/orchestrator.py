
from app.intelligence.llm import generate_response
from app.services.memory_service import MemoryService


class LifeOSOrchestrator:

    def __init__(self):
        self.system_identity = "LIFE OS"

    def process_message(
        self,
        message: str,
        user_id: str,
        access_token: str,
        conversation_id: str | None = None
    ) -> dict:

        if not message or not message.strip():
            raise ValueError("Message cannot be empty.")

        # Create a conversation if one does not exist.
        if not conversation_id:
            conversation = MemoryService.create_conversation(
                access_token,
                user_id,
                message[:60]
            )
            conversation_id = conversation["id"]

        # Verify conversation ownership.
        else:
            conversation = MemoryService.get_conversation(
                access_token,
                user_id,
                conversation_id
            )

            if not conversation:
                raise ValueError("Conversation not found.")

        # Retrieve conversation history.
        history = MemoryService.get_messages(
            access_token,
            user_id,
            conversation_id
        )

        # Save the new user message.
        MemoryService.save_message(
            access_token,
            user_id,
            conversation_id,
            "user",
            message
        )

        # Generate response using conversation history.
        response = generate_response(
            message,
            history
        )

        # Save assistant response.
        MemoryService.save_message(
            access_token,
            user_id,
            conversation_id,
            "assistant",
            response
        )

        return {
            "system": self.system_identity,
            "conversation_id": conversation_id,
            "response": response,
            "status": "success"
        }


orchestrator = LifeOSOrchestrator()
