import asyncio

from ..database import Chat, BotBd
from ..main import bot
from ..misc.days import send_day
from ..misc.env import TgKeys

TgKeys = TgKeys()
admin_id = TgKeys.get_admin_id1()


async def week9(chat_id, times, day, thread_id=None):
    week = 9
    # понедельник
    if day == 1:
        await send_day(chat_id=chat_id, day=day)
        await bot.send_message(chat_id=chat_id,
                               message_thread_id=thread_id, text='https://www.youtube.com/watch?v=I8r64sPh8Fk')
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # вторник
    if day == 2:
        await send_day(chat_id=chat_id, day=day)
        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id, document=
                                'BQACAgIAAxkBAAIKzGX22Zf7HG1Il7DlQ0YmB97p30yzAAIKPgACXluAS1h9_ndx9VNcNAQ')
        await bot.send_message(chat_id=chat_id,
                               message_thread_id=thread_id,
                               text="""Наша жизнь – это не ЧТО, а КАК. Не что ты имеешь, а как ты проводишь время, какими действиями наполняешь каждый день. ПРОЦЕСС – это то, что создаёт результат. Когда что-то становится образом жизни, результаты становятся 
чем-то вроде контрольных точек:
⠀- О! Вес такой, как я хотела, внезапно!- О! Прошлогодние брюки болтаются, надо ушивать!- О! Работу предложили, говорят, такого специалиста давно искали... вы точно про меня?- О! 100500 рублей накопилось, как-то само…
Когда выстроен процесс, результаты случаются уже по факту и приятно удивляют, но не впечатляют. Это просто новая норма бытия.
Как к такому прийти? Мне же не хватает мотивации…
Давай-ка вспомним, что мотивация – это далеко не единственный источник топлива.
Если тебе в голову пришла мысль, что некая деятельность действительно принесёт тебе в жизни дивиденды, то градация будет примерно такая:
1. Вдохновение
Самый краткосрочный вид топлива. После фильма с Брюсом Ли многим захотелось попасть в секцию карате, но дошли немногие. Вдохновение иссякло. Всем известно, как быстро проходит вдохновение вынести мусор, помыть посуду... стоит задержаться на диване на минуту-другую, и конец.
2. Мотивация
Длится дольше, чем вдохновение, каким бы ни был её источник. Мотивационный спикер ли сподвиг купить абонемент в зал, или образ в зеркале — но ты начинаешь новую жизнь с понедельника, и действия твои наполнены энтузиазмом: учишь 
английский, бегаешь по утрам, ешь пресное/бескалорийное. От недели до месяца продержится мотивация, а затем энтузиазм иссякнет, быт заест, энергия из плюса уйдёт в минус.
3. Сила воли
Продолжение действий на силе характера. На зубах. Да, не хочется, да, устал(а), да, приболел(а), да, тело ломит. Берёшь себя за шкирку и тащишь делать то, на что с собой договорился(лась). Когда сделаешь, 
эмоциональный настрой опять временно подпрыгивает в плюс. Проблема силы воли в том, 
что она конечна. Усталость бывает даже у металла. Нет отдельной силы воли для диеты, отдельной — для спорта, отдельной —для орущего начальника, отдельной — для орущих детей. В один из дней ресурс заканчивается, и в ход идёт то, от чего стараешься держаться подальше. Например, диета сменяется срывом на ведро мороженого, бросившие курить 
жадно открывают пачку... Ну ты и так всё знаешь.
4. Дисциплина
Тебя всё ещё кидает из плюса в минус, но уже не так ярко. А ты просто делаешь. В плюс закидывает уже почаще, но он тут уже не такой радостный, как в мотивации. Ты заранее знаешь, что перепады будут. Что в понедельник спорт даётся труднее, потому что на работе аврал, в пятницу — потому что за неделю усталость накопилась. А в выходные бабушка будет испытывать твою стойкость и искушать пирожками. Но у тебя есть приоритеты, и ты вывозишь. Иногда легко, а иногда со скрипом. Жизнь вносит коррективы, но и ты сознательно вносишь свои коррективы в жизнь. и просто последовательно 
делаешь, без оглядки на хочу/не хочу. Это некое высшее «хочу». А значит — делаю.
5. Привычка
Просто делаю. Просто часть жизни. То, что раньше было хорошо, теперь просто норма. Ежедневная рутина. И эмоций в этом всём — абсолютный минимум.
— Вау! Ты ежедневно тренируешься! Так круто!
— Нет, просто норма. Больше - не могу, меньше - не
хочу.
— Вау! Наверное, трудно держать режим и диету?
— Нет. Я не мучаюсь, мне так вкусно. Захочу — съем всё что душа попросит, выпью, нажрусь в сопли, но не хочу.""")

        await bot.send_message(chat_id=chat_id,
                               message_thread_id=thread_id,
                               text="""Эмоциональные спады в основном происходят, когда внешние силы вынудили нарушить привычный ритуал. Это буквально выбивает из колеи: 
«Твоюжмать! Не попал(а) на тренировку». «Та блин! 
В командировке был(а), а там не еда, а комбикорм…»
6. Образ жизни
Или сумма укоренившихся привычек. Когда какая либо деятельность становится образом жизни, тебя уже не особо волнуют обстоятельства. Ну да, новогодние праздники. Ну поем два дня, пропущу пару тренировок.На третий день привычка сама 
погонит в зал. Когда формируется образ жизни, результаты просто случаются. Сейчас ты думаешь: «Вот буду я весить 
хх кг, и это будет невероятное счастье!». Нет - когда это случится, ты, может, даже и не заметишь, потому что цель уже другая. А может, заметишь: «О, точно, случилось». Внутри будет не дикий восторг, а чувство закономерно наступившего результата: «Ну конечно, а как ещё могло быть?»
Загоревшись идеей изменений, лучшее, что можно сделать - это спросить себя: а каким должен(на) быть я
сам(а) (а значит, и мой образ жизни), чтобы у меня было вот это (вес, пресс, дом на Мадагаскаре )? Какой жизнью мне нужно жить, чтоб вот так?
И дальше можно погружаться в процесс. Каждый, кто формировал привычки, знает, что необходимо пройти все пункты с 1 по 5. И когда иссякнет мотивация, станет тяжело. Временами будет пропадать интерес. И срывы тоже будут. Но если неуклонно возвращаться на путь и шаг за шагом топать, то неизменно придёшь в пункт назначения. 
Когда сумма привычек станет образом жизни, пункт назначения станет домом.
Я уже неоднократно говорил и повторюсь: Курс — это не про гантели и калории, это про привычки. Два/Четыре месяца — это возможность примерить новый образ жизни и вжиться в него (подогнать под фигуру, тоже новую)). 
Есть плохая новость: все шаги тебе придётся сделать самостоятельно. Ты будешь вынужден(а) ловить все эти перепады и договариваться с собой. Есть и хорошая новость: тебе не придётся идти в одиночку. К счастью, рядом с тобой будет куратор, 
который поддержит, настоит, поможет, всыпет, проконтролирует и подскажет. Ты, конечно, можешь попытаться сделать как-то по- другому. Например, пройти все этапы самостоятельно. А можешь сделать результат даже быстрее, но порадует ли он тебя? И удержишь ли? Порадует и удержишь, если это будет тем, кто ты есть и как ты 
живёшь.
Когда будет желание всё бросить, ты всегда можешь открыть этот текст и посмотреть, на каком этапе ты сейчас находишься. И, скорее всего, вместо того, чтобы сдаться, примешь решение перетерпеть и сделать ещё шаг навстречу цели. И не один, а 
столько, сколько нужно, ведь дальше - легче.""")

        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # среда
    if day == 3:
        await send_day(chat_id=chat_id, day=day)
        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id, document=
                                'BQACAgIAAxkBAAIKzmX22Z-ISZQsUY0F_CqafgLfdx8jAAINPgACXluASzNdj8fzstsdNAQ')
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # четверг
    if day == 4:
        await send_day(chat_id=chat_id, day=day)
        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id, document=
                                'BQACAgIAAxkBAAILXGX3MBAaQ9QC9XhScrYuex8-RqBIAAISPgACXluAS9YQCNprH7q2NAQ')
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # пят
    if day == 5:
        await send_day(chat_id=chat_id, day=day)
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice='AwACAgIAAxkBAAIOD2aZSXSrsyRzrZk2RI4X0yLoMgw2AALaTwAC-LjQS3Nn3W7yCT7dNQQ',
                             caption='''🎙#РАБОТАСГОЛОВОЙ #3

Крути тарелки''')
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # суб
    if day == 6:
        await send_day(chat_id=chat_id, day=day)
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # воскресенье
    if day == 7:
        await send_day(chat_id=chat_id, day=day)
        await bot.send_video(chat_id=chat_id,
                             message_thread_id=thread_id,
                             video='BAACAgIAAxkBAAIK0mX22f0GpbJ2qEmmlexNKMrqM610AAKMHQACOfMwSy3oIIt2DUmvNAQ')
        await bot.send_message(chat_id=chat_id,
                               message_thread_id=thread_id, text='''Десятая неделя! Юхуху!

10 и 11 неделя будут посвящены жирам.

Чтобы вам было понятнее: не в количестве жиров проблема, а в их качестве. Вот вопрос качества как раз и относится к лекционному материалу, и в случае жиров копать приходится глубокоооо.

Задание недели. Оообязательное!
Теперь мы вписываем в рацион яйца (или желтки). Святой минимум для всех - 4 яйца (желтка) в неделю.
Для людей без выявленных нарушений липидного профиля, спортивным, активным, беременным и кормящим - столько, сколько любовь к яйцам позволяет (то есть - МОЖНО БОЛЬШЕ, но не менее 4х в неделю). Если не любите яйца/аллергия и в вашем рационе стабильно присутствует печень, кальмары, креветки - можно и вовсе обойтись без яиц

Для людей с нарушениями липидного профиля средней тяжести (ЛПНП выше 3, но ниже 4,9 ммоль/л) и диабетиков (любого типа), мы рекомендуем ограничиться 7 шт в неделю (или 1 яйцо в день). По-прежнему, основной совет здесь - худеть и повышать активность. Исключение продуктов - это потенциальный бонус, а не главная стратегия.

Возрастным здоровым участникам (65+) и лакто-ово вегетарианцам (не потребляющим рыбу и морепродукты) рекомендуем от 2-х яиц/желтков в день.
Людям с серьезным уровнем диагностированной дислипидемии (когда ЛПНП выше 4,9 ммоль/л) и гиперреспондеров (людей чувствительных к пищевому холестерину), рекомендуется:
- минимизировать жиры животного происхождения
- ограничить яйца/желтки до 4х в неделю
- из морепродуктов отдать предпочтение мидиям, осьминогам и устрицам, как содержащим минимум холестерина. Креветки, как холестеринсодержащие, ограничить одной порцией в неделю (25 гр белка из них = около 200 г креветок). Исключить/минимизировать кальмаров и печень всех видов.
Обратите внимание, речь не об общем уровне холестерина, а об уровне ЛПНП!

В исследованиях и рекомендациях про яйца, всегда фигурируют штуки. Одно яйцо в данном случае условно = 50 г
Так как мы признаём и яйца в штуках, и в граммах, вот ориентир по весу различных категорий яиц без скорлупы:
С2 (среднее) 40-50 г
С1 (большое) 50-59 г
С0 (очень большое) 60-68 г

Зачем мы внедряем их в рацион:
-Желтки богаты витаминами группы В, и содержат большое количество всех известных минералов.
-Имеют полноценный аминокислотный профиль
-Содержат антиоксиданты с установленной пользой для здоровья
-Почти идеальный профиль жирных кислот и один из источников холина
-Также желтки содержат холестерин, при низком содержании насыщенных жиров.
''')


