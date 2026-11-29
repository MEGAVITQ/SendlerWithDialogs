from datetime import datetime, timezone

from aiogram import types, Router, F
from aiogram_dialog import DialogManager, StartMode

from ..database import BotBd
from ..dialogs.states import DialogStates
from ..dialogs.tasks import start_mission_scheduler
from ..misc.env import TgKeys
from ..misc.missions import day_mission

ADMIN_IDS = TgKeys().get_admin_ids()
ADMIN_FILTER = F.from_user.id.in_(ADMIN_IDS)

router = Router()


async def start_dialog_manager(weekday: int, date: str, dialog_manager: DialogManager,
                               complete: list[int]):
    await dialog_manager.start(
        DialogStates.main,
        data={
            'day': weekday,
            'date': date,
            'missions': day_mission[weekday],
            'complete': complete,
        },
        mode=StartMode.RESET_STACK,
    )


@router.message((F.text.split()[0] == '/start_miss') & ADMIN_FILTER)
async def missions_def(msg: types.Message, dialog_manager: DialogManager):
    now = datetime.now(timezone.utc)
    weekday = now.isoweekday()
    date = now.date().isoformat()

    bd = BotBd()
    try:
        complete = await bd.get_completions(msg.from_user.id, date)
    finally:
        await bd.close()

    await start_dialog_manager(weekday, date, dialog_manager, complete)
    await start_mission_scheduler()


@router.message((F.text == '/my_miss') & ADMIN_FILTER)
async def my_miss(msg: types.Message, dialog_manager: DialogManager):
    now = datetime.now(timezone.utc)
    weekday = now.isoweekday()
    date = now.date().isoformat()

    bd = BotBd()
    try:
        complete = await bd.get_completions(msg.from_user.id, date)
    finally:
        await bd.close()

    await start_dialog_manager(weekday, date, dialog_manager, complete)


@router.message((F.text == '/reset_miss') & ADMIN_FILTER)
async def reset_miss(msg: types.Message):
    date = datetime.now(timezone.utc).date().isoformat()
    bd = BotBd()
    try:
        await bd.clear_completions(msg.from_user.id, date)
        await bd.clear_pending_reminders(msg.from_user.id, date)
    finally:
        await bd.close()
    await msg.answer(
        "Отметки о выполнении миссий и отложенные напоминания "
        "за сегодня сброшены."
    )
