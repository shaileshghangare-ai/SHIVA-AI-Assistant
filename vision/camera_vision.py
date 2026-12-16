from core.runtime_paths import get_resource_root

import cv2
from pathlib import Path

MODEL_PATH = (
    get_resource_root()
    / "models"
    / "face_detection"
    / "haarcascade_frontalface_default.xml"
)


def start_camera():

    face_model = cv2.CascadeClassifier(str(MODEL_PATH))

    if face_model.empty():
        print("Face Detection Model Error")
        return

    camera = cv2.VideoCapture(0)
    window = "SHIVA AI - Face Detection"

    try:

        if not camera.isOpened():
            print("Camera connection failed.")
            return

        print("SHIVA AI Camera Vision Started")
        print("Face Detection Enabled")
        print("Press Q, ESC or X to close.")

        cv2.namedWindow(window, cv2.WINDOW_NORMAL)

        while True:

            success, frame = camera.read()

            if not success:
                print("Camera read error.")
                break

            gray = cv2.cvtColor(
                frame, cv2.COLOR_BGR2GRAY
            )

            faces = face_model.detectMultiScale(
                gray,
                scaleFactor=1.1,
                minNeighbors=5,
                minSize=(40, 40)
            )

            for (x, y, w, h) in faces:

                cv2.rectangle(
                    frame,
                    (x, y),
                    (x + w, y + h),
                    (0, 255, 0),
                    2
                )

                cv2.putText(
                    frame,
                    "Face Detected",
                    (x, max(20, y - 10)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 255, 0),
                    2
                )

            cv2.putText(
                frame,
                "SHIVA AI - FACE DETECTION",
                (20, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 255),
                2
            )

            cv2.putText(
                frame,
                f"Faces: {len(faces)}",
                (20, 65),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

            cv2.imshow(window, frame)

            key = cv2.waitKey(1) & 0xFF

            if key in (ord("q"), ord("Q"), 27):
                break

            try:
                if cv2.getWindowProperty(
                    window, cv2.WND_PROP_VISIBLE
                ) < 1:
                    break
            except cv2.error:
                break

    except KeyboardInterrupt:
        print("Camera stop requested.")

    finally:
        camera.release()
        cv2.destroyAllWindows()
        print("SHIVA AI Camera Closed")


if __name__ == "__main__":
    start_camera()
