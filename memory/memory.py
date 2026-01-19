import json
from pathlib import Path

MEMORY_FILE = Path("memory/memory.json")

def save(entry):
    MEMORY_FILE.parent.mkdir(exist_ok=True)
    data = []
    if MEMORY_FILE.exists():
        data = json.loads(MEMORY_FILE.read_text())
    data.append(entry)
    MEMORY_FILE.write_text(json.dumps(data, indent=2))
