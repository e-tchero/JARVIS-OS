import getpass
import hashlib
import json
from pathlib import Path

# Simple hashed PIN storage (in a real app, use secure storage)
PIN_FILE = Path("data/pin.json")
DEFAULT_PIN_HASH = hashlib.sha256("1234".encode()).hexdigest() # Default PIN: 1234

def get_stored_pin_hash():
    if not PIN_FILE.exists():
        PIN_FILE.parent.mkdir(exist_ok=True)
        # Save default
        PIN_FILE.write_text(json.dumps({"hash": DEFAULT_PIN_HASH}))
        return DEFAULT_PIN_HASH
    try:
        return json.loads(PIN_FILE.read_text()).get("hash", DEFAULT_PIN_HASH)
    except:
        return DEFAULT_PIN_HASH

def verify_pin():
    stored_hash = get_stored_pin_hash()
    attempts = 0
    while attempts < 3:
        pin = input("🔒 Enter Security PIN: ")
        if hashlib.sha256(pin.encode()).hexdigest() == stored_hash:
            return True
        print("❌ Incorrect PIN.")
        attempts += 1
    return False

def require_permission(plan: dict) -> bool:
    if not plan.get("needs_permission"):
        return True
    
    print("⚠️  Security Alert: High Privilege Action Requested")
    print(f"Action Intent: {plan.get('intent', 'Unknown')}")
    
    # For critical actions, require PIN
    # This is a simplification. In reality, we'd check the action types.
    # If the LLM says "needs_permission": true, we ask.
    
    confirm = input("Allow this action? (yes/no): ").lower()
    if confirm == "yes":
        # Double check with PIN for critical stuff if needed, 
        # but for now simple confirmation is "permission"
        # Let's enforce PIN for 'system_command' actions
        is_critical = any(a['type'] == 'system_command' for a in plan.get('actions', []))
        
        if is_critical:
            print("🛑 Critical Action detected. Authentication required.")
            return verify_pin()
        
        return True
    
    return False
