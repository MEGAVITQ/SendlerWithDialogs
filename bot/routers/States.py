from aiogram.filters.state import State, StatesGroup

class AddMessagesStates(StatesGroup):
    main = State()
    accept = State()

class AddChatStates(StatesGroup):
    week = State()
    day = State()
    id = State()
    accept = State()

class AddMaterialStates(StatesGroup):
    material = State()
    week = State()
    day = State()
    accept = State()

class GetMaterialStates(StatesGroup):
    week = State()
    day = State()