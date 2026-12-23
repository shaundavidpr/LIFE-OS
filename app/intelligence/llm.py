
import ollama

from app.core.config import settings


def generate_response(
    user_message: str,
    history: list[dict] | None = None
) -> str:

    messages = [
        {
            "role": "system",
            "content": (
                "You are LIFE OS, a personal AI operating system under development. "
                "Be intelligent, conversational, and concise. "
                "Never claim a feature exists unless implemented. "
                "Never claim to perform actions that have not succeeded. "
                "Use the supplied conversation history to maintain context."
            )
        }
    ]

    if history:
        for item in history:
            if item["role"] in ("user", "assistant"):
                messages.append({
                    "role": item["role"],
                    "content": item["content"]
                })

    messages.append({
        "role": "user",
        "content": user_message
    })

    try:
        response = ollama.chat(
            model="llama3.2:3b",
            messages=messages
        )

        return response["message"]["content"]

    except Exception as error:
        raise RuntimeError(
            f"LIFE OS AI engine error: {error}"
        ) from error
