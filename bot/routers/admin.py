import asyncio
import datetime
import logging

from aiogram import types, F, Router
from aiogram.fsm.context import FSMContext

from .States import AddMessagesStates
from .general_funcs import send_material
from .keyboards import accept_keyboard, main_keyboard
from ..main import bot
from ..database import Chat, BotBd, Material
from ..misc.days import send_day
from ..misc.env import TgKeys

tg_keys = TgKeys()
ADMIN_IDS = tg_keys.get_admin_ids()
ADMIN_ID = ADMIN_IDS[0]
ADMIN_FILTER = F.from_user.id.in_(ADMIN_IDS)

MENU_BUTTONS = {
    "Подключить\\изменить чат",
    "Добавить материал",
    "Материалы недели",
    "Материалы определенного дня",
}

router = Router()

_running_broadcasts: dict[str, asyncio.Task] = {}


def _parse_send_time() -> datetime.time:
    raw = tg_keys.get_send_time() or "09:00"
    try:
        hours, minutes = map(int, raw.split(":"))
        return datetime.time(hours, minutes, tzinfo=datetime.timezone.utc)
    except (TypeError, ValueError):
        logging.warning("Некорректный SEND_TIME=%r, использую 09:00", raw)
        return datetime.time(9, 0, tzinfo=datetime.timezone.utc)


SEND_TIME = _parse_send_time()


def _chat_fields(chat) -> tuple[int, int, str, str | None, int]:
    week = int(chat[0])
    day = int(chat[1])
    chat_id = str(chat[2])
    thread_id = chat[3]
    finished = int(chat[4]) if len(chat) > 4 and chat[4] is not None else 0
    return week, day, chat_id, thread_id, finished


def _valid_week_day(week: int, day: int) -> bool:
    if week == 1 and day == 0:
        return True
    return 1 <= week <= 16 and 1 <= day <= 7


def _send_time_on(date: datetime.date) -> datetime.datetime:
    return datetime.datetime.combine(date, SEND_TIME, tzinfo=datetime.timezone.utc)


def _next_send_after(target: datetime.datetime) -> datetime.datetime:
    next_target = _send_time_on((target + datetime.timedelta(days=1)).date())
    now = datetime.datetime.now(datetime.timezone.utc)
    # Если контейнер/ноутбук спал несколько дней, не отправляем
    # пропущенные дни пачкой — продолжаем с ближайшего будущего 09:00.
    while next_target <= now:
        next_target += datetime.timedelta(days=1)
    return next_target


async def _sleep_until(target: datetime.datetime):
    delay = (target - datetime.datetime.now(datetime.timezone.utc)).total_seconds()
    if delay > 0:
        await asyncio.sleep(delay)


async def _save_progress(week: int, day: int, chat_id: str, thread_id: str | None):
    bd = BotBd()
    try:
        await bd.insert(Chat(week, day, chat_id, thread_id, 0))
    finally:
        await bd.close()


async def _mark_finished(chat_id: str):
    bd = BotBd()
    try:
        await bd.mark_finished(chat_id)
    finally:
        await bd.close()


