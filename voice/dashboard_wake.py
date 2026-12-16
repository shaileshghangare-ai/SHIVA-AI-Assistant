from core.runtime_paths import get_resource_root
import json
from pathlib import Path
import pyaudio
from vosk import Model, KaldiRecognizer, SetLogLevel

SetLogLevel(-1)
MODEL_PATH = get_resource_root() / 'models' / 'vosk-model-small-en-us-0.15'
_model = None


def wait_for_wake(cancelled):
    global _model
    if _model is None:
        _model = Model(str(MODEL_PATH))
    if cancelled():
        return False
    recognizer = KaldiRecognizer(_model, 16000, '["hey shiva", "hey sheva", "[unk]"]')
    audio = pyaudio.PyAudio()
    stream = None
    try:
        stream = audio.open(format=pyaudio.paInt16, channels=1, rate=16000,
                            input=True, input_device_index=1, frames_per_buffer=4000)
        while not cancelled():
            data = stream.read(4000, exception_on_overflow=False)
            if recognizer.AcceptWaveform(data):
                text = json.loads(recognizer.Result()).get('text', '')
                clean = ' '.join(text.replace('[unk]', ' ').split())
                if clean in ('hey shiva', 'hey sheva') and not cancelled():
                    return True
        return False
    finally:
        try:
            if stream is not None:
                stream.close()
        finally:
            audio.terminate()
