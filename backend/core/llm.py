import requests
import json

OLLAMA_URL = "http://127.0.0.1:11434/api/chat"
MODEL = "llama3.2" 

def chat(messages: list) -> str:
    """
    Send a chat request to Ollama.
    """
    payload = {
        "model": MODEL,
        "messages": messages,
        "stream": False,
        "format": "json" 
    }

    try:
        r = requests.post(OLLAMA_URL, json=payload, timeout=60)
        
        # Handle 404 Model Not Found or other errors
        if r.status_code == 404:
             print(f"Model {MODEL} not found. Trying 'phi'...")
             payload["model"] = "phi"
             r = requests.post(OLLAMA_URL, json=payload, timeout=60)
             
        r.raise_for_status()
        
        content = r.json()["message"]["content"]
        
        # Ensure content is string and not empty
        if not content:
            print("LLM returned empty content")
            return "{}"
            
        return content

    except requests.exceptions.ConnectionError:
        print("CRITICAL: Cannot connect to Ollama. Is it running?")
        return '{"error": "Ollama not running"}'
        
    except Exception as e:
        print(f"LLM Error: {e}")
        return "{}"
