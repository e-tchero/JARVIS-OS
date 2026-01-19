from voice_listener import listen_for_wake_word, listen_command
from brain_core.planner import plan
from actions.controller import execute
from security_core.permissions import require_permission
from memory.memory import save

print("🖤 Jarvis online.")

while True:
    if listen_for_wake_word():
        command = listen_command()
        if not command:
            continue

        plan_data = plan(command)

        if require_permission(plan_data):
            for action in plan_data.get("actions", []):
                execute(action)

        save({"command": command, "plan": plan_data})
