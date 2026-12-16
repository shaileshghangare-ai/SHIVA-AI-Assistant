
import pytesseract
import mss
import pygetwindow as gw

from PIL import Image, ImageOps
from pathlib import Path

TESSERACT_PATH = Path(
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

if TESSERACT_PATH.exists():
    pytesseract.pytesseract.tesseract_cmd = str(
        TESSERACT_PATH
    )


def capture_screen():

    window = gw.getActiveWindow()

    if window is None:
        raise RuntimeError("No active window found.")

    with mss.MSS() as sct:

        desktop = sct.monitors[0]

        left = max(window.left, desktop["left"])
        top = max(window.top, desktop["top"])

        right = min(
            window.right,
            desktop["left"] + desktop["width"]
        )

        bottom = min(
            window.bottom,
            desktop["top"] + desktop["height"]
        )

        if right <= left or bottom <= top:
            raise RuntimeError("Invalid window size.")

        region = {
            "left": left,
            "top": top,
            "width": right - left,
            "height": bottom - top
        }

        screenshot = sct.grab(region)

        image = Image.frombytes(
            "RGB",
            screenshot.size,
            screenshot.rgb
        )

        return image


def read_screen():

    try:

        image = capture_screen()

        image = ImageOps.grayscale(image)

        image = ImageOps.autocontrast(image)

        text = pytesseract.image_to_string(
            image,
            lang="eng",
            config="--psm 6",
            timeout=30
        )

        lines = [
            line.strip()
            for line in text.splitlines()
            if len(line.strip()) >= 3
        ]

        text = "\n".join(lines)

        if not text:
            return "No readable text found on screen."

        return text

    except Exception as e:
        return f"Screen Reader Error: {e}"


if __name__ == "__main__":

    print("SHIVA AI Smart Screen Reader Started")

    print("Reading Active Window...\n")

    print(read_screen())
