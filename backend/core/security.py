import getpass
import hashlib
import json
from pathlib import Path

PIN_FILE = Path("data/pin.json")
DEFAULT_PIN_HASH = hashlib.sha256("1234".encode()).hexdigest() # Default PIN: 1234

def get_stored_pin_hash():
    if not PIN_FILE.exists():
        PIN_FILE.parent.mkdir(parents=True, exist_ok=True)
        PIN_FILE.write_text(json.dumps({"hash": DEFAULT_PIN_HASH}))
        return DEFAULT_PIN_HASH
    try:
        return json.loads(PIN_FILE.read_text()).get("hash", DEFAULT_PIN_HASH)
    except:
        return DEFAULT_PIN_HASH

def verify_pin(input_pin):
    stored_hash = get_stored_pin_hash()
    if hashlib.sha256(input_pin.encode()).hexdigest() == stored_hash:
        return True
    return False
