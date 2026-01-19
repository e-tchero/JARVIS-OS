import speech_recognition as sr

recognizer = sr.Recognizer()
mic = sr.Microphone()

WAKE_WORD = "jarvis"

def listen_for_wake_word():
    with mic as source:
        recognizer.adjust_for_ambient_noise(source)
        print("🎤 Listening for wake word...")
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio).lower() # type: ignore
        print("🗣️ Heard:", text)
        return WAKE_WORD in text
    except:
        return False


def listen_command():
    with mic as source:
        print("🎤 Listening for command...")
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio) # type: ignore
        print("🗣️ Command:", text)
        return text
    except:
        return ""
