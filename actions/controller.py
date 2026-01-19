import os
import subprocess
import pyttsx3
import threading
from vision import analyze_screen
from memory.memory import save as save_memory

engine = pyttsx3.init()

def speak_async(text):
    def _speak():
        try:
            # Re-init engine in thread if needed or use lock
            # pyttsx3 is not thread safe by default, so we might need a queue
            # For simplicity, we'll try running it. If it crashes, we might need a dedicated speaker process.
            # Actually, simpler to just run it blocking for now to avoid complexity, or use a separate script.
            local_engine = pyttsx3.init()
            local_engine.say(text)
            local_engine.runAndWait()
        except:
            pass
    threading.Thread(target=_speak).start()

def execute(action):
    t = action["type"]
    params = action.get("params", {})
    
    # Support legacy action format (flattened)
    if "params" not in action:
        # try to guess params from keys excluding 'type'
        params = {k: v for k, v in action.items() if k != "type"}

    print(f"⚙️ Executing: {t} with {params}")

    if t == "open_folder":
        path = params.get("path")
        if path:
            os.startfile(path)

    elif t == "open_app":
        app_name = params.get("name")
        if app_name:
            # Simple heuristic for windows
            subprocess.Popen(f"start {app_name}", shell=True)

    elif t == "system_command":
        cmd = params.get("command")
        if cmd:
            subprocess.Popen(cmd, shell=True)

    elif t == "sleep":
        os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")

    elif t == "restart":
        os.system("shutdown /r /t 0")

    elif t == "speak":
        text = params.get("text")
        if text:
            # engine.say(text)
            # engine.runAndWait()
            speak_async(text)

    elif t == "screen_scan":
        result = analyze_screen()
        print(f"👀 Vision Result: {result}")
        speak_async(f"I see: {result[:100]}")
        
    elif t == "remember":
        key = params.get("key")
        value = params.get("value")
        if key and value:
            save_memory({"type": "preference", "key": key, "value": value})
            speak_async(f"I'll remember that.")

    else:
        print(f"Unknown action: {t}")
