import logging

from aiogram import F, Router
from aiogram.types import CallbackQuery, Message
from aiogram.fsm.context import FSMContext

from .States import AddChatStates, AddMaterialStates, GetMaterialStates
from .keyboards import (
    weeks_keyboard, days_keyboard, accept_keyboard, main_keyboard,
    delete_markup, confirm_delete_markup,
)
from .general_funcs import send_material
from ..misc.days import num_from_day, send_day
from ..main import bot
from ..database import Material, Chat, BotBd
from ..misc.env import TgKeys

ADMIN_IDS = TgKeys().get_admin_ids()
ADMIN_FILTER = F.from_user.id.in_(ADMIN_IDS)

router = Router()


def _callback_id(data: str) -> int | None:
    try:
        return int(data.split()[1])
    except (IndexError, ValueError):
        return None


def _looks_like_chat_id(value: str) -> bool:
    return bool(value) and (value.lstrip("-").isdigit() or value.startswith("@"))


# ---------- Удаление материалов ----------

@router.callback_query(F.data.startswith("delete_msg "), ADMIN_FILTER)
async def delete_request(call: CallbackQuery):
    msg_id = _callback_id(call.data)
    if msg_id is None:
        await call.answer("Некорректный ID материала", show_alert=True)
        return
    try:
        await call.message.edit_reply_markup(reply_markup=confirm_delete_markup(msg_id))
    except Exception:
        logging.exception("Не удалось показать подтверждение удаления")
    await call.answer("Подтвердите удаление")


@router.callback_query(F.data.startswith("delete_confirm "), ADMIN_FILTER)
async def delete_confirm(call: CallbackQuery):
    msg_id = _callback_id(call.data)
    if msg_id is None:
        await call.answer("Некорректный ID материала", show_alert=True)
        return

    bd = BotBd()
    try:
        removed = await bd.remove_message_by_id(msg_id)
    finally:
        await bd.close()

    message_deleted = True
    try:
        await call.message.delete()
    except Exception:
        message_deleted = False
        logging.exception("Не удалось удалить сообщение материала")
        try:
            # Telegram не даёт ботам удалять старые сообщения; хотя бы
            # убираем кнопки, чтобы подтверждение не висело на посте.
            await call.message.edit_reply_markup(reply_markup=None)
        except Exception:
            logging.exception("Не удалось убрать кнопки со старого материала")

    if not removed:
        text = "Запись в БД не найдена"
    elif not message_deleted:
        text = (
            "Запись удалена, но сообщение удалить не удалось: "
            "Telegram не даёт удалять старые сообщения или у бота нет прав"
        )
    else:
        text = "Материал удалён из БД и чата"
    await call.answer(text)


@router.callback_query(F.data.startswith("delete_cancel "), ADMIN_FILTER)
async def delete_cancel(call: CallbackQuery):
    msg_id = _callback_id(call.data)
    if msg_id is None:
        await call.answer("Некорректный ID материала", show_alert=True)
        return
    try:
        await call.message.edit_reply_markup(reply_markup=delete_markup(msg_id))
    except Exception:
        logging.exception("Не удалось вернуть кнопку удаления")
    await call.answer("Отменено")


@router.callback_query(F.data.startswith("delete_"))
async def delete_denied(call: CallbackQuery):
    await call.answer("Недостаточно прав", show_alert=True)


# ---------- Отмена любого сценария ----------

@router.message(F.text == "Отменить", ADMIN_FILTER)
async def cancel_any(msg: Message, state: FSMContext):
    current = await state.get_state()
    if current and current.startswith("DialogStates:"):
        await msg.answer(
            "Сейчас открыты миссии. Используй «Закрыть», «Назад» или /my_miss."
        )
        return
    await state.clear()
    await msg.answer("Действие отменено.", reply_markup=main_keyboard())


# ---------- Точки входа в сценарии ----------
# Эти обработчики специально стоят раньше состояний, чтобы кнопки меню
# работали и посреди другого сценария.

@router.message(F.text == "Подключить\\изменить чат", ADMIN_FILTER)
async def add_chat(msg: Message, state: FSMContext):
    await state.update_data(week=None, day=None, chat_id=None, thread_id=None)
    await state.set_state(AddChatStates.week)
    await msg.answer("Введите неделю", reply_markup=weeks_keyboard())


@router.message(F.text == "Добавить материал", ADMIN_FILTER)
async def add_message(msg: Message, state: FSMContext):
    await state.update_data(materials=[], week=None, day=None)
    await state.set_state(AddMaterialStates.material)
    await msg.answer(
        'Скинь материал и нажми "<i>Подтвердить</i>", когда скинешь всё, что хотел.',
        reply_markup=accept_keyboard(),
    )


