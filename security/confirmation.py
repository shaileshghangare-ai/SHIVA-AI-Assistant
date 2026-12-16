import ctypes


def confirm_action(action):

    message = (
        f"Requested Action: {action}\n\n"
        "Do you want to allow this action?"
    )

    result = ctypes.windll.user32.MessageBoxW(
        None,
        message,
        "SHIVA AI - Security Confirmation",
        0x00040124
    )

    return result == 6


if __name__ == "__main__":

    print("SHIVA AI Confirmation System Ready")

    if confirm_action("Take Screenshot"):
        print("Permission Granted")
    else:
        print("Permission Denied")