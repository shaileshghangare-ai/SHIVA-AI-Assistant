from core.runtime_paths import get_resource_root

import cv2
import pytesseract
from pathlib import Path
from collections import Counter
from image_analyzer import analyze_image
from camera_ocr import preprocess_image

MODEL_DIR = (
    get_resource_root()
    / "models"
    / "object_detection"
)


def start_combined_vision():

    classes = (
        MODEL_DIR / "coco.names"
    ).read_text(encoding="utf-8").splitlines()

    net = cv2.dnn.readNetFromDarknet(
        str(MODEL_DIR / "yolov4-tiny.cfg"),
        str(MODEL_DIR / "yolov4-tiny.weights")
    )

    net.setPreferableBackend(
        cv2.dnn.DNN_BACKEND_OPENCV
    )

    net.setPreferableTarget(
        cv2.dnn.DNN_TARGET_CPU
    )

    model = cv2.dnn_DetectionModel(net)

    model.setInputParams(
        size=(320, 320),
        scale=1 / 255.0,
        swapRB=True
    )

    camera = cv2.VideoCapture(0)

    camera.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    window = "SHIVA AI - Combined Vision"

    captured_frame = None

    try:

        if not camera.isOpened():
            print("Camera connection failed.")
            return

        print("SHIVA AI Combined Vision Started")
        print("Press A to analyze objects and text.")
        print("Press ESC, Q or X to close.")

        cv2.namedWindow(window, cv2.WINDOW_NORMAL)

        while True:

            success, frame = camera.read()

            if not success:
                break

            preview = frame.copy()

            cv2.putText(
                preview,
                "SHIVA AI - A: Analyze | ESC: Exit",
                (15, 35),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 255),
                2
            )

            cv2.imshow(window, preview)

            key = cv2.waitKey(1) & 0xFF

            if key in (ord("a"), ord("A")):
                captured_frame = frame.copy()
                break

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
        print("Vision Stopped")

    finally:
        camera.release()
        cv2.destroyAllWindows()
        print("SHIVA AI Camera Closed")

    if captured_frame is None:
        return

    print("\nDetecting objects...")

    ids, scores, boxes = model.detect(
        captured_frame,
        confThreshold=0.5,
        nmsThreshold=0.4
    )

    counts = Counter(
        classes[int(i)] for i in ids
    )

    objects = [
        f"{count} {name}"
        for name, count in counts.items()
    ]

    print("Detected Objects:", objects)

    print("\nReading text...")

    try:

        processed = preprocess_image(
            captured_frame
        )

        text = pytesseract.image_to_string(
            processed,
            lang="eng",
            config="--psm 11",
            timeout=30
        ).strip()

    except Exception as e:
        print("OCR Error:", e)
        text = ""

    print("Detected Text:", text or "None")

    print("\nSHIVA AI: Analyzing scene...")

    answer = analyze_image(
        objects,
        text[:1500]
    )

    print("\nSHIVA AI:")
    print(answer)


if __name__ == "__main__":
    start_combined_vision()
