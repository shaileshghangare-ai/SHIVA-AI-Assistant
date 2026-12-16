import speech_recognition as sr

recognizer = sr.Recognizer()

try:
    with sr.Microphone() as source:

        print("SHIVA AI: Adjusting microphone...")

        recognizer.adjust_for_ambient_noise(
            source, duration=1
        )

        print("SHIVA AI: Listening... Speak now!")

        audio = recognizer.listen(
            source,
            timeout=10,
            phrase_time_limit=8
        )

    print("SHIVA AI: Recognizing...")

    text = recognizer.recognize_google(
        audio,
        language="hi-IN"
    )

    print("You said:", text)

except sr.WaitTimeoutError:
    print("No voice detected.")

except sr.UnknownValueError:
    print("Could not understand your voice.")

except sr.RequestError as e:
    print("Internet or recognition error:", e)

except Exception as e:
    print("Error:", e)