from core.runtime_paths import get_app_root
import subprocess
import pyautogui
import os
import psutil
import ctypes
from pathlib import Path
from datetime import datetime


def execute_command(command):

    command = command.lower().strip(" .!?")

    try:

        # Application Opening

        if command == "open notepad":
            subprocess.Popen(["notepad.exe"])
            return "Opening Notepad."

        elif command == "open calculator":
            subprocess.Popen(["calc.exe"])
            return "Opening Calculator."

        elif command == "open chrome":
            os.startfile("chrome")
            return "Opening Google Chrome."

        elif command == "open file explorer":
            subprocess.Popen(["explorer.exe"])
            return "Opening File Explorer."

        elif command == "open task manager":
            subprocess.Popen(["taskmgr.exe"])
            return "Opening Task Manager."

        elif command == "open settings":
            os.startfile("ms-settings:")
            return "Opening Windows Settings."

        # Application Closing

        elif command in (
            "close notepad",
            "close calculator",
            "close chrome"
        ):
            app_names = {
                "close notepad": "notepad",
                "close calculator": "calculator",
                "close chrome": "chrome"
            }

            app_name = app_names[command]

            windows = [
                w for w in pyautogui.getAllWindows()
                if app_name in w.title.lower()
                and w.visible
            ]

            if not windows:
                return f"{app_name} window not found."

            if len(windows) > 1:
                return "Multiple windows found. Please close manually."

            windows[0].close()

            return (
                f"Close requested for {app_name}. "
                "Please check for any save confirmation."
            )

        # Window Management

        elif command == "minimize window":
            window = pyautogui.getActiveWindow()

            if window:
                window.minimize()
                return "Window minimized."

            return "No active window found."

        elif command == "maximize window":
            window = pyautogui.getActiveWindow()

            if window:
                window.maximize()
                return "Window maximized."

            return "No active window found."

        elif command == "show desktop":
            pyautogui.hotkey("win", "d")
            return "Desktop visibility toggled."

        # Volume Control

        elif command == "increase volume":
            pyautogui.press("volumeup", presses=5)
            return "Volume increased."

        elif command == "decrease volume":
            pyautogui.press("volumedown", presses=5)
            return "Volume decreased."

        elif command == "mute volume":
            pyautogui.press("volumemute")
            return "Volume mute toggled."

        # Battery Status

        elif command == "battery status":

            battery = psutil.sensors_battery()

            if battery is None:
                return "Battery information unavailable."

            status = (
                "Charging"
                if battery.power_plugged
                else "Not charging"
            )

            return (
                f"Battery is {battery.percent} percent. "
                f"{status}."
            )

        # System Status

        elif command == "system status":

            cpu = psutil.cpu_percent(interval=1)
            ram = psutil.virtual_memory().percent

            return (
                f"CPU usage is {cpu} percent. "
                f"RAM usage is {ram} percent."
            )

        # Screenshot

        elif command == "take screenshot":

            folder = (
                get_app_root()
                / "screenshots"
            )

            folder.mkdir(exist_ok=True)

            timestamp = datetime.now().strftime(
                "%Y%m%d_%H%M%S"
            )

            filename = folder / f"screenshot_{timestamp}.png"

            pyautogui.screenshot().save(filename)

            return f"Screenshot saved: {filename}"

        # Lock Computer

        elif command == "lock computer":

            if ctypes.windll.user32.LockWorkStation():
                return "Computer lock requested."

            return "Unable to lock computer."

        else:
            return None

    except Exception as e:
        return f"PC Control Error: {e}"
# Multilingual PC Command Integration

original_execute_command = execute_command

