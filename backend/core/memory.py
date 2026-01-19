import json
from pathlib import Path
from datetime import datetime

MEMORY_FILE = Path("data/history.json")

def save_command(command, plan):
    if not MEMORY_FILE.parent.exists():
        MEMORY_FILE.parent.mkdir(parents=True, exist_ok=True)
        
    data = []
    if MEMORY_FILE.exists():
        try:
            data = json.loads(MEMORY_FILE.read_text())
        except:
            data = []
            
    entry = {
        "timestamp": datetime.now().isoformat(),
        "command": command,
        "plan": plan
    }
    data.append(entry)
    MEMORY_FILE.write_text(json.dumps(data, indent=2))

def get_recent_commands(limit=10):
    if not MEMORY_FILE.exists():
        return []
    try:
        data = json.loads(MEMORY_FILE.read_text())
        return data[-limit:]
    except:
        return []
