import logging
from datetime import datetime, timezone

from aiogram.types import CallbackQuery
from aiogram_dialog.widgets.kbd import Button
from aiogram_dialog import DialogManager

from .states import DialogStates
from .tasks import schedule_second_step
from ..database import BotBd
from ..misc.missions import day_mission


async def on_mission_click(callback: CallbackQuery, button: Button, manager: DialogManager):
    manager.dialog_data['i_miss'] = int(manager.item_id) - 1
    if manager.dialog_data.get('complete') is None:
        manager.dialog_data['complete'] = list(manager.start_data.get('complete') or [])
    await manager.switch_to(DialogStates.in_mission)
    await manager.answer_callback()


async def on_complete_click(callback: CallbackQuery, button: Button, manager: DialogManager):
    day = int(manager.start_data.get('day') or datetime.now(timezone.utc).isoweekday())
    date = manager.start_data.get('date') or datetime.now(timezone.utc).date().isoformat()
    i_miss = manager.dialog_data.get('i_miss')
    if i_miss is None:
        i_miss = manager.start_data.get('i_miss')
    if i_miss is None:
        await callback.answer('Не удалось определить миссию', show_alert=True)
        return
    i_miss = int(i_miss)

    complete = manager.dialog_data.get('complete')
    if complete is None:
        complete = list(manager.start_data.get('complete') or [])
    else:
        complete = list(complete)

    if i_miss + 1 in complete:
        await callback.answer('Ты уже выполнил это задание', show_alert=True)
        return

    step2_name = day_mission[day][i_miss].get("second_step")
    complete.append(i_miss + 1)
    manager.dialog_data['complete'] = complete

    bd = BotBd()
    try:
        await bd.add_completion(callback.from_user.id, date, i_miss + 1)
    finally:
        await bd.close()

    if step2_name:
        try:
            await schedule_second_step(
                user_id=callback.from_user.id,
                chat_id=callback.from_user.id,
                date=date,
                mission_index=i_miss,
                name=step2_name,
            )
        except Exception:
            logging.exception("Не удалось запланировать второй этап миссии %s", step2_name)

    await manager.switch_to(DialogStates.main)
    await manager.answer_callback()


async def on_back_click(callback: CallbackQuery, button: Button, manager: DialogManager):
    await manager.switch_to(DialogStates.main)
    await manager.answer_callback()


async def on_close_click(callback: CallbackQuery, button: Button, manager: DialogManager):
    try:
        await callback.message.delete()
    except Exception:
        logging.exception("Не удалось удалить сообщение с миссиями")
    await manager.done()
    await manager.answer_callback()
