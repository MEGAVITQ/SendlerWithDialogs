
from aiogram_dialog import Window
from aiogram_dialog.widgets.text import Format, List
from aiogram_dialog.widgets.kbd import Button, ListGroup

from .states import DialogStates
from .getters import main_getter, in_mission_getter
from .callbacks import (
    on_complete_click, on_back_click, on_close_click, on_mission_click,
)

missions_window = Window(
    Format('<b>---Твои миссии на сегодня---\n</b>'),
    List(
        Format('- {item[0]}\n'),
        items='missions'
    ),
    ListGroup(
        Button(Format("{item[text]}"), on_click=on_mission_click, id="1"),
        items="buttons",
        item_id_getter= lambda item: item["id"],
        id="3",
    ),
    Button(Format("Закрыть"), id="close", on_click=on_close_click),
    state=DialogStates.main,
    getter=main_getter
)

in_mission_window = Window(
    Format('----<b>{title}</b>----'),
    Format('{text}'),
    Button(Format("Выполнено ✅"), id='complete', on_click=on_complete_click),
    Button(Format('< Назад'), id='back', on_click=on_back_click),
    getter=in_mission_getter,
    state=DialogStates.in_mission
)