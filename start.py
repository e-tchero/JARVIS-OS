import uvicorn
import webbrowser
import os
import sys

# Ensure root is in path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

if __name__ == "__main__":
    print("🚀 Launching Jarvis OS...")
    print("👉 Open http://127.0.0.1:8000 in your browser if it doesn't open automatically.")
    webbrowser.open("http://127.0.0.1:8000")
    uvicorn.run("backend.app:app", host="127.0.0.1", port=8000, reload=True)
