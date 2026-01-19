from backend.core.memory import get_recent_commands
from backend.core.llm import chat
import json

SYSTEM_PROMPT = """
You are a predictive engine for a personal AI. 
Analyze the user's recent command history and predict the NEXT likely action they might want to take.
Return a JSON object:
{
    "prediction": "Description of the predicted action",
    "confidence": 0.0 to 1.0,
    "suggested_command": "The command string the user would say"
}
If no clear pattern or confidence is low, return null for prediction.
"""

def predict_next_action():
    history = get_recent_commands(limit=5)
    if len(history) < 2:
        return None
        
    history_text = "\n".join([f"- {h['command']}" for h in history])
    
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"Recent history:\n{history_text}"}
    ]
    
    try:
        response = chat(messages)
        result = json.loads(response)
        if result.get("confidence", 0) > 0.6:
            return result
    except:
        pass
        
    return None