@router.message(
    F.text.in_(("Материалы недели", "Материалы определенного дня")),
    ADMIN_FILTER,
)
async def week_materials(msg: Message, state: FSMContext):
    await state.update_data(
        is_all_week_send=(msg.text == "Материалы недели"),
        week=None,
    )
    await state.set_state(GetMaterialStates.week)
    await msg.answer("Введите неделю.", reply_markup=weeks_keyboard())


# ---------- Подключение/изменение чата ----------

@router.message(AddChatStates.week, ADMIN_FILTER)
async def get_chat_week(msg: Message, state: FSMContext):
    try:
        week = int(msg.text)
    except (TypeError, ValueError):
        await msg.answer("Введите число от 1 до 16.")
        return
    if not 1 <= week <= 16:
        await msg.answer("Неделя должна быть от 1 до 16.")
        return
    await state.update_data(week=week)
    await state.set_state(AddChatStates.day)
    await msg.answer("Введите день.", reply_markup=days_keyboard(week == 1))


@router.message(AddChatStates.day, ADMIN_FILTER)
async def get_chat_day(msg: Message, state: FSMContext):
    day = num_from_day.get(msg.text)
    if day is None:
        await msg.answer("Выберите день из клавиатуры.")
        return
    data = await state.get_data()
    week = int(data.get("week", 1))
    if day == 0 and week != 1:
        await msg.answer("День 0 доступен только для первой недели.")
        return
    await state.update_data(day=day)
    await state.set_state(AddChatStates.id)
    await msg.answer("Введите id чата и id потока через пробел.")


@router.message(AddChatStates.id, ADMIN_FILTER)
async def get_chat_id(msg: Message, state: FSMContext):
    split_text = msg.text.split() if msg.text else []
    if not split_text:
        await msg.answer("Введите id чата и, при необходимости, id потока.")
        return
    chat_id = split_text[0]
    if not _looks_like_chat_id(chat_id):
        await msg.answer("id чата должен быть числом или @username.")
        return
    thread_id = split_text[1] if len(split_text) >= 2 else None
    if thread_id is not None and not thread_id.isdigit():
        await msg.answer("id потока должен быть числом.")
        return
    await state.update_data(chat_id=chat_id, thread_id=thread_id)
    await state.set_state(AddChatStates.accept)
    await msg.answer("Подтвердите действия.", reply_markup=accept_keyboard())


@router.message(AddChatStates.accept, F.text == "Подтвердить", ADMIN_FILTER)
async def accept_chat(msg: Message, state: FSMContext):
    try:
        data = await state.get_data()
        chat_id = data.get("chat_id")
        week = int(data.get("week"))
        day = data.get("day")
        thread_id = data.get("thread_id")

        if (not chat_id or not _looks_like_chat_id(str(chat_id))
                or day is None or not 1 <= week <= 16):
            raise ValueError("Некорректные данные чата")

        chat = Chat(week, day, chat_id, thread_id, 0)
        bd = BotBd()
        try:
            if await bd.is_chat_in_db(chat_id):
                await bd.update_week_day(chat, update_thread=True)
                await msg.reply(
                    "Чат найден в базе данных, обновляем неделю, день и тему.",
                    reply_markup=main_keyboard(),
                )
            else:
                await bd.insert(chat)
                await msg.reply("Добавляем чат.", reply_markup=main_keyboard())
        finally:
            await bd.close()
    except Exception:
        logging.exception("Ошибка сохранения чата")
        await msg.answer("Что-то пошло не так.", reply_markup=main_keyboard())

    await state.clear()


@router.message(AddChatStates.accept, ADMIN_FILTER)
async def accept_chat_fallback(msg: Message):
    await msg.answer(
        "Нажми «Подтвердить» или «Отменить».",
        reply_markup=accept_keyboard(),
    )


# ---------- Добавление материалов ----------

@router.message(AddMaterialStates.material, F.text == "Подтвердить", ADMIN_FILTER)
async def add_material_acceptation(msg: Message, state: FSMContext):
    materials = (await state.get_data()).get("materials") or []
    if not materials:
        await msg.answer("Вы не добавили ни одного материала.")
        return
    await msg.reply("Добра. Выбери неделю.", reply_markup=weeks_keyboard())
    await state.set_state(AddMaterialStates.week)


