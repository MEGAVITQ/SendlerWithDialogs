from aiogram import types, F, Router

from ..database.bot_bd import BotBd
from ..misc.env import TgKeys
from ..main import bot

TgKeys = TgKeys()
ADMIN_IDS = TgKeys.get_admin_ids()
INFO_THEME_NAME = TgKeys.get_info_theme_name()
router = Router()


async def _register_or_update(chat_id: int, thread_id: int | None, text: str):
    bd = BotBd()
    try:
        if await bd.is_chat_in_db(chat_id):
            await bd.update_thread(chat_id, thread_id)
            text += "\nПрогресс существующего чата сохранён."
        else:
            await bd.insert_chat_by_data(1, 0, thread_id, chat_id)
    finally:
        await bd.close()
    await bot.send_message(chat_id=ADMIN_IDS[0], text=text, parse_mode=None)


@router.message(F.forum_topic_created)
async def on_topic_created(msg: types.Message):
    if msg.forum_topic_created.name != INFO_THEME_NAME:
        return
    await _register_or_update(
        chat_id=msg.chat.id,
        thread_id=msg.message_thread_id,
        text=(f"Новая тема добавлена в чате {msg.chat.full_name} "
              f"({msg.chat.id}): неделя 1, день 0, "
              f"тема «{msg.forum_topic_created.name}» "
              f"(id: {msg.message_thread_id})."),
    )


@router.message(F.new_chat_members)
async def on_new_chat_members(msg: types.Message):
    for member in msg.new_chat_members:
        if member.id == bot.id:
            await _register_or_update(
                chat_id=msg.chat.id,
                thread_id=msg.message_thread_id,
                text=(f"Бот добавлен в чат {msg.chat.full_name} "
                      f"({msg.chat.id}): неделя 1, день 0."),
            )
            break