async def week_working(week_number: int, day: int, chat_id: str, thread_id: str | None = None):
    key = str(chat_id)
    try:
        if not _valid_week_day(week_number, day):
            await bot.send_message(
                chat_id=ADMIN_ID,
                text=f"Некорректная позиция курса: неделя {week_number}, день {day}.",
            )
            return

        now = datetime.datetime.now(datetime.timezone.utc)
        send_at = _send_time_on(now.date())
        if send_at <= now:
            # 09:00 UTC уже прошло — отправляем сразу, как при рестарте.
            send_at = now

        while week_number <= 16:
            await _sleep_until(send_at)

            sent, errors = await send_material(
                bot, week_number, day, chat_id, thread_id
            )
            logging.info(
                "Материалы week=%s day=%s chat=%s: отправлено %s, ошибок %s",
                week_number, day, chat_id, sent, errors,
            )
            if sent == 0 and errors > 0:
                raise RuntimeError(
                    "ни один материал не отправлен "
                    f"(ошибок: {errors}); прогресс не сдвигаю"
                )
            if sent == 0:
                logging.warning(
                    "Для week=%s day=%s chat=%s нет материалов в БД",
                    week_number, day, chat_id,
                )

            if week_number == 16 and day == 7:
                await _mark_finished(chat_id)
                await bot.send_message(
                    chat_id=ADMIN_ID,
                    text=f"Курс для чата {chat_id} завершён (16 недель).",
                )
                break

            day += 1
            if day > 7:
                week_number += 1
                day = 1

            await _save_progress(week_number, day, chat_id, thread_id)
            send_at = _next_send_after(send_at)
    except asyncio.CancelledError:
        raise
    except Exception as exc:
        logging.exception("Ошибка рассылки для чата %s", chat_id)
        try:
            await bot.send_message(
                chat_id=ADMIN_ID,
                text=f"Рассылка для чата {chat_id} остановлена: {exc}",
                parse_mode=None,
            )
        except Exception:
            logging.exception("Не удалось уведомить админа об остановке рассылки")
    finally:
        current = asyncio.current_task()
        if _running_broadcasts.get(key) is current:
            _running_broadcasts.pop(key, None)


async def ensure_broadcast(week: int, day: int, chat_id: str,
                           thread_id: str | None, restart: bool = False) -> bool:
    key = str(chat_id)
    task = _running_broadcasts.get(key)

    if task is not None and not task.done():
        if not restart:
            return False
        task.cancel()
        try:
            await task
        except asyncio.CancelledError:
            pass
        except Exception:
            logging.exception("Ошибка при остановке рассылки для чата %s", chat_id)

    task = asyncio.create_task(week_working(week, day, chat_id, thread_id))
    _running_broadcasts[key] = task

    def _done_callback(done_task: asyncio.Task, chat_key: str = key):
        if _running_broadcasts.get(chat_key) is done_task:
            _running_broadcasts.pop(chat_key, None)

    task.add_done_callback(_done_callback)
    return True


async def resume_broadcasts() -> int:
    bd = BotBd()
    try:
        chats = await bd.select_all_chats()
    finally:
        await bd.close()

    started = 0
    for chat in chats:
        week, day, chat_id, thread_id, finished = _chat_fields(chat)
        if finished or not _valid_week_day(week, day):
            continue
        if await ensure_broadcast(week, day, chat_id, thread_id):
            started += 1
    return started


async def stop_broadcast(chat_id: int | str) -> bool:
    key = str(chat_id)
    task = _running_broadcasts.pop(key, None)
    if task is None:
        return False
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        pass
    except Exception:
        logging.exception("Ошибка при остановке рассылки для чата %s", chat_id)
    return True


async def stop_all_broadcasts():
    tasks = list(_running_broadcasts.values())
    _running_broadcasts.clear()
    for task in tasks:
        task.cancel()
    for task in tasks:
        try:
            await task
        except asyncio.CancelledError:
            pass
        except Exception:
            logging.exception("Ошибка при остановке рассылки")


@router.message((F.text == '/help') & ADMIN_FILTER)
async def start_help(msg: types.Message):
    await msg.answer(
        'Команды для админа:\n\n'
        '/menu — показать клавиатуру\n'
        '/time — время сервера (UTC)\n'
        '/chat_id — узнать свой id\n\n'
        'Рассылка:\n'
        '/database_run — запустить/продолжить все чаты из БД\n'
        '/channel_run {week} {day} {chat_id} — запустить канал\n'
        '/supergroup_run {week} {day} {chat_id} {thread_id} — запустить тему супергруппы\n'
        '/test_run {week} {day} — отправить материалы себе\n\n'
        'Чаты и материалы:\n'
        '/chats — список подключённых чатов\n'
        '/set_chat {week} {day} {chat_id} [thread_id] — добавить/изменить чат\n'
        '/delete_chat {chat_id} — удалить чат\n'
        '/add_msg {week} {day} — добавить материал\n'
        '/del_msg {msg_id} — удалить материал из БД\n\n'
        'Миссии:\n'
        '/start_miss — открыть миссии (напоминания работают автоматически)\n'
        '/my_miss — миссии на сегодня\n'
        '/reset_miss — сбросить отметки и отложенные напоминания'
    )


