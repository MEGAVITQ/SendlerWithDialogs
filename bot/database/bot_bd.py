import logging
import sqlite3 as sq

from .chat import Chat
from .Material import Material


class BotBd:
    def __init__(self, db_path: str | None = None):
        if db_path is not None:
            self.conn = sq.connect(db_path, timeout=30)
        else:
            try:
                self.conn = sq.connect('/data/database.sqlite', timeout=30)
            except Exception:
                logging.warning(
                    "Не удалось открыть /data/database.sqlite, "
                    "использую локальную database.sqlite"
                )
                self.conn = sq.connect('database.sqlite', timeout=30)
        self.conn.execute("PRAGMA busy_timeout = 5000")
        try:
            self.conn.execute("PRAGMA journal_mode = WAL")
        except sq.DatabaseError:
            pass
        self.cur = self.conn.cursor()

    def _ensure_column(self, table: str, column: str, definition: str):
        columns = [row[1] for row in self.cur.execute(f"PRAGMA table_info({table})")]
        if column not in columns:
            self.cur.execute(f"ALTER TABLE {table} ADD COLUMN {column} {definition}")

    async def sql_start(self):
        self.cur.execute("""CREATE TABLE IF NOT EXISTS Chats(
                                week INTEGER,
                                day INTEGER,
                                chat_id TEXT PRIMARY KEY,
                                thread_id TEXT,
                                finished INTEGER DEFAULT 0
                            )""")
        self._ensure_column("Chats", "finished", "INTEGER DEFAULT 0")
        self.cur.execute("""CREATE TABLE IF NOT EXISTS Messages(
                                ID INTEGER PRIMARY KEY AUTOINCREMENT,
                                Week INTEGER,
                                Day INTEGER,
                                Type TEXT,
                                Message TEXT,
                                Caption TEXT
                            )""")
        self.cur.execute("""CREATE TABLE IF NOT EXISTS Completions(
                                user_id INTEGER NOT NULL,
                                date TEXT NOT NULL,
                                mission_index INTEGER NOT NULL,
                                completed_at TEXT NOT NULL,
                                PRIMARY KEY(user_id, date, mission_index)
                            )""")
        self.cur.execute("""CREATE TABLE IF NOT EXISTS PendingReminders(
                                id INTEGER PRIMARY KEY AUTOINCREMENT,
                                user_id INTEGER NOT NULL,
                                chat_id TEXT NOT NULL,
                                due_at TEXT NOT NULL,
                                text TEXT NOT NULL,
                                dedupe_key TEXT NOT NULL UNIQUE,
                                sent INTEGER NOT NULL DEFAULT 0,
                                created_at TEXT NOT NULL
                            )""")
        self.cur.execute("""CREATE TABLE IF NOT EXISTS SentMissions(
                                date TEXT NOT NULL,
                                mission_key TEXT NOT NULL,
                                sent_at TEXT NOT NULL,
                                PRIMARY KEY(date, mission_key)
                            )""")
        self.conn.commit()

    async def insert_chat_by_data(self, week: int, day: int, thread_id: int | str | None,
                                  chat_id: int | str, finished: int = 0):
        chat = Chat(week, day, str(chat_id), thread_id, finished)
        if not await self.is_chat_in_db(chat_id):
            query = """INSERT INTO Chats(week, day, chat_id, thread_id, finished)
                       VALUES(?, ?, ?, ?, ?)"""
            parameters = (week, day, str(chat_id),
                          str(thread_id) if thread_id else None,
                          int(finished))
            self.cur.execute(query, parameters)
            self.conn.commit()
        else:
            await self.update(chat)

    async def is_chat_in_db(self, chat_id: int | str) -> bool:
        result = self.cur.execute(
            "SELECT 1 FROM Chats WHERE chat_id = ?", (str(chat_id),)
        ).fetchone()
        return bool(result)

    async def update(self, chat: Chat):
        query = """UPDATE Chats
                   SET week = ?, day = ?, thread_id = ?, finished = ?
                   WHERE chat_id = ?"""
        parameters = (chat.week, chat.day,
                      str(chat.thread_id) if chat.thread_id else None,
                      int(chat.finished),
                      str(chat.chat_id))
        self.cur.execute(query, parameters)
        self.conn.commit()

    async def update_week_day(self, chat: Chat, update_thread: bool = True):
        if update_thread:
            query = """UPDATE Chats
                       SET week = ?, day = ?, thread_id = ?, finished = ?
                       WHERE chat_id = ?"""
            parameters = (chat.week, chat.day,
                          str(chat.thread_id) if chat.thread_id else None,
                          int(chat.finished),
                          str(chat.chat_id))
        else:
            query = """UPDATE Chats
                       SET week = ?, day = ?, finished = ?
                       WHERE chat_id = ?"""
            parameters = (chat.week, chat.day, int(chat.finished), str(chat.chat_id))
        self.cur.execute(query, parameters)
        self.conn.commit()

    async def update_thread(self, chat_id: int | str, thread_id: int | str | None):
        self.cur.execute(
            "UPDATE Chats SET thread_id = ? WHERE chat_id = ?",
            (str(thread_id) if thread_id else None, str(chat_id)),
        )
        self.conn.commit()

    async def mark_finished(self, chat_id: int | str):
        self.cur.execute(
            "UPDATE Chats SET finished = 1 WHERE chat_id = ?", (str(chat_id),)
        )
        self.conn.commit()

    async def select_all_chats(self) -> list:
        return self.cur.execute("SELECT * FROM Chats ORDER BY chat_id").fetchall()

    async def select_messages_by_week_day(self, week: int, day: int) -> list:
        query = """SELECT Type, Message, Caption, ID
                   FROM Messages
                   WHERE Week = ? AND Day = ?
                   ORDER BY ID"""
        return self.cur.execute(query, (week, day)).fetchall()

    async def count_messages(self) -> int:
        return int(self.cur.execute("SELECT COUNT(*) FROM Messages").fetchone()[0])

    async def insert(self, obj: Material | Chat):
        if isinstance(obj, Material):
            query = """INSERT INTO Messages(Week, Day, Type, Message, Caption)
                       VALUES(?, ?, ?, ?, ?)"""
            parameters = (obj.week, obj.day, obj.type, obj.text, obj.caption)
            self.cur.execute(query, parameters)
            self.conn.commit()
        elif isinstance(obj, Chat):
            if not await self.is_chat_in_db(obj.chat_id):
                query = """INSERT INTO Chats(week, day, chat_id, thread_id, finished)
                           VALUES(?, ?, ?, ?, ?)"""
                parameters = (obj.week, obj.day, str(obj.chat_id),
                              str(obj.thread_id) if obj.thread_id else None,
                              int(obj.finished))
                self.cur.execute(query, parameters)
                self.conn.commit()
            else:
                await self.update(obj)

    async def remove_message_by_id(self, msg_id: int) -> bool:
        self.cur.execute("DELETE FROM Messages WHERE ID = ?", (int(msg_id),))
        self.conn.commit()
        return self.cur.rowcount > 0

    async def remove_chat_by_id(self, chat_id: int | str) -> bool:
        self.cur.execute("DELETE FROM Chats WHERE chat_id = ?", (str(chat_id),))
        self.conn.commit()
        return self.cur.rowcount > 0

    async def add_completion(self, user_id: int, date: str, mission_index: int):
        self.cur.execute(
            """INSERT OR IGNORE INTO Completions(user_id, date, mission_index, completed_at)
               VALUES(?, ?, ?, datetime('now'))""",
            (int(user_id), date, int(mission_index)),
        )
        self.conn.commit()

    async def get_completions(self, user_id: int, date: str) -> list[int]:
        rows = self.cur.execute(
            """SELECT mission_index FROM Completions
               WHERE user_id = ? AND date = ?
               ORDER BY mission_index""",
            (int(user_id), date),
        ).fetchall()
        return [int(row[0]) for row in rows]

    async def clear_completions(self, user_id: int, date: str):
        self.cur.execute(
            "DELETE FROM Completions WHERE user_id = ? AND date = ?",
            (int(user_id), date),
        )
        self.conn.commit()

    async def add_pending_reminder(self, user_id: int, chat_id: int | str,
                                   due_at: str, text: str, dedupe_key: str):
        self.cur.execute(
            """INSERT OR IGNORE INTO PendingReminders(
                   user_id, chat_id, due_at, text, dedupe_key, sent, created_at
               ) VALUES(?, ?, ?, ?, ?, 0, datetime('now'))""",
            (int(user_id), str(chat_id), due_at, text, dedupe_key),
        )
        self.conn.commit()

    async def clear_pending_reminders(self, user_id: int, date: str):
        self.cur.execute(
            """DELETE FROM PendingReminders
               WHERE user_id = ? AND dedupe_key LIKE ?""",
            (int(user_id), f"{int(user_id)}:{date}:%"),
        )
        self.conn.commit()

    async def get_due_reminders(self, now_iso: str) -> list:
        return self.cur.execute(
            """SELECT id, chat_id, text FROM PendingReminders
               WHERE sent = 0 AND due_at <= ?
               ORDER BY due_at""",
            (now_iso,),
        ).fetchall()

    async def mark_reminder_sent(self, reminder_id: int):
        self.cur.execute(
            "UPDATE PendingReminders SET sent = 1 WHERE id = ?",
            (int(reminder_id),),
        )
        self.conn.commit()

    async def is_mission_sent(self, date: str, mission_key: str) -> bool:
        row = self.cur.execute(
            """SELECT 1 FROM SentMissions
               WHERE date = ? AND mission_key = ?""",
            (date, mission_key),
        ).fetchone()
        return bool(row)

    async def mark_mission_sent(self, date: str, mission_key: str):
        self.cur.execute(
            """INSERT OR IGNORE INTO SentMissions(date, mission_key, sent_at)
               VALUES(?, ?, datetime('now'))""",
            (date, mission_key),
        )
        self.conn.commit()

    async def close(self):
        try:
            self.conn.close()
        except Exception:
            pass
