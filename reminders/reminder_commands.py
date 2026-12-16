import re
from datetime import datetime, timedelta

from reminders.reminder_manager import (
    add_reminder,
    get_reminders,
    cancel_reminder
)


def reminder_command(question):

    command = question.strip(" .!?।")
    lower = command.lower()

    if lower in (
        "show reminders",
        "show my reminders",
        "reminders dikhao",
        "रिमाइंडर दिखाओ"
    ):

        results = []

        for rid, task, due, status in get_reminders():
            if status == "Pending":
                results.append(
                    f"ID: {rid} | {task} | {due}"
                )

        return "\n".join(results) or "No pending reminders."

    cancel = re.fullmatch(
        r"cancel reminder (\d+)", lower
    )

    if cancel:
        rid = int(cancel.group(1))

        if cancel_reminder(rid):
            return f"Reminder {rid} cancelled."

        return "Pending reminder not found."

    patterns = [
        r"remind me in (\d+) (seconds?|minutes?|hours?) to (.+)",
        r"(\d+) (second|minute|hour) baad (.+) yaad dilana",
        r"(\d+) (सेकंड|मिनट|घंटे) बाद (.+) याद दिलाना"
    ]

    units = {
        "second": 1,
        "seconds": 1,
        "minute": 60,
        "minutes": 60,
        "hour": 3600,
        "hours": 3600,
        "सेकंड": 1,
        "मिनट": 60,
        "घंटे": 3600
    }

    for pattern in patterns:

        match = re.fullmatch(
            pattern, command, re.IGNORECASE
        )

        if match:

            amount = int(match.group(1))
            unit = match.group(2).lower()
            task = match.group(3).strip()

            seconds = amount * units[unit]

            if not 1 <= seconds <= 31536000:
                return "Invalid reminder duration."

            due = datetime.now() + timedelta(
                seconds=seconds
            )

            rid = add_reminder(task, due)

            return (
                f"Reminder created successfully.\n"
                f"ID: {rid}\n"
                f"Task: {task}\n"
                f"Time: {due:%d-%m-%Y %I:%M:%S %p}"
            )

    return None


if __name__ == "__main__":

    print("SHIVA AI Reminder Commands Ready")

    while True:

        question = input("\nCommand: ")

        if question.lower().strip() == "exit":
            break

        result = reminder_command(question)

        print(result or "Unknown reminder command.")