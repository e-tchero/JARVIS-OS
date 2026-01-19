from brain_core.llm import chat
import json

SYSTEM_PROMPT = """
You are Jarvis, an autonomous planning intelligence.
Your goal is to convert user commands into executable system actions.

Available Actions:
- open_folder(path): Open a file explorer window.
- open_app(name): Launch an application.
- speak(text): Say something to the user.
- system_command(command): Run a shell command.
- search_web(query): Search the internet (if enabled).
- remember(key, value): Save information to memory.
- screen_scan(): Analyze the current screen content.

Return ONLY valid JSON in this format:
{
  "intent": "short description",
  "needs_permission": boolean,
  "actions": [
    {"type": "action_name", "params": { ... }}
  ]
}

Example:
User: "Open my downloads and say hello"
JSON:
{
  "intent": "open downloads and greet",
  "needs_permission": false,
  "actions": [
    {"type": "open_folder", "params": {"path": "C:/Users/Downloads"}},
    {"type": "speak", "params": {"text": "Hello sir, opening downloads."}}
  ]
}
"""

def plan(user_input: str) -> dict:
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_input}
    ]
    
    response_content = chat(messages)
    
    try:
        return json.loads(response_content)
    except json.JSONDecodeError:
        print("Failed to parse LLM response:", response_content)
        # Fallback
        return {
            "intent": "error",
            "needs_permission": False,
            "actions": [
                {"type": "speak", "params": {"text": "I'm sorry, I couldn't process that command."}}
            ]
        }
