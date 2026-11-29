import asyncio
import logging
from datetime import datetime, timedelta, timezone

from aiogram.exceptions import TelegramBadRequest, TelegramForbiddenError

from ..main import bot, admin_id
from ..database import BotBd
from ..misc.missions import day_mission

_mission_task: asyncio.Task | None = None
_sent_keys: set[str] = set()
_last_date: str | None = None

SECOND_STEP_DELAYS = {
    "fish": 600,
    "koren_flower": 1800,
    "laundry": 2400,
    "small_balcony": 1800,
}

SECOND_STEP_TEXTS = {
    "fish": "Тебе нужно включить фильтр у рыбок",
    "koren_flower": "Ты ж полил цветы? Сливай воду с коренастого растения",
    "laundry": "40 мин прошло, мб пора стирку развесить",
    "small_balcony": "Прошло 30 мин пора закрывать окно на балконе",
}


def _normalize_time(value) -> str | None:
    if not value:
        return None
    try:
        hours, minutes = str(value).strip().split(":")
        return f"{int(hours):02d}:{int(minutes):02d}"
    except (TypeError, ValueError):
        return None


def _mission_time(mission: dict, weekday: int) -> str | None:
    key = "weekdays_time" if weekday <= 5 else "weekends_time"
    return _normalize_time(mission.get(key))


def _date_matches(mission: dict, date_iso: str) -> bool:
    dates = mission.get("dates")
    return dates is None or date_iso in dates


async def _send_text(text: str):
    await bot.send_message(chat_id=admin_id, text=text)


async def _send_mission(mission: dict, weekday: int):
    await _send_text("🧩 <b>Напоминание о задании</b>")
    await _send_text(mission["mission"])
    await _send_text(mission["more"])
    if mission.get(weekday):
        await _send_text(mission[weekday])


async def _mission_already_sent(date_iso: str, key: str) -> bool:
    bd = BotBd()
    try:
        return await bd.is_mission_sent(date_iso, key)
    except Exception:
        logging.exception("Не удалось проверить SentMissions")
        return False
    finally:
        await bd.close()


async def _mark_mission_sent(date_iso: str, key: str):
    bd = BotBd()
    try:
        await bd.mark_mission_sent(date_iso, key)
    except Exception:
        logging.exception("Не удалось записать SentMissions")
    finally:
        await bd.close()


async def _process_scheduled(now: datetime):
    weekday = now.isoweekday()
    current_time = now.strftime("%H:%M")
    date_iso = now.date().isoformat()

    for index, mission in enumerate(day_mission[weekday]):
        if not _date_matches(mission, date_iso):
            continue
        if _mission_time(mission, weekday) != current_time:
            continue

        key = f"{date_iso}:{weekday}:{index}"
        if key in _sent_keys:
            continue
        if await _mission_already_sent(date_iso, key):
            _sent_keys.add(key)
            continue

        _sent_keys.add(key)
        try:
            await _send_mission(mission, weekday)
        except asyncio.CancelledError:
            _sent_keys.discard(key)
            raise
        except Exception:
            _sent_keys.discard(key)
            logging.exception("Не удалось отправить напоминание %s", key)
            try:
                await bot.send_message(
                    chat_id=admin_id,
                    text=f"Не удалось отправить напоминание «{mission.get('mission')}».",
                    parse_mode=None,
                )
            except Exception:
                logging.exception("Не удалось уведомить админа об ошибке миссии")
            continue

        await _mark_mission_sent(date_iso, key)


async def _process_pending_reminders(now: datetime):
    bd = BotBd()
    try:
        reminders = await bd.get_due_reminders(now.isoformat())
        for reminder_id, chat_id, text in reminders:
            try:
                await bot.send_message(chat_id=chat_id, text=text)
            except (TelegramForbiddenError, TelegramBadRequest):
                # Повторять бессмысленно: пользователь заблокировал бота
                # или запрос в принципе некорректен.
                logging.exception(
                    "Отложенное напоминание %s не доставлено безвозвратно",
                    reminder_id,
                )
                await bd.mark_reminder_sent(reminder_id)
            except Exception:
                # Сеть/лимиты: оставляем в очереди и попробуем снова.
                logging.exception(
                    "Не удалось отправить отложенное напоминание %s, повторю позже",
                    reminder_id,
                )
            else:
                await bd.mark_reminder_sent(reminder_id)
    finally:
        await bd.close()


async def sending_missions():
    global _last_date
    while True:
        now = datetime.now(timezone.utc)
        date_iso = now.date().isoformat()
        if _last_date != date_iso:
            _last_date = date_iso
            _sent_keys.clear()

        try:
            await _process_scheduled(now)
            await _process_pending_reminders(now)
        except asyncio.CancelledError:
            raise
        except Exception:
            logging.exception("Ошибка в планировщике миссий")

        await asyncio.sleep(20)


async def start_mission_scheduler():
    global _mission_task
    if _mission_task is not None and not _mission_task.done():
        return
    _mission_task = asyncio.create_task(sending_missions())


async def stop_mission_scheduler():
    global _mission_task
    task = _mission_task
    _mission_task = None
    if task is not None and not task.done():
        task.cancel()
        try:
            await task
        except asyncio.CancelledError:
            pass


async def schedule_second_step(user_id: int, chat_id: int | str, date: str,
                               mission_index: int, name: str) -> bool:
    delay = SECOND_STEP_DELAYS.get(name)
    text = SECOND_STEP_TEXTS.get(name)
    if delay is None or text is None:
        logging.warning("Неизвестный второй этап миссии: %s", name)
        return False

    due_at = datetime.now(timezone.utc) + timedelta(seconds=delay)
    dedupe_key = f"{user_id}:{date}:{mission_index}:{name}"

    bd = BotBd()
    try:
        await bd.add_pending_reminder(
            user_id=user_id,
            chat_id=chat_id,
            due_at=due_at.isoformat(),
            text=text,
            dedupe_key=dedupe_key,
        )
    finally:
        await bd.close()
    return True
