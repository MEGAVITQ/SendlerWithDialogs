import asyncio
import logging

from bot.main import bot, dp, admin_id
from bot.routers import router1
from aiogram_dialog import setup_dialogs
from bot.dialogs import main_dialog
from bot.database import BotBd
from bot.routers.keyboards import main_keyboard
from bot.routers.admin import resume_broadcasts, stop_all_broadcasts
from bot.dialogs.tasks import start_mission_scheduler, stop_mission_scheduler


async def on_startup():
    bd = BotBd()
    await bd.sql_start()
    try:
        chats_count = len(await bd.select_all_chats())
        messages_count = await bd.count_messages()
    finally:
        await bd.close()

    started = await resume_broadcasts()
    await start_mission_scheduler()

    try:
        await bot.send_message(
            chat_id=admin_id,
            text=(
                "Bot is polling.\n"
                f"Чатов в БД: {chats_count}, материалов: {messages_count}.\n"
                f"Автозапущено рассылок: {started}."
            ),
            reply_markup=main_keyboard(),
        )
    except Exception:
        logging.exception("Не удалось отправить статус админу")


async def on_shutdown():
    await stop_all_broadcasts()
    await stop_mission_scheduler()


async def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )
    dp.include_router(router1)
    dp.include_router(main_dialog(dp))
    dp.startup.register(on_startup)
    dp.shutdown.register(on_shutdown)
    setup_dialogs(dp)
    await dp.start_polling(bot)


def start_bot():
    asyncio.run(main())