async def week10(chat_id, times, day, thread_id=None):
    week = 10
    # понедельник
    if day == 1:
        await send_day(chat_id=chat_id, day=day)
        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id,
                                document='BQACAgIAAxkBAAIK1GX22lku3E5VmPMZW5WvFIF48SlEAAIVPgACXluASzP8W-xdWGfVNAQ')
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # вторник
    if day == 2:
        await send_day(chat_id=chat_id, day=day)
        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id, document=
                                'BQACAgIAAxkBAAIK1mX22l7oocp-4wa6xrC5QNX6vDwCAAIbPgACXluAS_qRMW-Kxz8YNAQ')
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # среда
    if day == 3:
        await send_day(chat_id=chat_id, day=day)
        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id, document=
                                'BQACAgIAAxkBAAIK2GX22mT-F_Ug-8GAh9f1OYGSWTOXAAIePgACXluASz-sZlTEnpTQNAQ')
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # четверг
    if day == 4:
        await send_day(chat_id=chat_id, day=day)
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # пятница
    if day == 5:
        await send_day(chat_id=chat_id, day=day)
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # суббота
    if day == 6:
        await send_day(chat_id=chat_id, day=day)
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # воскресенье
    if day == 7:
        await send_day(chat_id=chat_id, day=day)
        await bot.send_message(chat_id=chat_id,
                               message_thread_id=thread_id, text='''Всем привет! 11ая неделя на низком старте, погнали!

ЗАДАНИЕ ОБЯЗАТЕЛЬНОЕ:
Начинаем наедать Омега-3.
1. НЕ РЕКОМЕНДУЮ, но допускаю: из капсулированного рыбьего жира.
1,8-3 гр EPA+DHA в сутки (эти значения смотрим на банке, скорее всего это 6-10 капсул, разбиваем на 2-3 приёма или как удобно).
Для веганов - есть капсулы из масла водорослей algae. Нет, льняное не подойдет. И прочее, содержащее альфа-линоленовую кислоту (ALA) тоже. Нас интересует только DHA/EPA, конвертация в них из ALA просто никакая.
2. НАСТОЯТЕЛЬНО РЕКОМЕНДУЮ 450-700 гр жирной рыбы В НЕДЕЛЮ. По верхнему краю потребления омеги находятся все активные и особенно спортивные. По нижнему все пассивные.


Источники:
Жирная богатая омега-3: лосось атлантический и тихоокеанский, семга, скумбрия, макрель, сельдь атлантическая, сардина, сиг, кижуч дикий, форель, горбуша, нерка, чавыча, анчоусы. В том числе консервированная.
ИЛИ 80-140 гр печени трески в неделю, в таком случае иную печень рекомендуем исключить из рациона. 80 г печени трески покроет недельную потребность в Омега-3 у обычного человека (1,8 г в день), а 140 г - у спортивного и активного (3 г в день).
Беременным (особенно первый триместр) и детям - любые виды рыбьей печени мы рекомендуем исключить из рациона в виду огромного количества в ней витамина А. При избытке он накапливается в организме и может оказать гепатотоксические и тератогенные эффекты. Для беременных это угроза патологий развития плода, а дети более чувствительны к интоксикации витамином А по сравнению со взрослыми.

Жирная рыба в виде консервов, потребляемая с костями (сардина, шпроты, анчоусы, горбуша) - закрывает сразу и кальций, и омегу-3. 220 г восполнят суточный норматив по кальцию и половину/треть недельного по омеге (зависит от вашей персональной планки). Отлично, как ни крути!
Другие источники

- Икра черная и красная 150-250 г в неделю.
- Икра и молоки других рыб - трески, щуки, мойвы - да. Но в количестве 400 г в неделю.
- Печень минтая или других рыб? Не подойдет. Так как содержание омег там низкое. А калорийность и количество витамина А - высокое. Что может привести к выпадению из дефицита или переизбытку витамина А. Поэтому только печень трески.
- Есть менее богатые омегой источники - сибас, мидии, устрицы, кальмары. Чтобы набрать норму из них, их нужно есть килограммами. Поэтому рекомендую опереться на более содержательные источники Омега-3, а эти считать приятным бонусом.
Если вам интересно, достаточно ли вы потребляете Омега-3 - можно сдать анализ на омега-3 индекс и посмотреть насколько близко значение к оптимуму (от 8% и выше).

На этом все.
У нас всё получится, даже не сомневайтесь!''')


