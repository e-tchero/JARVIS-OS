import pytesseract
from PIL import ImageGrab
import requests
import base64
from io import BytesIO

# Use a vision-capable model if available
VISION_MODEL = "llava" 
OLLAMA_URL = "http://127.0.0.1:11434/api/generate"

def capture_screen():
    return ImageGrab.grab()

def analyze_screen(prompt="What is on the screen?"):
    img = capture_screen()
    
    # Try Ollama Vision
    try:
        buffered = BytesIO()
        img.save(buffered, format="PNG")
        img_str = base64.b64encode(buffered.getvalue()).decode("utf-8")
        
        payload = {
            "model": VISION_MODEL,
            "prompt": prompt,
            "images": [img_str],
            "stream": False
        }
        
        r = requests.post(OLLAMA_URL, json=payload, timeout=60)
        if r.status_code == 200:
            return r.json()["response"]
            
    except Exception as e:
        print(f"Vision LLM failed: {e}")

    # Fallback to OCR
    try:
        text = pytesseract.image_to_string(img)
        if text.strip():
            return f"Screen contains text: {text[:500]}..."
        return "Screen captured but no text detected."
    except Exception as e:
        return f"Vision failed: {e}"