@router.message(F.text.in_(('/time', 'Посмотреть время на сервере')), ADMIN_FILTER)
async def show_time(msg: types.Message):
    now_utc = datetime.datetime.now(datetime.timezone.utc)
    now_server = datetime.datetime.now()
    await msg.answer(
        f"UTC: {now_utc:%H:%M:%S} ({now_utc:%d.%m.%Y})\n"
        f"Сервер: {now_server:%H:%M:%S} ({now_server:%d.%m.%Y})"
    )


@router.message((F.text == '/menu') & ADMIN_FILTER)
async def show_menu(msg: types.Message):
    await msg.answer("Ваше меню.", reply_markup=main_keyboard())


@router.message(F.text == 'Посмотреть статистику по боту', ADMIN_FILTER)
async def show_stats(msg: types.Message):
    bd = BotBd()
    try:
        chats = await bd.select_all_chats()
        messages_count = await bd.count_messages()
    finally:
        await bd.close()

    finished = sum(
        1 for chat in chats
        if len(chat) > 4 and chat[4]
    )
    await msg.answer(
        f"Чатов в БД: {len(chats)}\n"
        f"Завершено: {finished}\n"
        f"Активных рассылок: {len(_running_broadcasts)}\n"
        f"Материалов в БД: {messages_count}"
    )


@router.message(F.text.startswith('/delete_chat'), ADMIN_FILTER)
async def delete_chat(msg: types.Message):
    try:
        chat_id = msg.text.split()[1]
    except IndexError:
        await msg.answer("Формат: /delete_chat {chat_id}")
        return

    broadcast_stopped = await stop_broadcast(chat_id)

    bd = BotBd()
    try:
        removed = await bd.remove_chat_by_id(chat_id)
    finally:
        await bd.close()

    if removed:
        suffix = " Рассылка остановлена." if broadcast_stopped else ""
        await msg.answer(f"Чат успешно удалён.{suffix}")
    else:
        await msg.answer("Чат не найден в БД")


@router.message(F.text.in_(('/chats', 'Подключенные чаты')), ADMIN_FILTER)
async def chats(msg: types.Message):
    bd = BotBd()
    try:
        chats_list = await bd.select_all_chats()
    finally:
        await bd.close()

    if not chats_list:
        await msg.answer('Нет чатов в базе данных')
        return

    for i, chat in enumerate(chats_list):
        week, day, chat_id, thread_id, finished = _chat_fields(chat)
        try:
            chat_name = (await bot.get_chat(chat_id=chat_id)).full_name
        except Exception:
            chat_name = None
        status = "завершён" if finished else "активен"
        await msg.answer(
            f'Чат №{i + 1}: неделя {week}, день {day}, '
            f'{chat_name} (id: {chat_id}, thread_id: {thread_id}), {status}',
            parse_mode=None,
        )


@router.message(F.text.startswith('/set_chat'), ADMIN_FILTER)
async def set_chat(msg: types.Message):
    parts = msg.text.split()
    try:
        week = int(parts[1])
        day = int(parts[2])
        chat_id = parts[3]
    except (IndexError, ValueError):
        await msg.answer("Формат: /set_chat {week} {day} {chat_id} [thread_id]")
        return

    if not _valid_week_day(week, day):
        await msg.answer("Недопустимая неделя/день. Неделя 1–16, день 0 только для недели 1.")
        return

    thread_id = parts[4] if len(parts) > 4 else None
    if thread_id is not None and not thread_id.isdigit():
        await msg.answer("thread_id должен быть числом.")
        return

    try:
        await bot.get_chat(chat_id=chat_id)
    except Exception:
        await msg.answer("Похоже, такого чата нет")
        return

    bd = BotBd()
    try:
        if await bd.is_chat_in_db(chat_id):
            chat = Chat(week, day, chat_id, thread_id, 0)
            await bd.update_week_day(chat, update_thread=bool(thread_id))
        else:
            await bd.insert_chat_by_data(week, day, thread_id, chat_id, finished=0)
    finally:
        await bd.close()

    await msg.answer("Готово")