async def week11(chat_id, times, day, thread_id=None):
    week = 11
    # понедельник
    if day == 1:
        await send_day(chat_id=chat_id, day=day)
        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id, document=
                                'BQACAgIAAxkBAAIK2mX221qOXgTXVrH-KL2TOOYsGNOWAAImPgACXluAS3dp8Ixoap4sNAQ')
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # вторник
    if day == 2:
        await send_day(chat_id=chat_id, day=day)
        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id, document=
                                'BQACAgIAAxkBAAIK3GX222B-3lGcqK08pEWSEGASJZDcAAInPgACXluAS6zKzGqF5Z1XNAQ')
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # среда
    if day == 3:
        await send_day(chat_id=chat_id, day=day)
        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id, document=
                                'BQACAgIAAxkBAAIK3mX222Z_0mzMRd-tQRk74SFEVLKeAAIrPgACXluAS74HkkqVjHXoNAQ')
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # чтв
    if day == 4:
        await send_day(chat_id=chat_id, day=day)
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # пят
    if day == 5:
        await send_day(chat_id=chat_id, day=day)
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice='AwACAgIAAxkBAAIOyGac8vOQpPRKgTzt67BAe7d3LbWtAAK8RgACYauBSEL9wR9QPGfINQQ',
                             caption='''🎙#РАБОТАСГОЛОВОЙ #4

Жертвы худеющего.''')
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # суб
    if day == 6:
        await send_day(chat_id=chat_id, day=day)
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # воскресенье
    if day == 7:
        await send_day(chat_id=chat_id, day=day)
        await bot.send_video(chat_id=chat_id,
                             message_thread_id=thread_id,
                             video='BAACAgIAAxkBAAIK4GX22_ayZWZiQoAp8R11jxNvRL9YAAKTGgACOfM4S2Uwp4A8O7RNNAQ')
        await bot.send_message(chat_id=chat_id,
                               message_thread_id=thread_id, text='''Всем привет! Начинаем 12ую неделю!


В течение следующих двух недель вас ожидают увлекательные разборы мифологии, теперь уже предметно о красном мясе, о молочке, о кофеине и энергетиках и о глютене/зерновых.

А вот что касается заданий, то обязательных уже не будет или почти не будет. Мне было очень важно втиснуть все обязательные (такие, чтоб прям на всю жизнь!) в первые три месяца, оставшийся месяц на то, чтобы их окончательно разносить и встроить.

Поэтому! :

ТО ЛИ ЗАДАНИЕ, ТО ЛИ РЕКОМЕНДАЦИЯ:

Настоятельно рекомендую (скорее всего не сейчас, а когда калории подрастут):

- Оливки/оливковое масло (extra virgin), от 15 мл. В исследованиях явный выраженный эффект от 40 мл в день. В отличии от многих других продуктов, оливковое масло обладает независимым положительным эффектом, даже если его выжать из оливок.

- Стараемся добавить в рацион от 30 гр лесных орехов ежедневно (фундук, грецкий, миндаль и т.д.), оптимум от 60-ти в день и более (особенно, если есть проблемы с холестерином и хочется снизить ЛПНП). НЕ арахис! С арахисом порядок, просто он относится к бобовым и не несет всех ореховых преимуществ.

- Шоколад черный от 50 г в неделю, максимум пользы на уровне 100 г. Чернее = лучше, но не мракобесим. Исследования разнятся, есть и о пользе черного от 10+ г в день. Под черным имеем в виду 70+, лучше 75+ % Да, вы не ослышались, шоколад очень полезен для сердечно-сосудистой, несмотря на количество насыщенных жиров, при этом он содержит большое количество полифенолов, что делает из него более чем полезный, хотя и калорийный, продукт.

Если вы очень активный спортик или человек, склонный к железодефицитам, то вам в качестве дополнительного источника железа, можно внедрить в рацион на регулярной основе следующие продукты:

- В неделю 2 порции печени + 200-300 г сердечек (или почек, если употребляете) Но помним про ограничения: если печень рыбы, то максимум 140 г в неделю.
- Морепродукты от 2-3х порций в неделю, можно хоть каждый день, верхнего лимита нет. Предпочтение отдавать мидиям, устрицам, улиткам и прочим моллюскам (особенно каракатицам и осьминогам). Креветки и кальмары тут, увы, не лучший источник.
- Горький (темный) шоколад или какао-порошок. Подойдут также какао-бобы. 100 г в неделю, но следите за тем, чтобы не выпасть из планки по калориям.

Всех обнял и пожелал бодрейшей недельки!''')


