
import speech_recognition as sr

import socket

def recognize_google_ipv4(recognizer, *args, **kwargs):
    original = socket.getaddrinfo

    def ipv4_google(host, port, *a, **kw):
        if host == "www.google.com":
            results = original(host, port, *a, **kw)
            return [r for r in results if r[0] == socket.AF_INET]
        return original(host, port, *a, **kw)

    recognizer.operation_timeout = 10
    socket.getaddrinfo = ipv4_google

    try:
        return recognizer.recognize_google(*args, **kwargs)
    finally:
        socket.getaddrinfo = original


import edge_tts
import asyncio
import subprocess
import tempfile
import os


def listen(language="hi-IN"):

    recognizer = sr.Recognizer()

    try:
        with sr.Microphone(device_index=9) as source:

            print("SHIVA AI: Adjusting microphone...")

            recognizer.adjust_for_ambient_noise(
                source, duration=2
            )

            print("SHIVA AI: Listening...")

            audio = recognizer.listen(
                source,
              timeout=30,
                phrase_time_limit=15
            )

        text = recognize_google_ipv4(recognizer, 
            audio,
            language=language
        )

        return text

    except sr.WaitTimeoutError:
        print("No voice detected.")
        return ""

    except sr.UnknownValueError:
        print("Voice not understood.")
        return ""

    except Exception as e:
        print("Error:", e)
        return ""


async def generate_voice(text, filename):

    voice = "hi-IN-MadhurNeural"

    communicate = edge_tts.Communicate(
        text=text,
        voice=voice,
        rate="+0%"
    )

    await communicate.save(filename)


def speak(text):

    if not text.strip():
        return

    fd, filename = tempfile.mkstemp(suffix=".mp3")
    os.close(fd)

    try:
        asyncio.run(generate_voice(text, filename))

        subprocess.run(
            [
                "ffplay",
                "-nodisp",
                "-autoexit",
                "-loglevel",
                "error",
                filename
            ],
            check=True
        )

    except Exception as e:
        print("Voice Error:", e)

    finally:
        if os.path.exists(filename):
            os.remove(filename)

# Fast Offline Voice System

import pyttsx3

FAST_VOICE = True

online_speak = speak


def speak(text):

    if not text.strip():
        return

    # Keep natural online voice for Hindi text

    is_hindi = any(
        "\u0900" <= char <= "\u097f"
        for char in text
    )

    if not FAST_VOICE or is_hindi:
        online_speak(text)
        return

    engine = None

    try:

        engine = pyttsx3.init()
        engine.setProperty("rate", 185)
        engine.setProperty("volume", 1.0)

        engine.say(text)
        engine.runAndWait()

    except Exception as e:

        print("Offline Voice Error:", e)
        print("Response is available in chat.")

    finally:

        if engine is not None:
            engine.stop()




# Smart Microphone V2

def listen(language="hi-IN", timeout=30, on_ready=None):

    recognizer = sr.Recognizer()

    recognizer.dynamic_energy_threshold = True
    recognizer.pause_threshold = 1.3
    recognizer.phrase_threshold = 0.3
    recognizer.non_speaking_duration = 0.8

    try:

        with sr.Microphone(device_index=9) as source:

            print("SHIVA AI: Preparing microphone...")

            recognizer.adjust_for_ambient_noise(
                source, duration=0.8
            )

            print("SHIVA AI: Speak now.")

            if on_ready is not None:
                on_ready()

            audio = recognizer.listen(
                source,
                timeout=timeout,
                phrase_time_limit=20
            )

        text = recognize_google_ipv4(recognizer, 
            audio,
            language=language
        )

        print("Recognized:", text)

        return text

    except sr.WaitTimeoutError:
        print("Listening timeout.")
        return ""

    except sr.UnknownValueError:
        print("Voice not understood.")
        return ""

    except Exception as e:
        print("Microphone Error:", e)
        return ""