@router.message(AddMaterialStates.material, ADMIN_FILTER)
async def get_material(msg: Message, state: FSMContext):
    materials = list((await state.get_data()).get("materials") or [])

    if msg.content_type == "voice":
        item = {"type": "voice", "text": msg.voice.file_id, "caption": msg.caption}
    elif msg.content_type == "document":
        item = {"type": "document", "text": msg.document.file_id, "caption": msg.caption}
    elif msg.content_type == "photo":
        item = {"type": "photo", "text": msg.photo[-1].file_id, "caption": msg.caption}
    elif msg.content_type == "video":
        item = {"type": "video", "text": msg.video.file_id, "caption": msg.caption}
    elif msg.content_type == "text":
        item = {"type": "message", "text": msg.text, "caption": None}
    else:
        await msg.answer(
            "Поддерживаются текст, фото, видео, голосовые и документы. "
            "Этот тип не добавлен."
        )
        return

    materials.append(item)
    await state.update_data(materials=materials)
    await msg.answer("Материал добавлен. Пришли ещё или нажми «Подтвердить».")


@router.message(AddMaterialStates.week, ADMIN_FILTER)
async def get_material_week(msg: Message, state: FSMContext):
    try:
        week = int(msg.text)
    except (TypeError, ValueError):
        await msg.answer("Введите число от 1 до 16.")
        return
    if not 1 <= week <= 16:
        await msg.answer("Неделя должна быть от 1 до 16.")
        return

    materials = (await state.get_data()).get("materials") or []
    for material in materials:
        material["week"] = week
    await state.update_data(materials=materials)
    await state.set_state(AddMaterialStates.day)
    await msg.answer("Введите день.", reply_markup=days_keyboard(week == 1))


@router.message(AddMaterialStates.day, ADMIN_FILTER)
async def get_material_day(msg: Message, state: FSMContext):
    day = num_from_day.get(msg.text)
    if day is None:
        await msg.answer("Выберите день из клавиатуры.")
        return

    data = await state.get_data()
    materials = data.get("materials") or []
    week = materials[0].get("week") if materials else None
    if day == 0 and week != 1:
        await msg.answer("День 0 доступен только для первой недели.")
        return

    for material in materials:
        material["day"] = day
    await state.update_data(materials=materials)
    await state.set_state(AddMaterialStates.accept)
    await msg.answer("Подтвердите действие.", reply_markup=accept_keyboard())


@router.message(AddMaterialStates.accept, F.text == "Подтвердить", ADMIN_FILTER)
async def accept_material(msg: Message, state: FSMContext):
    try:
        materials = (await state.get_data()).get("materials") or []
        if not materials:
            raise ValueError("Нет материалов")

        week = int(materials[0]["week"])
        day = int(materials[0]["day"])

        bd = BotBd()
        added = 0
        skipped = 0
        try:
            existing = await bd.select_messages_by_week_day(week, day)
            existing_keys = {(row[0], row[1], row[2]) for row in existing}
            for material in materials:
                key = (material["type"], material["text"], material["caption"])
                if key in existing_keys:
                    skipped += 1
                    continue
                await bd.insert(Material(
                    week=week,
                    day=day,
                    type=material["type"],
                    text=material["text"],
                    caption=material["caption"],
                ))
                existing_keys.add(key)
                added += 1
        finally:
            await bd.close()

        await msg.reply(
            f"<b>Материал добавлен</b>\nДобавлено: {added}. Пропущено дублей: {skipped}.",
            reply_markup=main_keyboard(),
        )
    except Exception:
        logging.exception("Ошибка добавления материала")
        await msg.answer("Что-то пошло не так.", reply_markup=main_keyboard())

    await state.clear()


@router.message(AddMaterialStates.accept, ADMIN_FILTER)
async def accept_material_fallback(msg: Message):
    await msg.answer(
        "Нажми «Подтвердить» или «Отменить».",
        reply_markup=accept_keyboard(),
    )


# ---------- Просмотр материалов ----------

@router.message(GetMaterialStates.week, ADMIN_FILTER)
async def get_materials_week(msg: Message, state: FSMContext):
    try:
        week = int(msg.text)
    except (TypeError, ValueError):
        await msg.answer("Введите число от 1 до 16.")
        return
    if not 1 <= week <= 16:
        await msg.answer("Неделя должна быть от 1 до 16.")
        return

    data = await state.get_data()
    if data.get("is_all_week_send"):
        from_day = 0 if week == 1 else 1
        for day in range(from_day, 8):
            await send_day(msg.from_user.id, day)
            await send_material(bot, week, day, msg.from_user.id, None)
        await state.clear()
    else:
        await state.update_data(week=week)
        await state.set_state(GetMaterialStates.day)
        await msg.answer("Введите день.", reply_markup=days_keyboard(week == 1))


@router.message(GetMaterialStates.day, ADMIN_FILTER)
async def get_materials_day(msg: Message, state: FSMContext):
    day = num_from_day.get(msg.text)
    if day is None:
        await msg.answer("Выберите день из клавиатуры.")
        return

    week = (await state.get_data()).get("week")
    await send_material(bot, week, day, msg.from_user.id, None)
    await state.clear()
