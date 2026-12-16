
import time

from voice.vosk_wake_word import detect_wake_word
from voice.voice_assistant import listen, speak
from core.ai_brain import ask_shiva


def start_assistant():

    print("SHIVA AI Continuous Assistant Started")
    print("Say Hey Shiva to activate")
    print("Press Ctrl+C to stop")

    try:

        while True:

            if not detect_wake_word():
                break

            speak("Yes Shailesh. How can I help you?")

            question = listen("en-IN")

            if not question:

                print("No command detected.")
                speak("Please try again.")
                continue

            print("You:", question)

            if question.lower().strip(" .!?") in (
                "stop assistant",
                "exit",
                "goodbye",
                "stop shiva"
            ):

                speak("Goodbye Shailesh.")
                break

            answer = ask_shiva(question)

            print("SHIVA AI:", answer)

            speak(answer)

            time.sleep(1)

            print("\nWaiting for Hey Shiva...")


    except KeyboardInterrupt:

        print("\nSHIVA AI Stopped")

    finally:

        print("SHIVA AI Assistant Closed")


if __name__ == "__main__":

    start_assistant()
