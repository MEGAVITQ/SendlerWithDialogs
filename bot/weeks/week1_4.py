import asyncio

import aiogram.types as t

from ..database import Chat, BotBd
from ..main import bot
from ..misc.days import send_day
from ..misc.env import TgKeys

tg_keys = TgKeys()
admin_id = tg_keys.get_admin_id1()


async def week1(chat_id, times, day, thread_id=None):
    week = 1
    # воскресенье
    if day == 0:
        await send_day(chat_id, day)

        await bot.send_message(chat_id=chat_id,
                               message_thread_id=thread_id,
                               text='''ПРАВИЛА УЧАСТИЯ:

1. У нас общение на "ТЫ", если тебе это не комфортно или не привычно, то укажи пожалуйста это в личном сообщении.

2. Я настоятельно рекомендую читать и смотреть всё, что здесь публикуется – оно публикуется не случайно.

3. Мы взвешиваемся 2-3 раза в неделю по утрам и записываем

Взвешивания делаем после туалета и до еды/воды.

Раз в неделю в воскресенье сдаем контрольные цифры. 

Раз в месяц (начиная со старта потока) делаем фото (фронтально, сбоку, со спины)

4. Первую планку по калориям вы получите не ранее следующего понедельника т.к. нам нужна полная неделя, включая выходные. Участников много, кто-то получит планку раньше, кто-то позже. Системы в этом нет.

Новые планки (индивидуальную корректировку программы) вы получаете еженедельно после сдачи еженедельных отчётов и на основании их. Будьте чуточку терпеливы, на обработку ваших данных уходит время, это ручная экспертная работа. Планки выдаются частями, все участники получают корректировку.

Раз в неделю, после сдачи контрольных отчетов, вы получаете расширенную обратную связь куратора про ваши успехи, темпы, перспективы. 

5. В группе действует ОБЩИЙ ЧАТ. Все вопросы касательно процесса (что, как, почему) – пишем сюда. 
Все личные вопросы можно писать куратору.

6. Спорт – составляющая не обязательная, но КРАЙНЕ ЖЕЛАТЕЛЬНАЯ. Для вас будут публиковаться программы тренировок для зала/дома. Вы можете выбрать что-то из них, либо заниматься любимым видом, какой бы он ни был. Можете совмещать любые физ.нагрузки , если есть желание и хватает сил.

Если вы принципиально не тренируетесь – не тренируйтесь.
Если хотите толковый результат – занимайтесь хотя б 2-3 раза в неделю.

Помните, что ваше здоровье – ваша ответственность. Какие бы замечательные программы мы ни писали, мы это делаем заочно. Масштабируйте нагрузку под свой опыт и здоровье!

7. Не торопитесь с вопросами про шагомер, сон, воду, добавки, БАДы и т.д. Всё это будет. Всему своё время. Мы идём от простого к сложному и от более важного к менее важному.

8. Результат тех, кто не слился – 100%. То есть ВСЕ участники, прошедшие до конца, вышли в лучшей форме, чем зашли. Поэтому просто действуйте согласно нашим инструкциям и всё получится:)

Если вы вопреки всем предупреждением человек, который всё и так знает, всё умеет, именно для вас система не работает, любите послушать и сделать по-своему, самостоятельно себе подпилить планки и т.д. и т.п. – обнаружьтесь, пожалуйста, в первые семь дней.

9. Мы не оказываем медицинских услуг, не интерпретируем и не комментируем результаты ваших анализов, не ставим диагнозы и не назначаем лечение! За медицинской консультацией и помощью, просьба обращаться в соответствующие профильные инстанции.''')

        await bot.send_message(chat_id=chat_id,
                               message_thread_id=thread_id,
                               text='''К делу: чем мы с тобой будем заниматься на первой неделе? Мы будем тебя наблюдать в естественной среде. Тебе нужно провести самую обычную и заурядную неделю в жизни. 

Зачем? Мы будем писать инструкции под тебя уникального(ную) с твоим возрастом, полом, активностью, болезнями и наклонностями. И для этого мне нужно понаблюдать за тобой 4-7 дней. В течение этого времени ты будешь учиться точности записи, это критически важно для всех последующих процессов.

ЗАДАНИЯ НА НЕДЕЛЮ

1. Начинай записывать в приложение FatSecret все что съедаешь, взвешенное, в граммах (если в заведении, то спрошенное - в граммах). В хронологическом порядке(!). То есть завтрак в завтрак. Обед в обед. Ужин в ужин. В Перекус/другое записывай то, что съедаешь ближе ко сну/ночи. Всякую мелочь - просто в ближайший приём пищи.

2. Старайся сохранить свою привычную активность. Не уменьшай и не увеличивай ее. Не занимайся самолечением.

3. Каждую неделю сдавай отчёт 

ВАЖНО! Если работаешь в сменном графике, взвешивание только после того, как ты выспался. То есть не пришел утром домой и взвесился, а пришел, поспал, проснулся в 15:00, взвесился. Иначе мы получим слишком большие погрешености в средненедльном весе.

4. НЕ ПАНИКУЙ! У НАС ВСЁ ПОЛУЧИТСЯ, ДАЖЕ НЕ СОМНЕВАЙСЯ!''')

        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id,
                                document='BQACAgIAAxkBAAIHOWWqbO9TsaAL2tJ_xQ1RLVt4fNwsAAKWDwACpdBxSH11R3qGoF3oNAQ')
        await bot.send_message(chat_id=chat_id,
                               message_thread_id=thread_id,
                               text='''пример подсчёта калорий в коротком видео 👇 https://youtu.be/5gMsHaGAIOE''')
        await bot.send_message(chat_id=chat_id,
                               message_thread_id=thread_id, text='Видео инструкция для анализа сложных блюд')
        await bot.send_message(chat_id=chat_id,
                               message_thread_id=thread_id, text='https://www.youtube.com/watch?v=CuRS9WHKUEU')
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice="AwACAgIAAyEFAATVfKSEAAMKaXYGoZqkLl0RhZuXSE4PhGpddgYAAjOAAAJYmYBKsIcSPaOvPTc4BA",
                             caption="Напутствие. Мы никуда не спешим. Не паникуем. У каждого будет своя группа поддержки в лице куратора. "
                                     "Она как мамочка всё покажет, подскажет и разжуёт. Первая неделя всегда капризная.")
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # понедельник
    if day == 1:
        await send_day(chat_id, day)

        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id,
                                document='BQACAgIAAxkBAAIHO2WqblL8yWuNyOkUdJjPWF8OSR8IAAKtQAACScq5SAI-iFM30QQNNAQ', )
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice="AwACAgIAAxkBAAIVt2eNKcADInaJbScDCQMZSLtpk5NJAAJHcAAC1LppSLfHm3Srgw9aNgQ",
                             caption="🎙ВВЕДЕНИЕ.")
        photo1 = t.InputMediaPhoto(
            media="AgACAgIAAxkBAAIVs2eNJ0VGUm3HaZoOw8clm1rm6DaoAAJExDEbnLxpSuDR36O5LQbtAQADAgADcwADNgQ")
        photo2 = t.InputMediaPhoto(
            media="AgACAgIAAxkBAAIVtGeNJ0WYMkWAxnxseT_jA6DQJ18DAAJFxDEbnLxpSh861ezEd-OBAQADAgADcwADNgQ")
        await bot.send_media_group(chat_id=chat_id,
                                   message_thread_id=thread_id,
                                   media=[photo1, photo2])
        await bot.send_message(chat_id=chat_id,
                               message_thread_id=thread_id,
                               text="""Эту неделю питаемся как обычно. Без изменений. Нам нужно выяснить среднюю калорийность Вашего рациона в обычной обстановке. И только после этого делаем корректировку. Замеры нужны будут только в конце недели, при сдаче недельно отчёта.""")

        await bot.send_video(chat_id=chat_id,
                             message_thread_id=thread_id,
                             video="BAACAgIAAyEFAASUH-NYAANAZwd_NcuHpFmMpH91qEXcQvL2saAAAqhdAAJhXjFI6ThyIqDxNo42BA",
                             caption="""Сложные блюда часто заводят в тупик набором ингредиентов и вот это взвесить каждый из них ещё полбеды.

Как узнать калорийность на 100г?? Вот эти ваши БЖУ?

Все проще некуда, если проявить немного смекалки)

Смотрите видео, очень наглядно показали🤝""")
        await bot.send_video(chat_id=chat_id,
                             message_thread_id=thread_id,
                             video="BAACAgIAAxkBAAIVsWeNJvENHf8UX3DBeGkGMNSSSPiAAAJzGQAC9iyASXLK_Z6NQ5U5NgQ", )
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice="AwACAgIAAyEFAATVfKSEAAMSaXctiUZ1hTP1CDf5pPBgyUo5cu0AAiOAAAJYmZBKykm-_SsJY3A4BA",
                             caption="🎙Инструкция на первую неделю")
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # вт
    if day == 2:
        await send_day(chat_id, day)

        await bot.send_video(chat_id=chat_id,
                             message_thread_id=thread_id,
                             video="BAACAgIAAxkBAAIn72mcgDUuSPj6tR0pHI7qmGCjVTreAALvigACfaYoSU8_3rNDG6X1OgQ")

        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id,
                                document='BQACAgIAAxkBAAIHPWWqbmaGVsSobZeMi8JoDfuyZUXiAAJpQQACScq5SHN4QntjTUBjNAQ')
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice="AwACAgIAAxkBAAIWGGeOrmrbieUIydrhQcHljPKWsZEjAAJEcgAC1LppSMiO4dNu9VCyNgQ",
                             caption='''🎙АЗЫ часть 1

-Тренировки с отягощениями эффективнее кардионагрузок для сжигания жира.
-Худеть локально, частями невозможно, жир сжигается сразу по всему телу.
-Не используйте голодную диету для похудения.
-Не покупайте средства для похудения, они не работают.

ДЛЯ ПОХУДЕНИЯ НУЖНО ПОТРЕБЛЯТЬ КАЛОРИЙ МЕНЬШЕ, ЧЕМ ИХ ТРАТИШЬ либо ТРАТИТЬ ЭНЕРГИИ НАДО БОЛЬШЕ, ЧЕМ ПОЛУЧАЕШЬ.''')
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice='AwACAgIAAyEFAATVfKSEAAMYaXh-7a37KjFsKAoanBHyCO8yq5wAAiCEAAJOOphK1P5MkbjRBlk4BA',
                             caption="🎙Психология подсчета калорий на первой неделе")
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice="AwACAgIAAyEFAATkK9P-AAIBnGoVYbMFSta7iKOn4CT8DxvoIij7AALKlQACnmGISUo4i8DnOKpfOwQ",
                             caption="""Стресс 

Избыток стресса — потенциально дополнительная задержка жидкости

1.Старайся выделять время на отдых каждый день: внеси его в свой календарь, тем самым «узаконив» на него своё право. Это поможет тебе избавиться от чувства вины, которое может появляться из-за того, что ты «прокрастинируешь», пока «дела горят». 

2.В разрезе борьбы со внутренним напряжением есть две тактики: 
• начинать с мелких дел, которые легко закрываются
• начинать именно с крупных задач

3.Тренируйся. Несмотря на то, что интенсивные тренировки сами по себе вызывают кратковременный значительный скачок кортизола, они же сильнее всего снижают его ночные уровни, давая как следует выспаться и снижая общий уровень стресса

4.Используй различные техники расслабления. Слышали, знаем, мало кто делает. А они реально помогают: снижают уровень кортизола и стресса соответственно (массаж, техники глубокого дыхания и концентрации внимания на теле, занятия йогой и даже расслабляющая музыка)

5.Вообще разделяй стресс полезный и стресс вредоносный""")
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # ср
    if day == 3:
        await send_day(chat_id, day)

        # await bot.send_video(chat_id=chat_id,
        #                      message_thread_id=thread_id,
        #                      video="BAACAgIAAxkBAAIn8WmcgJVE4QHcWJGayg9Ot7tMO4_mAAJ7hwACfaYwSfOXya0CBJNUOgQ")
        await bot.send_video(chat_id=chat_id,
                             message_thread_id=thread_id,
                             video="BAACAgIAAxkBAAIvMGo33CZYSSUF8U6S5prxvzxjx9SIAAJ7hwACfaYwSfOXya0CBJNUPAQ")

        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id,
                                document='BQACAgIAAxkBAAIHP2Wqbm3dja_uThZfy9X7TZc2W4i8AAKwQgACScq5SGoevo2vKspzNAQ')
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice="AwACAgIAAxkBAAIWQWeP9Pr4Yt0_iZQXuKBEGtWVDJ3uAAIGYgACU8SASBVvEaUVxH4KNgQ",
                             caption='''🎙Азы часть 2''')

        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice='AwACAgIAAxkBAAIML2ZI8bwTzwv6sP8LYjbIubv5NbokAAIfRwACQ6uISaDef6XVQHGCNQQ')
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice="AwACAgIAAyEFAASQRQJiAAMbZ5C0AXh-Qfe0k-5Eq80wpnHfLbcAAqVHAAI1_xFIPdL7d1-Iyb82BA",
                             caption='''‼️Важно. На этой неделе кушай так, как кушала до этого.''')
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # чт
    if day == 4:
        await send_day(chat_id, day)

        await bot.send_video(chat_id=chat_id,
                             message_thread_id=thread_id,
                             video="BAACAgIAAxkBAAIvMmo33HRbwm2acrEzJWpukdnghFdNAAKnhwACfaYwSflEip8sZNN4PAQ")
        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id,
                                document='BQACAgIAAxkBAAIHQWWqbnMSEsBQ_FqhZR5p6w81a9hyAAJTPgACfxW4SDGytHiXYdiZNAQ')
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice="AwACAgIAAxkBAAIWQmeP9Pr03Z4AAY0Lpw0ZJdAoeh0p2wACJ2IAAlPEgEgOcFbiy_9l9DYE",
                             caption='''🎙Азы часть 3''')

        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # пят
    if day == 5:
        await send_day(chat_id, day)

        await bot.send_video(chat_id=chat_id,
                             message_thread_id=thread_id,
                             video="BAACAgIAAxkBAAIn9WmcgPEH4Q6mD-RiJikfz8h1OvBrAAKzhwACfaYwScT1iTwJFs9aOgQ")
        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id,
                                document='BQACAgIAAxkBAAIHQ2WqbntKJYA9rqHaBZUi1GJFnXqCAAIyQAACfxW4SAkXSEYNLCzRNAQ')
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice="AwACAgIAAxkBAAIWh2eTUjy2l1bh2bQUn5nkI-3KiZaWAAIMaAACZPmYSDiCB2hqm9T1NgQ",
                             caption='''🎙Азы часть 4

Детокс-диеты
Кофеин
Отёки''')
        await bot.send_video(chat_id=chat_id,
                             message_thread_id=thread_id,
                             video='BAACAgIAAxkBAAIL-mZI7UEwMO58maDOYSxQtLj6U71oAALdRAACQ6uQSYikdvZZIiKONQQ', )
        await bot.send_photo(chat_id=chat_id,
                             message_thread_id=thread_id,
                             photo='AgACAgIAAxkBAAIL_GZI7WI6M10Nt0WtygAB5AIuSFne7QACRN0xG8M1mEmKKApuKI1y7wEAAwIAA3MAAzUE',
                             caption='''Пример того, как выглядит таблица человека, с которым работаем более 3 месяцев. Записываем калорийность которую я высчитаю индивидуально. Далее вес и замеры.''')
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice='AwACAgIAAxkBAAIL_mZI7XBqO18M5QxK_qJlDy54p4BCAALKPQAChTKYSZ107JR9CNO4NQQ',
                             caption='''Недельный отчёт! Высылается скрин недельной калорийности. Вес и замеры делаются УТРОМ НАТОЩАК ПОСЛЕ ПОХОДА В ТУАЛЕТ!''')
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)
    # суббота
    if day == 6:
        await send_day(chat_id, day)

        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice="AwACAgIAAyEFAATVfKSEAAMkaXyDySxE7FwIYmlPkt_idTt5hGQAAjd7AAJtSKFKdXB9pQZbwG44BA",
                             caption="🎙Сценарий курса на следующие недели")

        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # вос
    if day == 7:
        await send_day(chat_id, day)

        await bot.send_video(chat_id=chat_id,
                             message_thread_id=thread_id,
                             video='BAACAgIAAxkBAAIHRWWqboS0_-rBRwOGvHZIqKlEUNndAAIUGgACX4foSODV_vy9JTl5NAQ')
        await bot.send_message(chat_id=chat_id,
                               message_thread_id=thread_id,
                               text='''Надеюсь, вы провели первую неделю в соответствии с инструкциями, это очень облегчает жизнь и вам, и нам. Так как на второй неделе жизнь начнет меняться, вы получите первые планки. Ближе к концу недели также будут первые тренировочные программы.

Задания:

1. Спокойно ждём появление планки по калориям. Большинство участников их уже получило. Не торопите, не дротируйте куратора, это экспертная ручная работа, все-таки.

Дождавшись планку - соблюдаем максимально точно (для сохнущих - не превышаем, но держимся максимально близко; набирающие - не ниже; поддержка - просто предельно близко к цифре).

На других нутриентах пока не фокусируемся.

2. С момента получения первой планки убираем алкоголь до конца потока.
ИСКЛЮЧЕНИЕ: те, кто прошел хотя бы один поток полностью.
Безалкогольное пиво/вино можно в рамках социализации, но помните про их калорийность (подробнее в п.5)

3. Ограничиваем количество приемов пищи четырьмя в день (можно меньше, но не больше), записываем в хронологическом порядке.
ИСКЛЮЧЕНИЕ: протеиновый коктейль/батончик/бананчик после тренировки. Если они есть, то приписываем его к ближайшему приему пищи.
ИСКЛЮЧЕНИЕ 2: для людей с диагнозами (гастрит, нет желчного и т.д.), им можно столько приёмов пищи сколько доктор прописал.
ИСКЛЮЧЕНИЕ 3: те, кто на массонаборе и не могут уместиться в четыре приёма + посттренировочный.

4. Убираем перекусы. Исключение: вода, бескалорийные газировки, чай/кофе.
ИСКЛЮЧЕНИЕ: чай и кофе можно с молоком (молоко - записываем в приложение). Сливки тоже можно.
ИСКЛЮЧЕНИЕ С НАТЯЖЕЧКОЙ: если вам никак без ложки сахара в чай/кофе, то добавьте. То же касается растительного молока в чай/кофе - только если без них никак. Рекомендую сахзамы и настоящее молоко все же.

5. Радикально минимизируем жидкие калории. Мы больше НЕ пьем калорийное.
ИСКЛЮЧЕНИЕ: Молоко в чай/кофе/протеиновый коктейль.
Иное молочное (кефиры/ряженки и т.д.) и супы - вместе с приемом пищи. Компоты, сладкие напитки с сахаром, пакетированные и свежевыжатые соки убираем. Смузи можно, но более предпочтительны цельные фрукты.

Все понятно? Отлично! Приступаем!
Всех обнял!

P.S. Совсем забыл. Рекомендую планировать рацион заранее. А впрочем... скоро сами всё увидите!''')

        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id,
                                document='BQACAgIAAxkBAAIHR2Wqbo2y_s5n-sSAxIVyoqFEdmNtAAJZRAACyEPhSJHoeiJSV9NBNAQ')
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice='AwACAgIAAxkBAAIMAAFmSO565B6QB2PHZxHaXH50h6q8twAC6z8AAuj_sEmHvftty32ojTUE',
                             caption='''🎙 Нюансы 2 недели''')
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice="AwACAgIAAyEFAATVfKSEAAMqaX9lhsdIjUXaFbCcGNgYGHPSR5AAAmGQAAJ6-wFIGvnin2_haK44BA",
                             caption="Дополнение про перекусы")


