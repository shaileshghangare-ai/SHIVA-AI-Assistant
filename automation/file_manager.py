from core.runtime_paths import get_app_root
import os
from pathlib import Path

WORKSPACE = get_app_root() / "workspace"

WORKSPACE.mkdir(exist_ok=True)


def safe_path(name):

    name = name.strip()

    if not name or name in (".", ".."):
        raise ValueError("Invalid file or folder name.")

    if any(c in name for c in '\\/:*?"<>|'):
        raise ValueError("Invalid characters in name.")

    if name.endswith((".", " ")):
        raise ValueError("Invalid name.")

    target = (WORKSPACE / name).resolve()

    if target.parent != WORKSPACE.resolve():
        raise ValueError("Access outside workspace denied.")

    return target


def file_command(question):

    command = question.strip()
    lower = command.lower()

    try:

        # Open Workspace

        if lower == "open workspace":

            os.startfile(str(WORKSPACE))

            return "Opening workspace."

        # Create Folder

        if lower.startswith("create folder "):

            name = command[len("create folder "):]

            folder = safe_path(name)

            folder.mkdir(exist_ok=False)

            return f"Folder created: {folder.name}"

        # Create Text File

        if lower.startswith("create file "):

            name = command[len("create file "):]

            if not name.lower().endswith(".txt"):
                name += ".txt"

            file = safe_path(name)

            with file.open("x", encoding="utf-8"):
                pass

            return f"File created: {file.name}"

        # Show Files

        if lower == "show files":

            items = sorted(WORKSPACE.iterdir())

            if not items:
                return "Workspace is empty."

            results = []

            for item in items:

                if item.is_dir():
                    results.append(f"[Folder] {item.name}")

                else:
                    results.append(f"[File] {item.name}")

            return "\n".join(results)

        # Search Files

        if lower.startswith("search file "):

            keyword = command[len("search file "):].strip().lower()

            if not keyword:
                return "Please provide a file name."

            results = [
                item.name
                for item in WORKSPACE.iterdir()
                if keyword in item.name.lower()
            ]

            if not results:
                return "No matching files found."

            return "\n".join(results)

        # Open Folder

        if lower.startswith("open folder "):

            name = command[len("open folder "):]

            folder = safe_path(name)

            if not folder.is_dir():
                return "Folder not found."

            os.startfile(str(folder))

            return f"Opening folder: {folder.name}"

        # Open Text File

        if lower.startswith("open file "):

            name = command[len("open file "):]

            file = safe_path(name)

            if not file.is_file():
                return "File not found."

            if file.suffix.lower() != ".txt":
                return "Only text files are allowed."

            os.startfile(str(file))

            return f"Opening file: {file.name}"

        return None

    except FileExistsError:

        return "File or folder already exists."

    except Exception as e:

        return f"File Manager Error: {e}"


if __name__ == "__main__":

    print("SHIVA AI File Manager Ready")

    while True:

        question = input("\nCommand: ")

        if question.lower().strip() == "exit":
            break

        result = file_command(question)

        print(result or "Unknown file command.")
# Multilingual File Management

import re
import unicodedata

original_file_command = file_command


def file_command(question):

    command = unicodedata.normalize("NFC", question)
    command = " ".join(command.strip(" .!?।").split())

    aliases = {
        "फाइल दिखाओ": "show files",
        "फाइलें दिखाओ": "show files",
        "सभी फाइल दिखाओ": "show files",
        "वर्कस्पेस खोलो": "open workspace",
        "files dikhao": "show files",
        "workspace kholo": "open workspace"
    }

    if command.lower() in aliases:
        return original_file_command(
            aliases[command.lower()]
        )

    patterns = [
        (r"(.+?) नाम का फोल्डर बनाओ", "create folder "),
        (r"(.+?) नाम की फाइल बनाओ", "create file "),
        (r"(.+?) फाइल खोजो", "search file "),
        (r"(.+?) फाइल ढूंढो", "search file "),
        (r"(.+?) फोल्डर खोलो", "open folder "),
        (r"(.+?) फाइल खोलो", "open file "),
        (r"(.+?) folder banao", "create folder "),
        (r"(.+?) file banao", "create file "),
        (r"(.+?) file khojo", "search file "),
        (r"(.+?) folder kholo", "open folder "),
        (r"(.+?) file kholo", "open file ")
    ]

    for pattern, action in patterns:

        match = re.fullmatch(
            pattern, command, re.IGNORECASE
        )

        if match:

            name = match.group(1).strip()

            if action == "open file ":
                if not name.lower().endswith(".txt"):
                    name += ".txt"

            return original_file_command(
                action + name
            )

    return original_file_command(command)
# Flexible Hindi Command Recognition

flexible_file_command = file_command

def file_command(question):

    command = question.strip(" .!?।")

    if command.endswith(" बना"):
        command = command[:-len(" बना")] + " बनाओ"

    if command.endswith(" खोल"):
        command = command[:-len(" खोल")] + " खोलो"

    if command.endswith(" दिखा"):
        command = command[:-len(" दिखा")] + " दिखाओ"

    if command.endswith(" खोज"):
        command = command[:-len(" खोज")] + " खोजो"

    return flexible_file_command(command)
# Smart File Command Clarification

smart_file_previous = file_command

def file_command(question):
    command = " ".join(question.strip().split())

    result = smart_file_previous(command)

    if result is not None:
        return result

    keywords = [
        "folder", "file", "workspace",
        "\u092b\u094b\u0932\u094d\u0921\u0930",
        "\u092b\u093e\u0907\u0932",
        "\u0935\u0930\u094d\u0915\u0938\u094d\u092a\u0947\u0938"
    ]

    if any(word in command.lower().split() for word in keywords):
        return "File command not understood. Please repeat your command."

    return None

