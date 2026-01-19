import requests
import time

API_URL = "http://127.0.0.1:8000/api/command"

def test_command(text):
    print(f"\nTesting: '{text}'")
    try:
        res = requests.post(API_URL, json={"text": text})
        print(f"Status: {res.status_code}")
        if res.status_code == 200:
            data = res.json()
            print(f"Response: {data['status']}")
            print(f"Plan Intent: {data['plan']['intent']}")
            if data.get('prediction'):
                print(f"🔮 Prediction: {data['prediction']['prediction']}")
        else:
            print("Error:", res.text)
    except Exception as e:
        print("Failed to connect:", e)

if __name__ == "__main__":
    print("Wait for server to start...")
    # Simple manual test script
    test_command("Say hello world")
    test_command("Open notepad")
