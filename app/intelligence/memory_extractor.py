
import json
import ollama


MEMORY_SCHEMA = {
    "type": "array",
    "items": {
        "type": "object",
        "properties": {
            "content": {"type": "string"},
            "memory_type": {
                "type": "string",
                "enum": [
                    "preference",
                    "goal",
                    "career",
                    "project",
                    "habit"
                ]
            },
            "importance": {
                "type": "integer",
                "minimum": 1,
                "maximum": 5
            }
        },
        "required": [
            "content",
            "memory_type",
            "importance"
        ],
        "additionalProperties": False
    }
}


def extract_memories(message: str) -> list[dict]:

    if not message or not message.strip():
        return []

    response = ollama.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "system",
                "content": (
                    "Extract stable personal facts explicitly stated "
                    "by the user. Do not invent or assume information. "
                    "Classify preferences as preference, ambitions as "
                    "goal, professional interests as career, ongoing "
                    "work as project, and recurring behaviours as habit. "
                    "Assign importance from 1 to 5. "
                    "Return an empty array if no useful facts exist."
                )
            },
            {
                "role": "user",
                "content": message
            }
        ],
        format=MEMORY_SCHEMA
    )

    try:
        result = json.loads(response["message"]["content"])

        if not isinstance(result, list):
            return []

        return [
            item for item in result
            if isinstance(item, dict)
            and isinstance(item.get("content"), str)
            and item.get("memory_type") in {
                "preference", "goal", "career", "project", "habit"
            }
            and isinstance(item.get("importance"), int)
            and not isinstance(item.get("importance"), bool)
            and 1 <= item["importance"] <= 5
        ]

    except (json.JSONDecodeError, TypeError):
        return []
