from core.runtime_paths import get_resource_root

import cv2
from pathlib import Path

MODEL_DIR = (
    get_resource_root()
    / "models"
    / "object_detection"
)

CONFIG = MODEL_DIR / "yolov4-tiny.cfg"
WEIGHTS = MODEL_DIR / "yolov4-tiny.weights"
NAMES = MODEL_DIR / "coco.names"


def start_object_detection():

    classes = NAMES.read_text(
        encoding="utf-8"
    ).splitlines()

    net = cv2.dnn.readNetFromDarknet(
        str(CONFIG),
        str(WEIGHTS)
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
    window = "SHIVA AI - Object Detection"

    try:

        if not camera.isOpened():
            print("Camera connection failed.")
            return

        camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

        print("SHIVA AI Object Detection Started")
        print("YOLOv4-Tiny AI Model Active")
        print("Press Q, ESC or X to close.")

        cv2.namedWindow(window, cv2.WINDOW_NORMAL)

        while True:

            success, frame = camera.read()

            if not success:
                print("Camera read error.")
                break

            class_ids, scores, boxes = model.detect(
                frame,
                confThreshold=0.5,
                nmsThreshold=0.4
            )

            for class_id, score, box in zip(
                class_ids, scores, boxes
            ):

                x, y, w, h = box

                name = classes[int(class_id)]
                confidence = float(score) * 100

                label = f"{name}: {confidence:.1f}%"

                cv2.rectangle(
                    frame,
                    (x, y),
                    (x + w, y + h),
                    (0, 255, 0),
                    2
                )

                cv2.putText(
                    frame,
                    label,
                    (x, max(20, y - 10)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 255, 0),
                    2
                )

            cv2.putText(
                frame,
                "SHIVA AI - OBJECT DETECTION",
                (15, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 255),
                2
            )

            cv2.putText(
                frame,
                f"Objects: {len(boxes)}",
                (15, 65),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 255),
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
        print("Object Detection Stopped")

    finally:
        camera.release()
        cv2.destroyAllWindows()
        print("SHIVA AI Camera Closed")


if __name__ == "__main__":
    start_object_detection()