@router.message((F.text == '/database_run') & ADMIN_FILTER)
async def database_run(msg: types.Message):
    bd = BotBd()
    try:
        chats_list = await bd.select_all_chats()
    finally:
        await bd.close()

    if not chats_list:
        await msg.answer("В БД нет чатов. Добавьте чат через меню или /set_chat.")
        return

    started = 0
    skipped = 0
    for chat in chats_list:
        week, day, chat_id, thread_id, finished = _chat_fields(chat)
        if finished or not _valid_week_day(week, day):
            skipped += 1
            continue
        if await ensure_broadcast(week, day, chat_id, thread_id):
            started += 1
        else:
            skipped += 1

    await msg.answer(
        f"Запущено рассылок: {started}. Уже работают/пропущены: {skipped}."
    )


@router.message(F.text.startswith('/channel_run'), ADMIN_FILTER)
async def channel_run(msg: types.Message):
    parts = msg.text.split()
    try:
        week = int(parts[1])
        day = int(parts[2])
        chat_id = parts[3]
    except (IndexError, ValueError):
        await msg.answer("Формат: /channel_run {week} {day} {chat_id}")
        return

    if not _valid_week_day(week, day):
        await msg.answer("Недопустимая неделя/день.")
        return

    bd = BotBd()
    try:
        await bd.insert_chat_by_data(week, day, None, chat_id, finished=0)
    finally:
        await bd.close()

    await ensure_broadcast(week, day, chat_id, None, restart=True)
    await msg.answer(f"Рассылка для чата {chat_id} запущена с недели {week}, дня {day}.")


@router.message(F.text.startswith('/supergroup_run'), ADMIN_FILTER)
async def supergroup_run(msg: types.Message):
    parts = msg.text.split()
    try:
        week = int(parts[1])
        day = int(parts[2])
        chat_id = parts[3]
    except (IndexError, ValueError):
        await msg.answer("Формат: /supergroup_run {week} {day} {chat_id} {thread_id}")
        return

    if not _valid_week_day(week, day):
        await msg.answer("Недопустимая неделя/день.")
        return

    thread_id = parts[4] if len(parts) > 4 else None
    if thread_id is None or not thread_id.isdigit():
        await msg.answer("Формат: /supergroup_run {week} {day} {chat_id} {thread_id}")
        return

    bd = BotBd()
    try:
        await bd.insert_chat_by_data(week, day, thread_id, chat_id, finished=0)
    finally:
        await bd.close()

    await ensure_broadcast(week, day, chat_id, thread_id, restart=True)
    await msg.answer(
        f"Рассылка для чата {chat_id}, темы {thread_id} запущена "
        f"с недели {week}, дня {day}."
    )


@router.message(F.text.startswith('/test_run'), ADMIN_FILTER)
async def test_run(msg: types.Message):
    parts = msg.text.split()
    try:
        week = int(parts[1])
        from_day = int(parts[2])
    except (IndexError, ValueError):
        await msg.answer("Формат: /test_run {week} {day}")
        return

    if not 1 <= week <= 16 or not 0 <= from_day <= 7:
        await msg.answer("Недопустимая неделя/день.")
        return

    for day in range(from_day, 8):
        await send_day(msg.from_user.id, day)
        await send_material(bot, week, day, msg.from_user.id, None)

    await msg.answer("Тестовая отправка завершена.")


