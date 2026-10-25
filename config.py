import os

OLLAMA_MODEL = os.environ.get("OLLAMA_MODEL", "phi:latest")
TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN", "")
MEMORY_FILE = os.environ.get("MEMORY_FILE", "memory.json")
