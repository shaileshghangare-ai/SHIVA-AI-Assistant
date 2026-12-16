# SHIVA AI - Permission Manager

LOW_RISK = {
    "open notepad",
    "open calculator",
    "open chrome",
    "system status",
    "battery status",
    "show files",
    "show reminders",
    "increase volume",
    "decrease volume"
}

MEDIUM_RISK = {
    "open camera",
    "take screenshot",
    "lock computer",
    "close chrome",
    "close notepad"
}

HIGH_RISK = {
    "delete file",
    "delete folder",
    "shutdown",
    "restart computer",
    "format drive",
    "disable antivirus",
    "disable firewall"
}


def check_permission(command):

    command = command.lower().strip()

    for action in HIGH_RISK:
        if command == action or command.startswith(action + " "):
            return "BLOCKED"

    if command in MEDIUM_RISK:
        return "CONFIRMATION_REQUIRED"

    if command in LOW_RISK:
        return "ALLOWED"

    return "UNKNOWN"


if __name__ == "__main__":

    print("SHIVA AI Permission Manager Ready")

    while True:

        command = input("\nCommand: ")

        if command.lower().strip() == "exit":
            break

        print("Permission:", check_permission(command))
# Multilingual Permission Support

ALIASES = {
    "कैमरा खोलो": "open camera",
    "camera kholo": "open camera",
    "स्क्रीनशॉट लो": "take screenshot",
    "screenshot lo": "take screenshot",
    "कंप्यूटर लॉक करो": "lock computer",
    "computer lock karo": "lock computer",
    "कंप्यूटर बंद करो": "shutdown",
    "computer band karo": "shutdown",
    "एंटीवायरस बंद करो": "disable antivirus",
    "antivirus band karo": "disable antivirus",
    "नोटपैड खोलो": "open notepad",
    "notepad kholo": "open notepad",
    "कैलकुलेटर खोलो": "open calculator",
    "calculator kholo": "open calculator"
}

previous_check_permission = check_permission

def check_permission(command):

    command = " ".join(
        command.lower().strip(" .!?।").split()
    )

    command = ALIASES.get(command, command)

    return previous_check_permission(command)