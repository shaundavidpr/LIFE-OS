
from app.intelligence.llm import generate_response


class LifeOSOrchestrator:

    def __init__(self):
        self.system_identity = "LIFE OS"

    def process_message(self, message: str) -> dict:
        """
        Processes a user message through the LIFE OS intelligence engine.
        """

        if not message or not message.strip():
            raise ValueError("Message cannot be empty.")

        response = generate_response(message)

        return {
            "system": self.system_identity,
            "response": response,
            "status": "success"
        }


orchestrator = LifeOSOrchestrator()