async def week2(chat_id, times, day, thread_id=None):
    week = 2
    # пон
    if day == 1:
        await send_day(chat_id, day)

        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id,
                                document='BQACAgIAAxkBAAINjWZu2iQLmXtuOBCUM7vO3qphfrjrAAJ6UAACpndxS_f83PuDlsurNQQ')
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice="AwACAgIAAxkBAAIW2meWSI2Pvr9xHQjrQ3eofoogdBK7AAIbYgACYuGwSLj___MtJNpKNgQ",
                             caption="""🎙Часто задаваемые вопросы""")
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice='AwACAgIAAxkBAAIMAmZI7vOBTQ1fumVETR0BUIHeAAFB9AACZ0EAAuj_uEm9vAbTiMSMaTUE',
                             caption='''СЦЕНАРИЙ №1. Калорийность в неделю от 1450 и больше.''')
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice='AwACAgIAAxkBAAIMBGZI7vlsjbFQCBONzVddMSZ6GcTmAAJtQQAC6P-4SdPQJxBXCLGGNQQ',
                             caption='''СЦЕНАРИЙ №2. Калорийность в неделю от 1350 и ниже.''')
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice='AwACAgIAAxkBAAIMimZPUOzgd3wsn3hJN337Oacv42sBAAJyQQAC6P-4Sds-oUJxH3eANQQ',
                             caption='''СЦЕНАРИЙ №3. Тебе не нужно худеть.''')
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice='AwACAgIAAxkBAAIMBmZI7v5RBoGw4I0LHwIxa13XVlVlAAJ-QQAC6P-4SaWEC2TvfqzMNQQ',
                             caption='''Идеальный сценарий для всех.''')
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # вт
    if day == 2:
        await send_day(chat_id, day)

        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id,
                                document='BQACAgIAAxkBAAIH7mW2I8ZeLYHNGWrC3pnPTVs4qkWqAAK-PAACcGGQSQ2tWa6z1D4xNAQ')
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice='AwACAgIAAyEFAASQRQJiAAMuZ5idIG639MsSLQl_Kr3WfE70pO0AAq9aAALV5dFLVREQLoqgOA42BA',
                             caption="""🎙Начни вести внутренний монолог на позитивной ноте""")
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # ср
    if day == 3:
        await send_day(chat_id, day)

        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id,
                                document='BQACAgIAAxkBAAIH5mW2It2gJV7NajUDTLNAyp49WjsfAALfSAACyEPhSA4GWClsKknINAQ')
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice='AwACAgIAAxkBAAIMCGZI743cONayUvQLgZm-xkrhI_1NAALSQAAC6MXRSUJKOyXYGAEVNQQ',
                             caption='''Начиная с этой недели, при сдаче отчета, помимо замеров/веса/скрина недельной калорийности, желательно присылать следующие пункты:
Уровень стресса за неделю по 10 бальной шкале
1- ежеминутная тревога
10- спокойна как удав
Качество сна
1-постоянно просыпаюсь, тревога и частые походы в туалет
10-сплю как младенец
Уровень голода
1-вечно голодная и хочу сорваться и вкусняшек
10-чувствую себя сыто как бочка''')
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # чт
    if day == 4:
        await send_day(chat_id, day)

        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id,
                                document='BQACAgIAAxkBAAIH6GW2IubFjHCt5q3oR0aPWkaSvpKZAAKGPAACcGGQSc_B2S-HQ6THNAQ')
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice="AwACAgIAAxkBAAIW-2eWSQiJpMS7OMTklUC6QG47EaIAA0xiAAJi4bBIkFEX4aDwO8A2BA",
                             caption='''🎙Библия диетчика: ВЕС ПАДАЕТ НЕ ЛИНЕЙНОЙ''')
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice='AwACAgIAAxkBAAIMCmZI78N3wWJVvbfTG5zylOIiHUTqAAJYPwACjMrQSUS_VeRKsZabNQQ')
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # пят
    if day == 5:
        await send_day(chat_id, day)

        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id,
                                document='BQACAgIAAxkBAAIH6mW2Iu9e7cfAwCbrU3-WSUSV19bFAAKOPAACcGGQSTYFjnKVqmVSNAQ')
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice="AwACAgIAAxkBAAIW_WeWSVOSHIV76qX8b7Q_KELmhxINAAKfYgACYuGwSMSHTmMJ6CrLNgQ",
                             caption='''🎙Причины набора веса''')
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # суб
    if day == 6:
        await send_day(chat_id, day)

        await bot.send_message(chat_id=chat_id,
                               message_thread_id=thread_id,
                               text='''Если Ваш отдых выпадает на одну из недель курса, или Вы день кушаете в не дома, или Вас пригласили на праздники и нет возможности считать...  Это видео поможет вырулить ситуацию''')
        await bot.send_message(chat_id=chat_id,
                               message_thread_id=thread_id, text='https://www.youtube.com/watch?v=xFNjJZgP38k')
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # вос
    if day == 7:
        await send_day(chat_id, day)

        await bot.send_video(chat_id=chat_id,
                             message_thread_id=thread_id,
                             video='BAACAgIAAxkBAAIH7GW2I1fXJgv9XSMZ1abcdhsx1TsBAAIDFwACWNwxSaZxN62w9T33NAQ')
        await bot.send_message(chat_id=chat_id,
                               message_thread_id=thread_id,
                               text='''Итак, вы провели первые недели на планках (кто-то больше, кто-то меньше), то есть с ограничением калоража. Кто-то осознал всю важность планирования. Многие взголоднули и загрустили. Но это только первый контакт и мы всё это поправим, т. к. появится белок.

Что такое белок, зачем он – все это будет в контенте третьей недели: нормы, важность, безопасность, почему так и т. д. 

Многие люди, за исключением тех, кто уже погружен в мир фитнеса, белок хронически недоедают (дорого, непривычно). Теперь мы будем наедать его всегда и везде, по возможности не прибегая к протеиновому порошку.

Задание:

1. Начинаем соблюдать обе планки: и по калориям, и по белку. Обе максимально близко к указанным цифрам. Угли и жиры пока как лягут, так лягут.

2. Стараемся употреблять белок примерно равными порциями. В идеале в каждом приеме пищи одна полноценная порция белка. 

3. Что такое разовая порция белка? Не менее 25 гр белка из полноценных источников (в идеале животных, либо смешанных). Минимум 25 г из животных источников (из растительных – 40). Веганы и постящиеся – от 40 г из растительных источников, взрослые (60+) от 40 г из полноценных источников.

4. Стараемся есть немного больше белка после тренировки/перед сном (оптимально для сохранения/роста мышечной массы). Если трените – чуть больше белка после силовых, чуть больше перед сном. После тренировки – не обязательно сразу, можно через 1-2 часа, но желательно 0,6 г/кг веса.
Кто тренит поздно вечером и есть не хочет – перед сном долгий источник белка. Если треня, а потом сон – пытайтесь втиснуть 0,8 г/кг между тренировкой и сном. Стараемся употреблять белок примерно равными порциями.

5. Понемногу обращаем внимание на растительность. Стараемся, чтоб с каждым приемом она была (фруктик, овощ, салатик, ягоды и т.п. – хоть что-то). На случай, если вы хотели узнать, но стеснялись спросить: гайд по запорам будет, это типично-женская история. Если вы ходите в туалет раз в пятилетку, то овсянка, сухофрукты, свекла - ваши друзья.

Ну и по традиции:  У нас всё получится, даже не сомневайтесь!''')

        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id,
                                document='BQACAgIAAxkBAAIH8GW2JCLZsgrBhJN_5jQF-YHi3N9YAAI_GAACJDTBSP1VSdtEAAET6jQE')
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice='AwACAgIAAxkBAAIMDGZI7_rekqd9gD8NPyWYm6cxelrVAALXRAACSm_xSQpfYJU3wqXONQQ',
                             caption='''С этой недели добавляем:                                                                                                                                                                                            1.Белок
2.Клетчатка 
3.Сон 
4.Шаги 
5.Вода''')


