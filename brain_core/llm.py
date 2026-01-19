import requests
import json

OLLAMA_URL = "http://127.0.0.1:11434/api/chat"
# Using a capable model for planning. 
# The user mentioned 'phi', 'llama3', etc. Let's default to a small but capable one or 'llama3' if available.
# Ideally we should check what's available, but 'phi' was in the original code.
MODEL = "llama3.2" 

def chat(messages: list) -> str:
    """
    Send a chat request to Ollama.
    messages: list of dicts with 'role' and 'content'
    """
    payload = {
        "model": MODEL,
        "messages": messages,
        "stream": False,
        "format": "json" # Force JSON output mode if supported by the model/version
    }

    try:
        r = requests.post(OLLAMA_URL, json=payload, timeout=60)
        if r.status_code == 404:
             # Fallback to generate if chat not found (unlikely for ollama) or model not found
             # If model not found, we might want to try 'phi' or 'mistral'
             print(f"Model {MODEL} not found or API error. Trying 'phi'...")
             payload["model"] = "phi"
             r = requests.post(OLLAMA_URL, json=payload, timeout=60)
             
        r.raise_for_status()
        return r.json()["message"]["content"]
    except Exception as e:
        print(f"LLM Error: {e}")
        return "{}"

def reason(prompt: str) -> str:
    """Legacy wrapper for simple prompts"""
    return chat([{"role": "user", "content": prompt}])
