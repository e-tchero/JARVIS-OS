import sys
from brain_core.planner import plan
from actions.controller import execute
from security_core.permissions import require_permission

def mock_loop():
    print("🤖 AI Assistant Test Console")
    print("Type 'exit' to quit.")
    
    while True:
        command = input("\nUser Command > ")
        if command.lower() == "exit":
            break
            
        print("🧠 Planning...")
        plan_data = plan(command)
        print(f"📋 Plan: {plan_data}")
        
        if require_permission(plan_data):
            print("⚡ Executing...")
            for action in plan_data.get("actions", []):
                execute(action)
        else:
            print("🚫 Action denied.")

if __name__ == "__main__":
    mock_loop()