COMMAND_ALIASES = {

    # Notepad
    "ओपन नोटपैड": "open notepad",
    "ओपन नोट पैड": "open notepad",
    "नोटपैड खोलो": "open notepad",
    "नोटपैड खोल दो": "open notepad",
    "notepad kholo": "open notepad",

    # Calculator
    "ओपन कैलकुलेटर": "open calculator",
    "कैलकुलेटर खोलो": "open calculator",
    "calculator kholo": "open calculator",

    # Chrome
    "ओपन क्रोम": "open chrome",
    "क्रोम खोलो": "open chrome",
    "गूगल क्रोम खोलो": "open chrome",
    "chrome kholo": "open chrome",

    # File Explorer
    "फाइल एक्सप्लोरर खोलो": "open file explorer",
    "ओपन फाइल एक्सप्लोरर": "open file explorer",
    "file explorer kholo": "open file explorer",

    # Settings
    "सेटिंग खोलो": "open settings",
    "सेटिंग्स खोलो": "open settings",
    "settings kholo": "open settings",

    # Task Manager
    "टास्क मैनेजर खोलो": "open task manager",
    "task manager kholo": "open task manager",

    # Close Applications
    "नोटपैड बंद करो": "close notepad",
    "कैलकुलेटर बंद करो": "close calculator",
    "क्रोम बंद करो": "close chrome",
    "notepad band karo": "close notepad",
    "calculator band karo": "close calculator",
    "chrome band karo": "close chrome",

    # Volume
    "आवाज बढ़ाओ": "increase volume",
    "आवाज़ बढ़ाओ": "increase volume",
    "वॉल्यूम बढ़ाओ": "increase volume",
    "volume badhao": "increase volume",
    "आवाज कम करो": "decrease volume",
    "आवाज़ कम करो": "decrease volume",
    "वॉल्यूम कम करो": "decrease volume",
    "volume kam karo": "decrease volume",

    # Battery
    "बैटरी कितनी है": "battery status",
    "बैटरी स्टेटस": "battery status",
    "battery kitni hai": "battery status",

    # System
    "सिस्टम स्टेटस": "system status",
    "सिस्टम की जानकारी": "system status",

    # Screenshot
    "स्क्रीनशॉट लो": "take screenshot",
    "स्क्रीनशॉट ले लो": "take screenshot",
    "screenshot lo": "take screenshot",

    # Desktop
    "डेस्कटॉप दिखाओ": "show desktop",
    "desktop dikhao": "show desktop"
}


def execute_command(command):

    command = " ".join(
        command.lower().strip(" .!?।").split()
    )

    for prefix in ("शिवा ", "शिव ", "shiva ", "hey shiva "):
        if command.startswith(prefix):
            command = command[len(prefix):].strip()
            break

    normalized = COMMAND_ALIASES.get(command, command)

    return original_execute_command(normalized)


COMMAND_ALIASES.update({
    "आवाज बढ़ा": "increase volume",
    "आवाज़ बढ़ा": "increase volume",
    "आवाज बढ़ा दो": "increase volume",
    "वॉल्यूम बढ़ा": "increase volume",
    "वॉल्यूम बढ़ा दो": "increase volume",
    "आवाज कम कर": "decrease volume",
    "आवाज कम कर दो": "decrease volume",
    "वॉल्यूम कम कर": "decrease volume",
    "वॉल्यूम कम कर दो": "decrease volume",
    "volume badha": "increase volume",
    "volume kam kar": "decrease volume"
})
# SHIVA AI Secure PC Control

import unicodedata

from security.command_validator import validate_command
from security.permission_manager import ALIASES
from security.confirmation import confirm_action
from security.audit_logger import log_action

SAFE_PC_ACTIONS = {
    "open notepad",
    "open calculator",
    "open chrome",
    "open file explorer",
    "open task manager",
    "open settings",
    "minimize window",
    "maximize window",
    "show desktop",
    "increase volume",
    "decrease volume",
    "mute volume",
    "battery status",
    "system status"
}

SENSITIVE_PC_ACTIONS = {
    "take screenshot",
    "lock computer",
    "close notepad",
    "close calculator",
    "close chrome"
}


def execute_command(command):

    if not isinstance(command, str):
        return None

    normalized = unicodedata.normalize("NFKC", command)

    normalized = " ".join(
        normalized.lower().strip(" .!?\u0964").split()
    )

    for prefix in (
        "hey shiva ",
        "shiva ",
        "\u0936\u093f\u0935\u093e ",
        "\u0936\u093f\u0935 "
    ):
        if normalized.startswith(prefix):
            normalized = normalized[len(prefix):].strip()
            break

    normalized = COMMAND_ALIASES.get(
        normalized, normalized
    )

    normalized = ALIASES.get(
        normalized, normalized
    )

    permission = validate_command(normalized)

    if permission == "BLOCKED":
        log_action("Restricted command", "BLOCKED")
        return "Security Alert: Command blocked."

    if normalized in SENSITIVE_PC_ACTIONS:

        log_action(
            normalized,
            "CONFIRMATION_REQUIRED"
        )

        try:
            approved = confirm_action(normalized)
        except Exception:
            approved = False

        if not approved:
            log_action(normalized, "DENIED")
            return "Permission denied. Action cancelled."

        log_action(normalized, "APPROVED")

    elif normalized not in SAFE_PC_ACTIONS:

        if permission == "CONFIRMATION_REQUIRED":
            return "Action unavailable in PC Control."

        return None

    else:
        log_action(normalized, "ALLOWED")

    result = original_execute_command(normalized)

    if result is None:
        log_action(normalized, "NOT_EXECUTED")

    elif result.startswith("PC Control Error:"):
        log_action(normalized, "ERROR")

    else:
        log_action(normalized, "RETURNED")

    return result
