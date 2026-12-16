
import pyaudio
import numpy as np

from openwakeword.model import Model


def detect_wake_word():

    model = Model(
        wakeword_models=["hey_jarvis"],
        inference_framework="onnx"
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
            frames_per_buffer=1280
        )

        print("SHIVA AI Wake Word Engine Started")
        print("Microphone: Device 1")
        print("Say: Hey Jarvis")
        print("Press Ctrl+C to stop")

        while True:

            data = stream.read(
                1280,
                exception_on_overflow=False
            )

            samples = np.frombuffer(
                data,
                dtype=np.int16
            )

            predictions = model.predict(samples)

            for name, score in predictions.items():

                print(
                    f"\rDetection Score: {score:.3f}",
                    end="",
                    flush=True
                )

                if score >= 0.2:

                    print("\nWake Word Detected!")
                    print("SHIVA AI: Yes Shailesh!")
                    print("Confidence:", round(float(score), 2))

                    return True

    except KeyboardInterrupt:

        print("\nWake Word Engine Stopped")
        return False

    except Exception as e:

        print("\nWake Word Error:", e)
        return False

    finally:

        if stream is not None:
            stream.stop_stream()
            stream.close()

        audio.terminate()


if __name__ == "__main__":

    detect_wake_word()
