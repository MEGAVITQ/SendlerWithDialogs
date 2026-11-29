from aiogram.enums import ParseMode
from aiogram import Bot, Dispatcher

from .misc.env import TgKeys
from aiogram.client.default import DefaultBotProperties

TgKeys = TgKeys()
admin_id = TgKeys.get_admin_id1()

bot = Bot(token=TgKeys.get_token(), default=DefaultBotProperties(parse_mode=ParseMode.HTML, ))
dp = Dispatcher()


