from . import callbacks, getters, states, windows, tasks
from aiogram_dialog import Dialog

from .windows import missions_window, in_mission_window

def main_dialog(dp):
    dialog = Dialog(
    missions_window, in_mission_window
        )
    return dialog