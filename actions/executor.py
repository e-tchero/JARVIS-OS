import os
import time
import subprocess

def execute(step):
    action = step.get("action")
    target = step.get("target")

    if action == "open_folder":
        os.startfile(target)

    elif action == "sleep_pc":
        os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")

    elif action == "restart_pc":
        os.system("shutdown /r /t 1")

    elif action == "wait":
        time.sleep(int(target))