async def week3(chat_id, times, day, thread_id=None):
    week = 3
    # пон
    if day == 1:
        await send_day(chat_id, day)

        await bot.send_message(chat_id=chat_id,
                               message_thread_id=thread_id, text='https://www.youtube.com/watch?v=BaXVUuG59l0')
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice="AwACAgIAAyEFAATVfKSEAANPaYxJYDJh8m7dX3KnqUaRJ9TIsw4AAqNlAAJIY0lLCw0WQo4fFU46BA",
                             caption="🎙Без паники. Двигайся как можешь. Найти под себя стратегию. Это и есть гибкий подход")
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # вт
    if day == 2:
        await send_day(chat_id, day)

        await bot.send_message(chat_id=chat_id,
                               message_thread_id=thread_id, text='https://www.youtube.com/watch?v=j5qGrr1WwwM')
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice='AwACAgIAAxkBAAIMDmZI8DhFrNZ15ILkW_nlj2Qw1Ec2AAKYIwACMHrpSn6JQQ0Y57bwNQQ',
                             caption='''🎙 #важныйподкаст. ПЕРЕСЛУШИВАЙ ЕГО КАЖДЫЙ РАЗ, КОГДА НЕ ПОЛУЧАЕТСЯ ВЫПОЛНЯТЬ НОРМАТИВЫ НА 100%''')
        await bot.send_photo(chat_id=chat_id,
                             message_thread_id=thread_id,
                             photo='AgACAgIAAxkBAAIMEmZI8GVraj5GGoPTbYNDFBZg_q62AALv1jEbA9wRSqWqNfqph70WAQADAgADcwADNQQ')
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice='AwACAgIAAyEFAASQRQJiAANIZ6HZXHxdvkUh7FKWZ_2COhKZr8QAAlVrAAIzRwlJFs1jIxbs0gI2BA',
                             caption='''🎙 #важныйподкаст. ПЕРЕСЛУШИВАЙ ЕГО КАЖДЫЙ РАЗ, КОГДА ЦИФРА НА ВЕСАХ НАЧИНАЕТ БЕСИТЬ''')
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # ср
    if day == 3:
        await send_day(chat_id, day)

        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id,
                                document='BQACAgIAAxkBAAIH8mW2JNJ8BkbYO-sLgUMV6BvbeiiMAALETAACyEPhSLrpnvxZwsScNAQ')
        await bot.send_photo(chat_id=chat_id,
                             message_thread_id=thread_id,
                             photo="AgACAgIAAyEFAATfyQ0XAAIC6GmrGIP32zvWHbtDCfzpGLc-2P-PAALQIWsb2H3ISJJoxvbIHNQ2AQADAgADcwADOgQ")
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice="AwACAgIAAyEFAATkK9P-AAPPabFGF7vOzA4rdCrb0MGJeWfbfx8AAl-KAAJvU-lIdXReNRi_Kwk6BA",
                             caption="⬆️Дай себе еще один шанс, и потом ещё, и потом ещё")
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # чет
    if day == 4:
        await send_day(chat_id, day)

        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id,
                                document='BQACAgIAAxkBAAIH9GW2JNq7SkRiUTn49JBwDIWvVmVjAAIDQQACjjXwSIBGqGMZ7AWuNAQ')
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice="AwACAgIAAyEFAASfLOMkAANNZ-5O6RPz2Gs1Hn0VO5N9Trp9H2wAAlVzAAKbdzhLuIPrFGsfi0Q2BA",
                             caption="""🎙ПОЛЕЗНЫЕ ПРИВЫЧКИ ДЛЯ ПОПАДАНИЯ В КБЖУ

-Планирование наперёд.
-Записывайте в приложение всё и сразу.
-Повышаем сытость за счёт грамотного выбора продуктов.
-Отдавать предпочтение самостоятельно приготовленной пище.
-Если белок никак не наедается, то купите ведёрко протеина.
-Избегайте вкусняшек с утра.
-Ищите новые решения для привычных блюд.
-Вы можете позволить себе ЛЮБОЕ блюдо, но НЕ В ЛЮБОМ количестве.
-Всё приходит с опытом.""")
        await bot.send_message(chat_id=chat_id,
                               message_thread_id=thread_id,
                               text="""Как набрать белок? 

Соя.

В чистой сое от 34 до 48% белка, но так как мы видим ее в переработанном виде в тофу или веганской колбасе, то значения не такие впечатляющее. Радует то, что качество продуктов растет, и она вкусная, полезная и все более доступная. 

Курица (грудка особенно) - 31 гр. белка на 100 гр. продукта. Берем.

Самый первый вариант при диетическом или просто здоровом питании. А если ее варить/запекать и употреблять с овощами — вообще идеальный сбалансированный обед. 

Свинина и говядина (постные) - 26-29 гр. белка на 100 гр. 

Тоже варим или запекаем, чтобы сохранить соотношение белков и жиров. 

Тунец - любимый. 29% белка.

Проблема в том, что не рекомендуется есть чаще 1-2 раза в неделю, так как может накапливать ртуть. Так что не злоупотребляем. Стейки и консервы нам в помощь. 

Закончили с лидерами и переходим к уверенным хорошистам 😉 

Креветки — 24 гр. на 100 гр.

 Вкусные, безопаснее тунца, низкокалорийные. Можно есть как самостоятельное блюдо, можно добавлять в салаты, пасты, закуски. Отличный вариант. 

Фасоль — 24% белка. 

Хотя растения обычно не могут похвастаться какими-то запредельными значениями. Не прям полная замена мясу, но очень достойно и может разнообразить рацион. 

Яйца — 13 гр. белка на 100 гр.

В одном яйце среднего размера — примерно 6 гр. Без них никуда, особенно без белков. Спортсмены избегают желтков из-за большого количества жира, но нам можно и то, и другое. 

Йогурт и творог — 10 гр. и 8 гр. белка на 100 гр. соответственно.

Низкокалорийно, доступно, удобно. Особенно если нет непереносимости молочных продуктов. Выбирайте чистые продукты, без добавок и сахара. Добавляйте в салаты, выпечку и употребляйте в чистом виде.""")

        await bot.send_message(chat_id=chat_id,
                               message_thread_id=thread_id,
                               text="""Если вы привыкли есть мало белка, много жира и углеводов (90% населения так питается), то поджелудочная железа вырабатывает ферменты (вещества, которые расщепляют БЖУ) всегда в определенном соотношении, и если привыкли к углеводам и жирам, то ферменты под белки вырабатываются минимально.
⠀
Допустим, Вы резко начинаете пихать в себя белок насильно и много. Организму это не нравится, не может он резко перестроить поджелудочную так быстро. Возникает чувство тяжести и отвращения, так как протеины не усваиваются, а просто идут в туалет с затратами энергии в ЖКТ.
⠀
Значит, действовать необходимо постепенно. Добавляйте к рациону по 5-10 грамм белка в неделю. Можно начать с белков, которые максимально просто усваиваются - это яйца или сывороточный протеин.
⠀
Как наесть белок?

Если Вы весите 60 кг, то 1.8 гр белка — это около 110 гр белка. Вот примерный рацион из белковых продуктов на день:

▪️3 яйца (16 гр белка) 
▪️Филе индейки, 200 гр (46 гр белка) 
▪️Творог 5%, 200 гр (32 гр белка) 
▪️Крупы, 200 гр (20 гр белка)""")

        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # пят
    if day == 5:
        await send_day(chat_id, day)

        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice='AwACAgIAAxkBAAIMFGZI8LJ_Oppwzn2NDfTBqFLb-6CIAAI6SAAC7YkpSpkJbiMjfaYfNQQ',
                             caption='''Успех похудения состоит на:
70% от того что и сколько ты ешь.
20% активность в течении дня
10% спорт
Однако, такой подход игнорирует психологическую сторону- ПСИХОЛОГИЮ ПОХУДЕНИЯ!
Для этого, на курсе я стараюсь хоть отчасти помочь человеку в этом плане через аудио подкасты.
НЕ ОБЯЗАТЕЛЬНЫ ДЛЯ ПРОСЛУШИВАНИЯ!''')
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice='AwACAgIAAxkBAAIMFmZI8LgXNLqfmxOD9a2d6N2OIYT4AAKJRwAC7YkpSoPwZJfQl_m1NQQ',
                             caption='''🎙 #РАБОТАСГОЛОВОЙ! 
ВРЕМЯ ЖИЗНИ''')
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # суб
    if day == 6:
        await send_day(chat_id, day)

        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice='AwACAgIAAxkBAAIMGGZI8RAViV1vp0xC7Q5h4yBJQaf2AAKDQgACSm_xSTaa9DxhwA-XNQQ',
                             caption='''🎙 #МОТИВАЦИЯ:пинок №1
Любовь к плохим дням! 
1. Приспосабливайся к дискомфорту
2. Делай что можешь, с тем что имеешь, там где ты есть!
3. Люби процесс
4. Ставь важное в приоритет.''')
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # воскресенье
    if day == 7:
        await send_day(chat_id, day)

        await bot.send_video(chat_id=chat_id,
                             message_thread_id=thread_id,
                             video='BAACAgIAAxkBAAIH9mW2JWZJiukbA7EnAU5bqtB05anAAAL7HQAC1tLgSAsESfVRInPmNAQ')
        await bot.send_message(chat_id=chat_id,
                               message_thread_id=thread_id,
                               text='''Доброго воскресенья, друзья! Начинается 4 неделя, которая посвящена растительности, клетчатке и их влиянию на микрофлору. Тема обширнейшая. Если совсем коротко: микрофлора - это здоровье, ее состояние зависит от потребления клетчатки, клетчатку содержит растительность.

Задания:

1. Начинаем наедать фрукты/овощи/растительность. 600+ г в день для женщин, 800+ г в день для мужчин. Нет, это не много, а будет еще больше. Да, это очень сытно, а станет еще сытнее. Если планка маленькая, то упор на водянистые овощи - они менее калорийные.

Внимание: несмотря на то, что мы очень часто произносим слово "клетчатка", норматив выше - он именно по фруктам и некрахмалистым овощам. Он нам нужен не только для сбора минималки по клетчатке, но и для обеспечения организма витаминами и минералами, а еще для создания объема потребляемой пищи и увеличения сытости. Условно под “растительностью” мы объединяем: фрукты, некрахмалистые овощи, зелень, ягоды и грибы. А все прочие корнеплоды, зерновые и бобовые - это тоже хорошо, они потом сделают из минимума оптимум.

Нет, клетчаткой из аптеки заменить нельзя. Объема и сытости она вам не даст, большинства витаминов и минералов - тоже.
Но вполне можно дополнить(!) рацион отрубями и БАДами, особенно если у вас маленькая планка и имеются проблемы с транзитом еды от входа до выхода (если злаки и бобовые в планку не помещаются).

На перспективу: для выполнения оптимума действительно нужно подключать злаки, орехи, грибы, бобовые. Однако не всем в планку это сейчас влезает. Поэтому и выдается планка овощефруктов, которая обеспечивает минимум по клетчатке, является энергетически не плотным и объемным продуктом и дает прекрасное чувство насыщения.
Если же ваша планка позволяет вписать цельнозерновые и бобовые - делайте это смелее! Идеально - от 100 г в сыром виде и тех, и других ежедневно. Если влезает что-то одно - приоритет у зерновых культур.

Термически обработанные овощи можно.
Овощи в супах, фрукты в выпечке не считаются в норму, так как их никак не вычленить из общего блюда, считайте это бонусом, который приближает вас от минимума к оптимуму.

2. Если вы собирались тренироваться, но никак не доходили - в чате появились ссылки на тренировки для дома/зала.  Приступаем! Если тренинг не ваше, то начинайте уже думать над активным хобби, а то так и будете жить с микропланками.

3. Дома сознательно уменьшаем количество масла на сковороде до разумного минимума.
Или используем распылитель (два пшика на сковороду и готово). Либо вообще присматриваем антипригарную сковороду, либо гриль - рекомендую, очень классные штуки.

4. В заведениях просим «поменьше масла». Так выше шанс, что получится удобоваримо по калоражу.
Напоминаю: настоятельная рекомендация при питании в общепите, записывать +20% к калоражу из углеводов и жиров (метод доброго повара)

У НАС ВСЁ ПОЛУЧИТСЯ, погнали!''')

        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice="AwACAgIAAyEFAATVfKSEAANaaZIKwfhm3cmskLKpaydjUVGatm4AAnKaAALxzpFI80Vxn3-THHc6BA",
                             caption="Весь цикл похудения: диета, отдых, диета.")
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice="AwACAgIAAxkBAAIqomoJsP_aR4D4ZX0AAQ4lzoSsXxu66QACmYYAAp7CEEuGC3y13qrLwTsE",
                             caption="🎙Углубляемся в диету")


