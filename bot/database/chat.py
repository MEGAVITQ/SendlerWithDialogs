class Chat:
    def __init__(self, week: int, day: int, chat_id: str, thread_id: str = None,
                 finished: int = 0):
        self.week = week
        self.day = day
        self.chat_id = chat_id
        self.thread_id = thread_id
        self.finished = finished
