from aiogram.filters.state import State, StatesGroup


class DialogStates(StatesGroup):
    main = State()
    in_mission = State()
