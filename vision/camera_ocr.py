
import cv2
import pytesseract
from pathlib import Path

TESSERACT_PATH = Path(
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

if TESSERACT_PATH.exists():
    pytesseract.pytesseract.tesseract_cmd = str(
        TESSERACT_PATH
    )


def preprocess_image(image):

    gray = cv2.cvtColor(
        image, cv2.COLOR_BGR2GRAY
    )

    gray = cv2.resize(
        gray,
        None,
        fx=2,
        fy=2,
        interpolation=cv2.INTER_CUBIC
    )

    gray = cv2.fastNlMeansDenoising(
        gray, None, 10, 7, 21
    )

    clahe = cv2.createCLAHE(
        clipLimit=2.0,
        tileGridSize=(8, 8)
    )

    gray = clahe.apply(gray)

    processed = cv2.adaptiveThreshold(
        gray,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        31,
        11
    )

    return gray


def start_camera_ocr():

    camera = cv2.VideoCapture(0)

    camera.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    window = "SHIVA AI - Advanced Camera OCR"

    try:

        if not camera.isOpened():
            print("Camera connection failed.")
            return

        print("SHIVA AI Advanced OCR Started")
        print("Camera Resolution:",
              camera.get(cv2.CAP_PROP_FRAME_WIDTH),
              "x",
              camera.get(cv2.CAP_PROP_FRAME_HEIGHT))

        print("Press R to read text.")
        print("Press ESC or Q to close.")

        cv2.namedWindow(window, cv2.WINDOW_NORMAL)

        while True:

            success, frame = camera.read()

            if not success:
                print("Camera read error.")
                break

            height, width = frame.shape[:2]

            x1 = int(width * 0.10)
            y1 = int(height * 0.25)
            x2 = int(width * 0.90)
            y2 = int(height * 0.80)

            preview = frame.copy()

            cv2.rectangle(
                preview,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2
            )

            cv2.putText(
                preview,
                "Place Text Inside Green Box",
                (15, 35),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 255),
                2
            )

            cv2.imshow(window, preview)

            key = cv2.waitKey(1) & 0xFF

            if key in (ord("r"), ord("R")):

                print("\nSHIVA AI: Processing text...")

                region = frame[y1:y2, x1:x2]

                try:

                    processed = preprocess_image(region)

                    cv2.imshow(
                        "OCR Processed Image",
                        processed
                    )

                    cv2.waitKey(1)

                    text = pytesseract.image_to_string(
                        processed,
                        lang="eng",
                        config="--oem 3 --psm 6",
                        timeout=30
                    ).strip()

                    print("\n--- Detected Text ---")
                    print(text or "No readable text found.")
                    print("---------------------\n")

                except Exception as e:
                    print("OCR Error:", e)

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
        print("Camera OCR Stopped")

    finally:
        camera.release()
        cv2.destroyAllWindows()
        print("SHIVA AI Camera Closed")


if __name__ == "__main__":
    start_camera_ocr()

