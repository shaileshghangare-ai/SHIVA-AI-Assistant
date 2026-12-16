from core.runtime_paths import get_resource_root

import pyaudio
import json
from pathlib import Path
from vosk import Model, KaldiRecognizer, SetLogLevel

SetLogLevel(-1)

MODEL_PATH = (
    get_resource_root()
    / "models"
    / "vosk-model-small-en-us-0.15"
)

model = None


def detect_wake_word():

    global model

    if model is None:
        model = Model(str(MODEL_PATH))

    recognizer = KaldiRecognizer(
        model,
        16000,
        '["hey shiva", "hey sheva", "[unk]"]'
    )

    audio = pyaudio.PyAudio()
    stream = None

    try:

        stream = audio.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=16000,
            input=True,
            input_device_index=1,
            frames_per_buffer=4000
        )

        print("SHIVA AI Wake Word Engine Ready")
        print("Mode: Offline")
        print("Say: Hey Shiva")
        print("Press Ctrl+C to stop")

        while True:

            data = stream.read(
                4000,
                exception_on_overflow=False
            )

            if recognizer.AcceptWaveform(data):

                result = json.loads(recognizer.Result())

                text = result.get("text", "").strip()

                if text:
                    print("Heard:", text)

                clean_text = " ".join(
                    text.replace("[unk]", " ").split()
                )

                if clean_text in ("hey shiva", "hey sheva"):

                    print("Wake Word Detected!")
                    print("SHIVA AI: Yes Shailesh!")

                    return True

    except KeyboardInterrupt:

        print("\nWake Word Engine Stopped")
        return False

    except Exception as e:

        print("Error:", e)
        return False

    finally:

        if stream is not None:
            stream.stop_stream()
            stream.close()

        audio.terminate()


if __name__ == "__main__":
    detect_wake_word()
