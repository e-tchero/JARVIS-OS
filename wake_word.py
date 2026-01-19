# pyright: reportGeneralTypeIssues=false
import speech_recognition as sr

WAKE_WORD = "jarvis"

def wait_for_wake():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🟢 Listening for wake word...")
        while True:
            audio = r.listen(source)
            try:
                text = r.recognize_google(audio).lower() # pyright: ignore[reportAttributeAccessIssue]
                if WAKE_WORD in text:
                    print("🧠 Jarvis online")
                    return
            except:
                pass
