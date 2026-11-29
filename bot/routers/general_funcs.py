import logging

from .keyboards import delete_markup
from ..database.bot_bd import BotBd
from ..main import bot as main_bot, admin_id
from ..misc.env import TgKeys

_ADMIN_CHAT_IDS = {str(value) for value in TgKeys().get_admin_ids()}


async def _notify_admin(text: str):
    try:
        await main_bot.send_message(chat_id=admin_id, text=text, parse_mode=None)
    except Exception:
        logging.exception("Не удалось отправить уведомление админу")


async def send_material(bot, week: int, day: int, chat_id, thread_id=None):
    """Отправляет все материалы недели/дня в чат.

    Возвращает (отправлено, ошибок). Ошибка одного материала не прерывает
    отправку остальных.
    """
    try:
        thread_id_int = int(thread_id) if thread_id not in (None, "", "None") else None
    except (TypeError, ValueError):
        thread_id_int = None
    if thread_id_int == 0:
        thread_id_int = None

    thread_kwargs = (
        {"message_thread_id": thread_id_int} if thread_id_int is not None else {}
    )

    bd = BotBd()
    sent = 0
    errors = []
    try:
        messages = await bd.select_messages_by_week_day(week, day)
        for message_info in messages:
            msg_type, text, caption, msg_id = message_info
            # Кнопку удаления показываем только админу в личке,
            # чтобы обычные получатели её не видели.
            reply_markup = (
                delete_markup(msg_id)
                if str(chat_id) in _ADMIN_CHAT_IDS
                else None
            )
            try:
                if msg_type == "message":
                    await bot.send_message(
                        chat_id=chat_id,
                        text=text,
                        reply_markup=reply_markup,
                        **thread_kwargs,
                    )
                elif msg_type == "voice":
                    await bot.send_voice(
                        chat_id=chat_id,
                        voice=text,
                        caption=caption,
                        reply_markup=reply_markup,
                        **thread_kwargs,
                    )
                elif msg_type == "document":
                    await bot.send_document(
                        chat_id=chat_id,
                        document=text,
                        caption=caption,
                        reply_markup=reply_markup,
                        **thread_kwargs,
                    )
                elif msg_type == "photo":
                    await bot.send_photo(
                        chat_id=chat_id,
                        photo=text,
                        caption=caption,
                        reply_markup=reply_markup,
                        **thread_kwargs,
                    )
                elif msg_type == "video":
                    await bot.send_video(
                        chat_id=chat_id,
                        video=text,
                        caption=caption,
                        reply_markup=reply_markup,
                        **thread_kwargs,
                    )
                else:
                    raise ValueError(f"неизвестный тип материала: {msg_type!r}")
                sent += 1
            except Exception as exc:
                errors.append(f"ID {msg_id}: {exc}")
                logging.exception(
                    "Ошибка отправки материала ID %s (week=%s, day=%s, chat=%s)",
                    msg_id, week, day, chat_id,
                )
    finally:
        await bd.close()

    if errors:
        await _notify_admin(
            "Не удалось отправить часть материалов "
            f"(неделя {week}, день {day}, чат {chat_id}):\n"
            + "\n".join(errors[:10])
            + (f"\n... и ещё {len(errors) - 10}" if len(errors) > 10 else "")
        )

    return sent, len(errors)
