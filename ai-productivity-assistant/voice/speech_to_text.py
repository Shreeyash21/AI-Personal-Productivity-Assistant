import speech_recognition as sr

def listen_command():
    recognizer = sr.Recognizer()
    
    try:
        with sr.Microphone() as source:
            print("Listening...")
            audio = recognizer.listen(source, phrase_time_limit=5)

        text = recognizer.recognize_google(audio)
        print("You said:", text)
        return text.lower()

    except:
        print("Could not understand audio.")
        return ""
