import unicodedata

from security.permission_manager import check_permission


def normalize_command(command):

    command = unicodedata.normalize("NFKC", command)

    return " ".join(
        command.lower().strip(" .!?").split()
    )


def validate_command(command):

    if not isinstance(command, str):
        return "BLOCKED"

    if not command.strip():
        return "BLOCKED"

    if len(command) > 500:
        return "BLOCKED"

    unsafe_characters = [
        ";", "&", "|", "`", "\n", "\r"
    ]

    if any(char in command for char in unsafe_characters):
        return "BLOCKED"

    command = normalize_command(command)

    permission = check_permission(command)

    if permission == "UNKNOWN":
        return "NOT_AUTHORIZED"

    return permission


if __name__ == "__main__":

    print("SHIVA AI Command Validator Ready")

    while True:

        command = input("\nCommand: ")

        if command.lower().strip() == "exit":
            break

        print("Validation:", validate_command(command))