async def week12(chat_id, times, day, thread_id=None):
    week = 12
    # понедельник
    if day == 1:
        await send_day(chat_id=chat_id, day=day)
        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id, document=
                                'BQACAgIAAxkBAAIK4mX23CDkE-NF3u6A7sj_uHA-Uc35AAIxPgACXluAS9sZEWq0zsVcNAQ')
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # вторник
    if day == 2:
        await send_day(chat_id=chat_id, day=day)
        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id, document=
                                'BQACAgIAAxkBAAIK5GX23CZlavzI_apBqcyTqXdl8DECAAIzPgACXluAS_hbCjy6f6J1NAQ')
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # среда
    if day == 3:
        await send_day(chat_id=chat_id, day=day)
        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id, document=
                                'BQACAgIAAxkBAAIK5mX23CusiGLGq-tuLIlvMNlL-AekAAI2PgACXluASz0uOYdaPG4TNAQ')
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # четверг
    if day == 4:
        await send_day(chat_id=chat_id, day=day)
        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id, document=
                                'BQACAgIAAxkBAAIK6GX23DCXLGBgp7t697wRA7oXbRSfAAI8PgACXluAS0ziCvwVmniVNAQ')
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # пят
    if day == 5:
        await send_day(chat_id=chat_id, day=day)
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice='AwACAgIAAxkBAAIOymac81O4fJ9zyW360RGcTmN5Ziq4AAI6RQACXSu4SLeCOHvvWDRdNQQ',
                             caption='''🎙 #РАБОТАСГОЛОВОЙ #5. Столпы...''')
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # суб
    if day == 6:
        await send_day(chat_id=chat_id, day=day)
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # воскресенье
    if day == 7:
        await send_day(chat_id=chat_id, day=day)
        await bot.send_video(chat_id=chat_id,
                             message_thread_id=thread_id,
                             video='BAACAgIAAxkBAAILEGX24WHpH7hKg_XDNm311gaMIVdtAALnGAACpxGBS5JM-j42j-NENAQ')
        await bot.send_message(chat_id=chat_id,
                               message_thread_id=thread_id, text='''13-ая неделя! Начало четвертого месяца: ах, как летит время! Вы уже такие большие!

ЗАДАНИЯ: а нет их. И больше не будет. Все прошлые рекомендации «разнашиваем» еще в течение месяца.
Из рекомендательного:
Если ваша планка позволяет - старайтесь ежедневно вписывать в рацион цельнозерновые и бобовые. От 100 г и тех, и других в сухом виде. Если планка позволяет вписать что-то одно - приоритет будет у цельнозерновых.
При добавлении бобовых в рацион помним, что у людей с непереносимостью FODMAP продуктов они могут провоцировать “эффекты”. Тут только экспериментировать с видами и дозой в рационе.

Что относим к цельнозерновым: цельные крупы (гречка, перловка/ячмень, овес, пшено, бурый рис, пшеница/полба), хлопья из всех этих круп, булгур, кускус, полента (кукурузная крупа), цельное зерно кукурузы (в заморозке например), амарант, киноа, семена чиа и прочие заморские зерна по цене золота))

Что относим к бобовым: фасоль всех видов - не стручки, а именно зрелые формы, горох зрелый (сушеный), чечевица, нут, арахис, маш зеленый и черный (урд), бобы адзуки, соевые бобы. 

И да, манка и белый рис не подходят. С ними все в порядке, ничего криминального, но и клетчатки там нет.

У нас всё получится, даже не сомневайтесь!''')
