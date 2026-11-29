__all__ = ('TgKeys',)
from dotenv import load_dotenv
import os


class TgKeys:
    def __init__(self):
        load_dotenv()
        self.admin_id1 = int(os.getenv('ADMIN_ID1'))
        self.admin_id2 = int(os.getenv('ADMIN_ID2'))
        self.token = os.getenv('TOKEN')
        self.bot_link = os.getenv('BOT_LINK')
        self.chat_id = os.getenv('CHAT_ID')
        self.info_theme_name = os.getenv('INFO_THEME_NAME')
        self.times = int(os.getenv('TIMES'))
        self.send_time = os.getenv('SEND_TIME')

    def get_token(self):
        return self.token

    def get_admin_id1(self):
        return self.admin_id1

    def get_admin_id2(self):
        return self.admin_id2

    def get_admin_ids(self):
        return [self.admin_id1, self.admin_id2]

    def get_bot_link(self):
        return self.bot_link

    def get_own_chat_id(self):
        return self.chat_id

    def get_info_theme_name(self):
        return self.info_theme_name

    def get_times(self):
        return self.times

    def get_send_time(self):
        return self.send_time