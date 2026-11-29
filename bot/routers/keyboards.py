from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, KeyboardButton, ReplyKeyboardMarkup
from ..misc.days import day_from_num


def delete_markup(id: int) -> InlineKeyboardMarkup:
    delete_button = InlineKeyboardButton(text="Удалить", callback_data=f"delete_msg {id}")

    buttons = [[delete_button]]

    keyboard = InlineKeyboardMarkup(inline_keyboard=buttons)
    return keyboard


def confirm_delete_markup(id: int) -> InlineKeyboardMarkup:
    buttons = [[
        InlineKeyboardButton(text="Да, удалить", callback_data=f"delete_confirm {id}"),
        InlineKeyboardButton(text="Отмена", callback_data=f"delete_cancel {id}"),
    ]]
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def main_keyboard() -> ReplyKeyboardMarkup:
    buttons = [
        [
            KeyboardButton(text="Подключенные чаты", style="success"),
            KeyboardButton(text="Подключить\\изменить чат", style="success")
        ],
        [
            KeyboardButton(text="Добавить материал", style="primary"),
            KeyboardButton(text="Материалы недели", style="primary"),
        ],
        [
            KeyboardButton(text="Материалы определенного дня", style="primary")
        ],
        [
            KeyboardButton(text="Посмотреть время на сервере", style="danger")
        ],
        [
            KeyboardButton(text="Посмотреть статистику по боту", style="danger")
        ],
    ]
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True, keyboard=buttons, is_persistent=True)
    return keyboard


def weeks_keyboard() -> ReplyKeyboardMarkup:
    buttons = [[], [], [], []]
    for i in range(1, 17):
        buttons[i // 5].append(KeyboardButton(text=f"{i}", style="primary"))
    return ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True, one_time_keyboard=True)


def days_keyboard(is_first_week) -> ReplyKeyboardMarkup:
    buttons = [[], [], [], []]
    from_num = 0 if is_first_week else 1
    for i in range(from_num, 8):
        buttons[i // 2].append(KeyboardButton(text=f"{day_from_num[i]}", style="primary"))
    return ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True, one_time_keyboard=True)


def accept_keyboard() -> ReplyKeyboardMarkup:
    buttons = [[KeyboardButton(text="Подтвердить", style="success"),
                KeyboardButton(text="Отменить", style="danger")
                ]]
    return ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True, one_time_keyboard=True)
