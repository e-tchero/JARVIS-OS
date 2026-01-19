from backend.core.llm import chat
from backend.core.connectivity import check_internet
import json
import re

SYSTEM_PROMPT = """
You are Jarvis, an autonomous planning intelligence.
Your goal is to convert user commands into executable system actions.

Current Network Status: {status}

Available Actions:
- open_folder(path): Open a file explorer window.
- open_app(name): Launch an application.
- speak(text): Say something to the user.
- system_command(command): Run a shell command.
- search_web(query): Search the internet. {search_note}
- remember(key, value): Save information to memory.
- screen_scan(): Analyze the current screen content.

Return ONLY valid JSON in this format (no markdown code blocks, just raw JSON):
{
  "intent": "short description",
  "needs_permission": boolean,
  "actions": [
    {"type": "action_name", "params": { ... }}
  ]
}
"""

def clean_json(text):
    # Remove markdown code blocks if present
    text = re.sub(r'```json\s*', '', text)
    text = re.sub(r'```\s*', '', text)
    return text.strip()

def plan(user_input: str) -> dict:
    is_online = check_internet()
    status_text = "ONLINE" if is_online else "OFFLINE"
    search_note = "(AVAILABLE)" if is_online else "(UNAVAILABLE - Do not use)"

    formatted_prompt = SYSTEM_PROMPT.format(status=status_text, search_note=search_note)

    messages = [
        {"role": "system", "content": formatted_prompt},
        {"role": "user", "content": user_input}
    ]
    
    response_content = chat(messages)
    
    # Check for connection error
    if '{"error": "Ollama not running"}' in response_content:
         return {
            "intent": "error",
            "needs_permission": False,
            "actions": [
                {"type": "speak", "params": {"text": "I cannot connect to my brain. Please check if Ollama is running."}}
            ]
        }

    try:
        cleaned_content = clean_json(response_content)
        return json.loads(cleaned_content)
    except json.JSONDecodeError:
        print("Failed to parse LLM response:", response_content)
        # Simple heuristic fallback if JSON fails but user just said "hello"
        if "hello" in user_input.lower() or "hi" in user_input.lower():
             return {
                "intent": "greeting",
                "needs_permission": False,
                "actions": [
                    {"type": "speak", "params": {"text": "Hello sir, systems are online."}}
                ]
            }
            
        return {
            "intent": "error",
            "needs_permission": False,
            "actions": [
                {"type": "speak", "params": {"text": "I'm sorry, I couldn't process that command. The neural link is unstable."}}
            ]
        }
