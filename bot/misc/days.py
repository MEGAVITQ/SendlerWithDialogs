from ..main import bot, admin_id

day_from_num = {
    1: 'Понедельник',
    2: 'Вторник',
    3: 'Среда',
    4: 'Четверг',
    5: 'Пятница',
    6: 'Суббота',
    7: 'Воскресенье',
    0: 'Воскресенье (самый первый день)'
}
num_from_day = {
    'Понедельник': 1,
    'Вторник': 2,
    'Среда': 3,
    'Четверг': 4,
    'Пятница': 5,
    'Суббота': 6,
    'Воскресенье': 7,
    'Воскресенье (самый первый день)': 0
}


async def send_day(chat_id, day):
    if str(chat_id) == str(admin_id):
        await bot.send_message(
            chat_id=chat_id,
            text=f"<b><i>{day_from_num[day]}</i></b>",
            parse_mode="html",
        )
