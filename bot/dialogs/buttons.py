from aiogram_dialog.widgets.kbd import Button
from aiogram_dialog.widgets.text import Format
from ..misc.missions import *
from .callbacks import on_mission_click
from datetime import datetime

def mission_buttons():
    weekday = int(datetime.today().isoweekday())
    buttons = []
    i = 1
    for mis in day_mission[weekday]:
        buttons.append(Button(Format(f'{i}) {mis["mission"].split("<i>")[0]}'), id=str(i-1), on_click=on_mission_click))
        i+=1
    return buttons
