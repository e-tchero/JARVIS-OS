import requests
import json

OLLAMA_URL = "http://127.0.0.1:11434/api/chat"
MODEL = "phi:latest"

def think(user_input):
    payload = {
        "model": MODEL,
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are an OS control AI.\n"
                    "Think step-by-step.\n"
                    "Return JSON only:\n"
                    "{ action, steps, requires_permission }"
                )
            },
            {"role": "user", "content": user_input}
        ],
        "stream": False
    }

    r = requests.post(OLLAMA_URL, json=payload)
    content = r.json()["message"]["content"]

    return json.loads(content)
