import sys
from pathlib import Path

IS_FROZEN = getattr(sys, "frozen", False)

if IS_FROZEN:
    APP_ROOT = Path(sys.executable).resolve().parent
    RESOURCE_ROOT = Path(sys._MEIPASS)
else:
    APP_ROOT = Path(__file__).resolve().parent.parent
    RESOURCE_ROOT = APP_ROOT


def get_app_root():
    return APP_ROOT


def get_resource_root():
    return RESOURCE_ROOT


def is_frozen():
    return IS_FROZEN