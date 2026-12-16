from core.runtime_paths import get_app_root
import sys
import subprocess
import atexit
from pathlib import Path

ROOT = get_app_root()

LOG_DIR = ROOT / "logs"
LOG_DIR.mkdir(exist_ok=True)

reminder_process = None


def start_reminder_service():

    global reminder_process

    if reminder_process is not None:
        if reminder_process.poll() is None:
            return

    with open(
        LOG_DIR / "reminder_service.log",
        "a",
        encoding="utf-8"
    ) as log:

        reminder_process = subprocess.Popen(
            (
                [sys.executable, "--reminder-service"]
                if getattr(sys, "frozen", False)
                else [sys.executable, "-u", "-m", "reminders.scheduler"]
            ),
            cwd=str(ROOT),
            stdout=log,
            stderr=subprocess.STDOUT,
            creationflags=subprocess.CREATE_NO_WINDOW
        )

    print("Reminder Service Started")
    print("Scheduler PID:", reminder_process.pid)


def stop_reminder_service():

    if reminder_process is not None:
        if reminder_process.poll() is None:
            reminder_process.terminate()


atexit.register(stop_reminder_service)

start_reminder_service()