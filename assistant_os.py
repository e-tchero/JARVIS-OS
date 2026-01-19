from wake_word import wait_for_wake, listen_command
from ai_core import think
from permissions import confirm
from memory import save_memory
import system_control as sys

while True:
    wait_for_wake()

    command = listen_command()
    print("🗣️ Command:", command)

    decision = think(command)
    save_memory({"input": command, "decision": decision})

    for step in decision["steps"]:
        if not confirm(step):
            print("❌ Cancelled")
            break

        if step == "shutdown":
            sys.shutdown()
        elif step == "restart":
            sys.restart()
        elif step == "sleep":
            sys.sleep()
