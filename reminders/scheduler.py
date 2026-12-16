import time
import ctypes
import threading

from datetime import datetime
from reminders.reminder_manager import (
    get_reminders,
    complete_reminder
)


def show_notification(task):

    ctypes.windll.user32.MessageBoxW(
        None,
        task,
        "SHIVA AI - Reminder",
        0x00040040
    )


def check_reminders():

    now = datetime.now()

    for reminder_id, task, reminder_time, status in get_reminders():

        if status != "Pending":
            continue

        scheduled_time = datetime.fromisoformat(
            reminder_time
        )

        if scheduled_time <= now:

            if complete_reminder(reminder_id):

                print("\nSHIVA AI REMINDER")
                print(f"Task: {task}", flush=True)

                threading.Thread(
                    target=show_notification,
                    args=(task,),
                    daemon=True
                ).start()


def start_scheduler():

    print("SHIVA AI Reminder Scheduler Running")
    print("Press Ctrl+C to stop.")

    try:
        while True:
            check_reminders()
            time.sleep(2)

    except KeyboardInterrupt:
        print("\nReminder Scheduler Stopped")


if __name__ == "__main__":
    start_scheduler()