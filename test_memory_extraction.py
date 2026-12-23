
import ollama

response = ollama.chat(
    model="llama3.2:3b",
    messages=[
        {
            "role": "user",
            "content": (
                "Extract the preference from this sentence: "
                "I prefer Python. "
                "Return JSON with content, memory_type, importance."
            )
        }
    ]
)

print("RAW MODEL RESPONSE:")
print(response["message"]["content"])
