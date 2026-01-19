import os
import subprocess
import pyttsx3
import threading
from backend.services.vision import analyze_screen
from backend.services.web import search_web
from backend.core.memory import save_command

def speak_async(text):
    def _speak():
        try:
            local_engine = pyttsx3.init()
            local_engine.say(text)
            local_engine.runAndWait()
        except Exception as e:
            print(f"TTS Error: {e}")
    threading.Thread(target=_speak).start()

def execute(action):
    t = action["type"]
    params = action.get("params", {})
    
    if "params" not in action:
        params = {k: v for k, v in action.items() if k != "type"}

    print(f"⚙️ Executing: {t} with {params}")

    if t == "open_folder":
        path = params.get("path")
        if path:
            os.startfile(path)

    elif t == "open_app":
        app_name = params.get("name")
        if app_name:
            subprocess.Popen(f"start {app_name}", shell=True)

    elif t == "system_command":
        cmd = params.get("command")
        if cmd:
            subprocess.Popen(cmd, shell=True)

    elif t == "speak":
        text = params.get("text")
        if text:
            speak_async(text)

    elif t == "screen_scan":
        result = analyze_screen()
        print(f"👀 Vision Result: {result}")
        speak_async(f"I see: {result[:100]}")
        return result
    
    elif t == "search_web":
        query = params.get("query")
        if query:
            print(f"🌍 Searching for: {query}")
            result = search_web(query)
            print(f"📄 Result: {result[:200]}...")
            # We should probably speak the summary or at least confirm
            speak_async(f"I found some results for {query}.")
            return result
        
    elif t == "remember":
        pass

    else:
        print(f"Unknown action: {t}")