async def week4(chat_id, times, day, thread_id=None):
    week = 4
    # пон
    if day == 1:
        await send_day(chat_id, day)

        await bot.send_message(chat_id=chat_id,
                               message_thread_id=thread_id,
                               text='https://www.youtube.com/watch?v=U6DvBInp-w8')
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice="AwACAgIAAyEFAASUH-NYAANFZ6kfimwpl8u1hC3_OXRqwHoYC-EAAhFaAAIL6llIBdILI6jh_ac2BA",
                             caption="Правило ЗОЛОТОЙ СЕРЕДИНЫ.")
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # вт
    if day == 2:
        await send_day(chat_id, day)

        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id,
                                document='BQACAgIAAxkBAAIJj2XIpLIQ8_J_d8HaQqtZGhLStamOAAKtPgACawFASk91yxIAAZ3wajQE')
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice="AwACAgIAAyEFAASQRQJiAANVZ6sSFvSCQinJAAFe09wGakA4Zlz3AAIBVgAC6MLRSNssRSeOCQfWNgQ",
                             caption="🎙️История про цифру на весах")
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)
    # ср
    if day == 3:
        await send_day(chat_id, day)

        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id,
                                document='BQACAgIAAxkBAAIH-mW2JeqEzO3BUDKcd-TKqI286uC3AAL2QgACjjXwSItaknvu07QlNAQ')

        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice="AwACAgIAAyEFAATkK9P-AAP6abprxAJfiYSFCNiPIyAFdSzm3YsAApuWAAITJ9FJmb_3mjHtuVc6BA",
                             caption="Быть отличницей не обязательно. Настройтесь сразу на срывы. Они будут. НИЧЕГО СТРАШНОГО.")
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)
    # чт
    if day == 4:
        await send_day(chat_id, day)

        bot.send_voice(chat_id=chat_id,
                       message_thread_id=thread_id,
                       voice="AwACAgIAAxkBAAIqx2oJszEXzYwo3mD4Zo8JrqGhvesUAAKnjQACLeiBStRVPB_9TWUTOwQ",
                       caption="🎙Тема о растительности")
        bot.send_message(chat_id=chat_id,
                         message_thread_id=thread_id,
                         text="""Растительность: самый недооценённый суперфуд
Что мы называем растительностью?
-овощи/зелень/грибы/фрукты/ягоды/цельнозерновые.
"Пять причин добавить растительность:
1. Жить дольше. Немного цифр для убедительности: большое количество растительности в рационе связано со снижением смертности от всех причин на 13-15%

2. Не свалиться в 50 лет с инфарктом или инсультом. Болезни сердца и сосудов - главная причина смерти во всём мире. Хирурги ежедневно спасают жизни, устанавливая кардиостимуляторы, но профилактика всегда остаётся дешевле и эффективнее.
Один из ключевых факторов риска для сердечно- сосудистой системы повышение ЛПНП («плохого» холестерина). Именно он участвует в образовании атеросклеротических бляшек в сосудах. Клетчатка из еды снижает ЛПНП и общий холестерин.
Максимальное снижение рисков для сердечно- сосудистой системы
- у тех, кто съедает по 800 граммов овощей и фруктов в день.

3. Снизить риск рака. Высокое потребление клетчатки связано со снижением риска распространённых типов рака, в частности колоректального.

4. Иметь здоровый микробиом.
Микробиом не просто «хорошие» бактерии в кишечнике. Это целых 2 килограмма микроорганизмов: считай, ещё один орган. Они влияют на массу тела, метаболизм, иммунитет и даже мозг! Для поддержки разнообразия кишечного микробиома рекомендуется включать в свой рацион 30 разных растений в неделю.

5. Поддерживать нормальный вес и композицию тела. Чем больше растительности в рационе, тем легче происходит:
• насыщение и контроль аппетита;
• снижение веса и удержание результата.
Растительность в рационе не сможет на 100% застраховать тебя от рака или сердечно-сосудистых заболеваний, но может значительно снизить риски. Особенно если ты добавишь в меню не только любимые яблоки или огурцы, но и другие источники клетчатки: бобовые, злаки, семена. Если с обычной едой даже минимальные 30 граммов клетчатки не набираются, псиллиум из аптеки не идеальный, но вполне рабочий запасной вариант.

Сколько нужно съедать ежедневно, чтобы дожить до старости и не развалиться?
Овощей и фруктов: 400-500 граммов в день минимум! Больше—лучше.
Клетчатки:
• женщинам: 25 г/сут;
• мужчинам: 38 г/сут [22–24].
Вот примерный набор продуктов на день, который будет закрывать норму по клетчатке:
• 250 г малины;
• 1 средняя груша;
• 1 среднее яблоко;
• 70 г цельной овсянки;
• 160 г брокколи.
И да, большинство людей даже близко не достигают таких значений.

Внимание: если у тебя диагностирован синдром раздражённого кишечника, воспалительные заболевания желудка или кишечника, избыточный бактериальный рост, дивертикулит - такие изменения в диете обсуждай с врачом, чтобы не навредить себе.""")

        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # пт
    if day == 5:
        await send_day(chat_id, day)

        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice='AwACAgIAAxkBAAINFmZbYfX2cHLNFuMc9E1dhMih2dAxAAIYQgACq0xQSihx-pTcTIdqNQQ',
                             caption='🎙#МОТИВАЦИЯ:пинок №2')

        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice='AwACAgIAAxkBAAIqyWoJtAFWcryDA4hpqCX-GPuBYVimAAKujQACLeiBSsrAFY7JqRaWOwQ',)

        await bot.send_message(chat_id=chat_id,
                             message_thread_id=thread_id,
                             text="""Вредные советы «экспертов»:

«Фрукты-сахарная бомба. От них жир в печени».

Добавленные сахара действительно способствуют накоплению жира в печени. Но фруктоза из цельных фруктов и добавленные сахара разные вещи. Пересчитывать фрукты в ложки сахара - бессмысленно.
Цельные фрукты замедляют всасывание глюкозы за счёт клетчатки и содержат полифенолы, у которых есть потенциал в предотвращении жировой болезни печени. Поэтому цельные фрукты не повышают риск жировой болезни печени и даже могут снижать его. А ещё ими сложно переесть из-за объёма - В отличие от сока, например.
С соками ситуация иная: в них практически нет клетчатки, и они, как и любая другая жидкость, хуже насыщают. Поэтому их влияние на вес и метаболическое здоровье менее благоприятное.

«Фрукты только до 16:00».

Организму плевать, сколько показывают стрелки на часах. Энергообмен происходит 24/7, а фрукты не начинают магически откладываться в жир после определённого часа. Важен общий энергетический баланс и качество рациона, а не время приёма пищи. Хочешь фрукты вечером? Ешь. Главное, чтобы суммарно ты не переедал(а).

Где время приёма пищи может помочь, так это в контроле аппетита и насыщения. Интервальное голодание - удобный инструмент для таких целей.

«Картофель — лишние калории, крахмал и ужас»
В руководствах по питанию картофель действительно относят к «другим», «крахмалистым» овощам
с относительно высоким гликемическим индексом. Но толстеют не от картошки, а от переизбытка калорий.
В картофеле — всего 94 калории на 100 граммов. А ещё - пищевые волокна, белок, магний, фосфор, витамин В6 и больше калия на порцию, чем в любом другом овоще.

«Консервы не считаются, это не овощи»

Это 100% овощи . При консервации частично теряется витамин С: он боится нагрева. Но минералы, клетчатка и большинство витаминов остаются и даже становятся биодоступнее. Содержание пищевых волокон в консервах практически не отличается от содержания в свежих продуктах.

Подведём итог
Растительность - это:
• незаменимый компонент здорового питания и самая изученная группа продуктов, связанных со снижением смертности;
• маст-хэв, если ты худеешь;
• доступный способ поддержать микробиом и самочувствие.

Надо просто ежедневно съедать по 400-800 г разнообразных растений. Лишняя порция овощей или фруктов буквально продлевает тебе жизнь. Почему бы не добавить её уже сегодня?""")
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # сб
    if day == 6:
        await send_day(chat_id, day)

        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice='AwACAgIAAxkBAAINamZp5gS9gbBqFYYXTkPtEVDO0kgHAAIgRgACcGtZSjzyU7dv1eMHNQQ',
                             caption='''🎙#РАБОТАСГОЛОВОЙ #2

Похудеть к определенной дате''')
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # воскресенье
    if day == 7:
        await send_day(chat_id, day)

        await bot.send_video(chat_id=chat_id,
                             message_thread_id=thread_id,
                             video='BAACAgIAAxkBAAIH_GW2JtY2esjElLev8cTO6ZLwkiSQAAJZGwAC5KgxSUaTZk-_-2WYNAQ')
        await bot.send_message(chat_id=chat_id,
                               message_thread_id=thread_id,
                               text='''Всем привет! Начинаем 5ую неделю!

Пятая неделя посвящена тренингу. Даже если вы не тренируетесь – посмотрите хотя бы первые части. Мне важно, чтобы вы осознавали всю пользу.

Мне не важно, тренируетесь ли вы в силовом стиле. Было б здорово, если б тренировались хоть как-то. А уж если в силовом, то совсем хорошо!

Если вы УЖЕ тренируетесь – материал этой недели поможет выйти на новый уровень эффективности.

Задания:

1. Унифицируем первый приём пищи. Теперь завтраки (во сколько б они не случились) очень похожи друг на друга. И по макросам, и по набору продуктов.

2. РЕКОМЕНДУЮ сделать завтрак белково-жировым. Так сытнее. Это не строгое правило, возможно с третьей недели у вас там овсянка с сухофруктами;)

3. Половинка авокадо ежедневно (около 70 гр). Вписываем в рацион, наслаждаемся.

4. Навёрстываем теорию. Посмотрите и прочитайте то, что не успели.

5. Заведите трекер привычек. Туда: белок, авокадо, дальше больше.

6. РЕКОМЕНДУЮ в  дневник записывать 5 поводов себя похвалить (лучше 10). 

7. НАСТОЯТЕЛЬНО РЕКОМЕНДУЮ: Поднимаем ставки по растительности до 800+ для женщин и 1000+ для мужчин. Больше сытости, больше объема и больше пищевых волокон. Смотрим по ощущениям (некоторым может быть некомфортно со стороны ЖКТ).

Всех обнял, работаем!''')

