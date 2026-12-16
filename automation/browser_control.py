
import subprocess
from pathlib import Path
from urllib.parse import quote_plus


CHROME_PATH = Path(
    r"C:\Program Files\Google\Chrome\Application\chrome.exe"
)


WEBSITES = {
    "google": "https://www.google.com",
    "youtube": "https://www.youtube.com",
    "github": "https://github.com",
    "wikipedia": "https://www.wikipedia.org",
    "gmail": "https://mail.google.com",
    "chatgpt": "https://chatgpt.com",
    "linkedin": "https://www.linkedin.com"
}


def open_browser(url):

    if not CHROME_PATH.is_file():
        return False

    subprocess.Popen([str(CHROME_PATH), url])

    return True


def browser_command(question):

    command = question.lower().strip()

    try:

        if command.startswith("open "):

            website = command[5:].strip()

            if website in WEBSITES:

                if open_browser(WEBSITES[website]):
                    return f"Opening {website} in Chrome."

                return "Google Chrome not found."

        search_engines = {
            "search google for ": "https://www.google.com/search?q=",
            "search youtube for ": "https://www.youtube.com/results?search_query=",
            "search wikipedia for ": "https://en.wikipedia.org/w/index.php?search=",
            "search weather in ": "https://www.google.com/search?q=weather+"
        }

        for prefix, url in search_engines.items():

            if command.startswith(prefix):

                query = question.strip()[len(prefix):].strip()

                if not query:
                    return "Please enter a search topic."

                if open_browser(url + quote_plus(query)):
                    return f"Searching Chrome for {query}."

                return "Google Chrome not found."

        return None

    except Exception as e:

        return f"Browser Control Error: {e}"


if __name__ == "__main__":

    print("SHIVA AI Chrome Automation Ready")

    while True:

        question = input("Enter command: ")

        if question.lower().strip() == "exit":
            break

        result = browser_command(question)

        print(result or "Command not supported.")

# Multilingual Browser Automation V2

import re
import unicodedata

original_browser_command = browser_command

WEBSITE_ALIASES = {
    "गूगल": "google",
    "यूट्यूब": "youtube",
    "यू ट्यूब": "youtube",
    "गिटहब": "github",
    "गिट हब": "github",
    "विकिपीडिया": "wikipedia",
    "जीमेल": "gmail",
    "जी मेल": "gmail",
    "चैट जीपीटी": "chatgpt",
    "चैटजीपीटी": "chatgpt",
    "लिंक्डइन": "linkedin"
}

def browser_command(question):

    command = unicodedata.normalize("NFC", question)
    command = " ".join(command.lower().strip(" .!?।").split())

    for prefix in ("हे शिवा ", "शिवा ", "शिव ", "hey shiva ", "shiva "):
        if command.startswith(prefix):
            command = command[len(prefix):]
            break

    for hindi, english in WEBSITE_ALIASES.items():
        command = command.replace(hindi, english)

    for website in WEBSITES:

        aliases = (
            f"{website} खोलो",
            f"{website} खोल दो",
            f"ओपन {website}",
            f"{website} kholo",
            f"{website} khol do",
            f"{website} open karo"
        )

        if command in aliases:
            return original_browser_command(f"open {website}")

    for engine in ("google", "youtube", "wikipedia"):

        patterns = [
            rf"{engine} पर (.+?) सर्च करो",
            rf"{engine} पर (.+?) खोजो",
            rf"{engine} par (.+?) search karo",
            rf"{engine} पर (.+?) सर्च कर",
            rf"{engine} पे (.+?) सर्च करो"
        ]

        for pattern in patterns:
            match = re.fullmatch(pattern, command)

            if match:
                query = match.group(1)
                return original_browser_command(
                    f"search {engine} for {query}"
                )

    weather = re.fullmatch(
        r"(.+?) का मौसम(?: सर्च करो| बताओ)?",
        command
    )

    if weather:
        return original_browser_command(
            f"search weather in {weather.group(1)}"
        )

    return original_browser_command(command)



# Hindi YouTube Voice Fix

WEBSITE_ALIASES.update({
    "\u092f\u0942\u091f\u0941\u092c": "youtube",
    "\u092f\u0942\u091f\u0942\u092c": "youtube",
    "\u092f\u0941\u091f\u0941\u092c": "youtube",
    "\u092f\u0942 \u091f\u0942\u092c": "youtube",
    "\u092f\u0942\u091f\u094d\u092f\u0941\u092c": "youtube",
    "you tube": "youtube",
})
