from core.runtime_paths import get_resource_root

import cv2
from pathlib import Path
from collections import Counter
from image_analyzer import analyze_image

MODEL_DIR = (
    get_resource_root()
    / "models"
    / "object_detection"
)


def start_ai_vision():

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
    window = "SHIVA AI - Live AI Vision"
    detected_objects = []

    try:

        if not camera.isOpened():
            print("Camera connection failed.")
            return

        print("SHIVA AI Live Vision Started")
        print("Press A to analyze scene.")
        print("Press ESC, Q or X to close.")

        cv2.namedWindow(window, cv2.WINDOW_NORMAL)

        while True:

            success, frame = camera.read()

            if not success:
                break

            ids, scores, boxes = model.detect(
                frame,
                confThreshold=0.5,
                nmsThreshold=0.4
            )

            detected_objects = []

            for class_id, score, box in zip(
                ids, scores, boxes
            ):

                x, y, w, h = box

                name = classes[int(class_id)]

                detected_objects.append(name)

                cv2.rectangle(
                    frame,
                    (x, y),
                    (x + w, y + h),
                    (0, 255, 0),
                    2
                )

                cv2.putText(
                    frame,
                    f"{name}: {float(score)*100:.0f}%",
                    (x, max(20, y - 10)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 255, 0),
                    2
                )

            cv2.putText(
                frame,
                "SHIVA AI - A: Analyze | ESC: Exit",
                (15, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 255),
                2
            )

            cv2.imshow(window, frame)

            key = cv2.waitKey(1) & 0xFF

            if key in (ord("a"), ord("A")):
                break

            if key in (ord("q"), ord("Q"), 27):
                return

            try:
                if cv2.getWindowProperty(
                    window, cv2.WND_PROP_VISIBLE
                ) < 1:
                    return

            except cv2.error:
                return

        else:
            return

        if key not in (ord("a"), ord("A")):
            return

    except KeyboardInterrupt:
        return

    finally:
        camera.release()
        cv2.destroyAllWindows()
        print("SHIVA AI Camera Closed")

    counts = Counter(detected_objects)

    objects = [
        f"{count} {name}"
        for name, count in counts.items()
    ]

    print("\nDetected Objects:", objects)
    print("SHIVA AI: Analyzing scene...")

    if not objects:
        print("No objects detected.")
        return

    answer = analyze_image(objects)

    print("\nSHIVA AI:")
    print(answer)
    from voice.voice_assistant import speak
    speak(answer)


if __name__ == "__main__":
    start_ai_vision()