@router.message(F.text.startswith('/del_msg'), ADMIN_FILTER)
async def del_msg(msg: types.Message):
    try:
        msg_id = int(msg.text.split()[1])
    except (IndexError, ValueError):
        await msg.answer("Формат: /del_msg {msg_id}")
        return

    bd = BotBd()
    try:
        removed = await bd.remove_message_by_id(msg_id)
    finally:
        await bd.close()

    if removed:
        await msg.answer("Сообщение успешно удалено")
    else:
        await msg.answer("Сообщение с таким ID не найдено")


@router.message(F.text.startswith('/add_msg'), ADMIN_FILTER)
async def add_msg(msg: types.Message, state: FSMContext):
    try:
        week = int(msg.text.split()[1])
        day = int(msg.text.split()[2])
    except (IndexError, ValueError):
        await state.clear()
        await msg.answer("Формат: /add_msg {week} {day}")
        return

    if not _valid_week_day(week, day):
        await state.clear()
        await msg.answer("Недопустимая неделя/день.")
        return

    await state.clear()
    await state.set_state(AddMessagesStates.main)
    await state.update_data(week=week, day=day)
    await msg.answer("Скиньте, пожалуйста, сообщение")


async def set_state(msg: types.Message, state: FSMContext, state_to_set):
    await state.set_state(state_to_set)
    await msg.answer("Подтвердите или отмените действие", reply_markup=accept_keyboard())


@router.message(AddMessagesStates.main, F.text == "Отменить", ADMIN_FILTER)
async def cancel_add_msg(msg: types.Message, state: FSMContext):
    await state.clear()
    await msg.answer("Действие отменено", reply_markup=main_keyboard())


@router.message(AddMessagesStates.main, ADMIN_FILTER)
async def add_msg_content(msg: types.Message, state: FSMContext):
    if msg.text in MENU_BUTTONS:
        await state.clear()
        await msg.answer(
            "Сценарий добавления отменён. Выбери действие в меню ещё раз.",
            reply_markup=main_keyboard(),
        )
        return

    if msg.content_type == "voice":
        await state.update_data(content_type="voice", text=msg.voice.file_id, caption=msg.caption)
    elif msg.content_type == "document":
        await state.update_data(content_type="document", text=msg.document.file_id, caption=msg.caption)
    elif msg.content_type == "photo":
        await state.update_data(content_type="photo", text=msg.photo[-1].file_id, caption=msg.caption)
    elif msg.content_type == "video":
        await state.update_data(content_type="video", text=msg.video.file_id, caption=msg.caption)
    elif msg.content_type == "text":
        await state.update_data(content_type="message", text=msg.text, caption=None)
    else:
        await msg.answer(
            "Поддерживаются текст, фото, видео, голосовые и документы. "
            "Этот тип не добавлен."
        )
        return
    await set_state(msg, state, AddMessagesStates.accept)


@router.message(AddMessagesStates.accept, ADMIN_FILTER)
async def accept_add_msg(msg: types.Message, state: FSMContext):
    if msg.text == "Подтвердить":
        try:
            data = await state.get_data()
            week = int(data.get('week'))
            day = int(data.get('day'))
            content_type = data.get('content_type')
            text = data.get('text')
            caption = data.get('caption')

            bd = BotBd()
            try:
                existing = await bd.select_messages_by_week_day(week, day)
                keys = {(row[0], row[1], row[2]) for row in existing}
                if (content_type, text, caption) in keys:
                    await msg.answer(
                        "Такой материал уже есть в базе для этой недели и дня."
                    )
                else:
                    await bd.insert(Material(
                        week=week,
                        day=day,
                        type=content_type,
                        text=text,
                        caption=caption,
                    ))
                    await msg.answer("Сообщение успешно добавлено в базу данных.")
            finally:
                await bd.close()
        except Exception:
            logging.exception("Ошибка добавления материала")
            await msg.answer("Что-то пошло не так...")
    else:
        await msg.answer("Действие отменено")
    await state.clear()


@router.message((F.text == '/chat_id') & ADMIN_FILTER)
async def chat_id(msg: types.Message):
    await msg.answer(f'{msg.from_user.id}')
