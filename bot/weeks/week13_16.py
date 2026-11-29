import asyncio

from ..database import Chat, BotBd
from ..main import bot
from ..misc.days import send_day
from ..misc.env import TgKeys

tg_keys = TgKeys()
admin_id = tg_keys.get_admin_id1()


async def week13(chat_id, times, day, thread_id=None):
    week = 13
    # понедельник
    if day == 1:
        await send_day(chat_id=chat_id, day=day)
        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id,
                                document='BQACAgIAAxkBAAIK6mX23SWNjP4I7NX4L6wSWKkalhqmAAI9PgACXluAS1q1nmdiniUfNAQ')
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
                                'BQACAgIAAxkBAAIK7GX23Umsrl05dPv2XuWB_7jfPXztAAI-PgACXluAS__AT1e69zaUNAQ')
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
                                'BQACAgIAAxkBAAIK7mX23VPQV8gw-mhIDLK76xZXPrf2AAI_PgACXluAS-oeLz1aFGKnNAQ')
        day += 1
        if chat_id != admin_id:
            bd = BotBd()
            chat = Chat(week, day, chat_id, thread_id=thread_id)
            await bd.insert(chat)
            await bd.close()
        await asyncio.sleep(times)

    # чет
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
                             voice='AwACAgIAAxkBAAIOzGac85MKh6uhjpZ-BDbMDqjKJ9P-AAJoTwAC7zoQSf1pAlGtgjqHNQQ',
                             caption='🎙#РАБОТАСГОЛОВОЙ №6. Дисциплина-это одна из высших форм любви к себе.'
                                     ' Это способность отказываться от мгновенных удовольствий ради более значимой'
                                     ' награды в будущем.')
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
                             video='BAACAgIAAxkBAAIK8GX23a-qlVCFkGIvUAABdlqiqvrboAACzRwAApOcwEuX7VGzFmPCyTQE')
        await bot.send_message(chat_id=chat_id,
                               message_thread_id=thread_id, text='''14-я неделя. Сон, стресс, шок и трепет))

Итак, у нас с вами осталась одна неделя сушки (если вы на сушке) и далее быть выходу на поддержку. Это я вас понемногу морально готовлю)) Но видео смотрите обязательно - там много важного.
Кто уже волнуется заранее, не волнуйтесь  - это вредно)) Кстати это стресс, а о нем я как раз говорю дальше)

Далее у нас беседа о влиянии стресса и недосыпа на производительность и здоровье, я привожу личный опыт и опыт самых разных людей.
Вообще тема  найинтереснейшая. Из всех записанных мной лекций - вот эти самые любимые лично мной.

Напомню, все задания отныне носят рекомендательный характер. НЕ обязательный.
Потому как поручить "спать не менее 8 часов" хорошо, но кто выполнит))

Итого, на 14й неделе:

1. Определите ваш хронотип. Вспомните, в какое время вам было комфортно просыпаться и засыпать в отпуске, или на карантине. Это поможет определиться с хронотипом и далее поразмыслить о том, как бы его прикрутить к солнечному и социальному времени. Не факт, что это удастся совместить с работой, но хотя бы перестанете мучиться от того, что не хочется вставать в пять утра и сворачивать горы.
2. Сон НЕ МЕНЕЕ 6 часов в день. 7-8 оптимум. 9 - тем кто тренит по два раза в день или  впахивает физически. Свыше 9-и - это скорее всего когда мы отсыпаем обратно задолженность. И помните, что засыпание тоже занимает время!
3. Возможности «вздремнуть», чтобы добрать до суточного оптимума приветствуются''')

        await bot.send_message(chat_id=chat_id,
                               message_thread_id=thread_id, text='''Некоторые участники с низкими планками пишут, что невозможно втиснуть наши рекомендации в минимумы. Более чем возможно! 

Тонкости:

- Не влезают самые "дорогостоящие" рекомендации с минимальным использованием польза/калории: оливковое масло, орехи, шоколад. Чем выше планка, тем больше возможности их добавить.

- Если вы НЕ женщина на 1200, то все что сверху - это уже "добавить интересного". А вопрос "насколько интересного" и "насколько много интересного" зависит уже от ваших планок.

- Ваши планки, в свою очередь - от образа жизни и активности. Мы ниже 1200 и не проваливаем (за редким исключением), а начинаем настойчиво рекомендовать что? Правильно - активность.

- Курс закончится, последует выход на поддержку, и калории вырастут. Следите за логикой: те, кто изначально активен и маложирен, получают небольшие дефициты и плавно улучшают форму на фоне пищевого разнообразия, их поддержка будет повыше, но не радикально. Те, у кого % жира высокого уровня, получают временный голодомор, но в итоге вернутся к более чем достойному и сытному уровню.

- Не всё "интересное" является бесполезным. У вас, например, вырастет доля фруктов, каши/крупы (оптимум по клетчатке) и т.д. и т.п. Почти каждый продукт «для души» все равно содержит нечто полезное, пусть и не в радикальных количествах. Но он вносит вклад в то, чтобы минимумы сделать оптимумами.

- В любом случае, продолжайте "набивать руку". Вы можете проходить диетические периоды более чем достойно с точки зрения удовлетворения потребностей по микронутриентам.

- Те кто на наборе - то же самое. Набирайте минимумы рекомендаций, а далее уже впишите более вкусную и энергетически ёмкую пищу.''')


async def week14(chat_id, times, day, thread_id=None):
    week = 14
    # понедельник
    if day == 1:
        await send_day(chat_id=chat_id, day=day)
        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id,
                                document='BQACAgIAAxkBAAIK8mX23hmU7cN7DUqSBr3IFPhs_nxnAAJAPgACXluAS7F0qwYLFXaKNAQ')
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
                                'BQACAgIAAxkBAAIK9GX23h4qMfMb3Kt6JceYv8FTbvVXAAJBPgACXluAS9AoFgPQwkm-NAQ')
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
                                'BQACAgIAAxkBAAIK9mX23iR9B_XgUZ7tc8jVtEUFb_L4AAJCPgACXluASz0U6r3i1g9RNAQ')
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
                                'BQACAgIAAxkBAAIK-GX23ipE0ESen32vh-ShLelbiG98AAJDPgACXluAS-BgkhZHp-hENAQ')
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
                             video='BAACAgIAAxkBAAIK-mX23nkw08Wl5kp9s3ut3GZw_rTaAALKHAACxY4QSCK0uJk8R2jkNAQ')
        await bot.send_message(chat_id=chat_id,
                               message_thread_id=thread_id, text='''Люди склонны считать поддержку какой-то пустой тратой времени: мол и не худеешь, и не набираешь. И опять путают количество с качеством. А по факту, поддержка = жизнь = удержание себя в форме = научение себя жить на нормальном калораже и без качель = возможность перестать голодать и непрерывно думать о еде.

Еще на поддержке прекрасное самочувствие, отлично идут силовые, мягко качественно прирастает мышечная ткань, приходят в порядок гормоны ответственные за обменные процессы, поднимается либидо и активность. Не загоняйте себя ради иллюзорных килограммов к виртуальной дате. Делайте хорошо, размеренно, уверенно, достигайте неотвратимо и навсегда.

Рекомендую то, что описано выше, крутить в голове, просматривая лекции про удержание результата.

Всех обнял! И до встречи!''')
        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id,
                                document='BQACAgIAAxkBAAIK_GX23svSuBIdTBwUaK4TMDlja5l8AAKyOgACF0lZSeUqoOM5gmJ1NAQ')


async def week15(chat_id, times, day, thread_id=None):
    week = 15
    # понедельник
    if day == 1:
        await send_day(chat_id=chat_id, day=day)
        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id,
                                document='BQACAgIAAxkBAAIK_mX23wS75pIkysxG9j3qmp1Ruq71AAJOPgACXluAS708GFa2o3qiNAQ')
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
                                'BQACAgIAAxkBAAILAAFl9t8LQpXg12YsRFEw5OKK_nl_3wACTz4AAl5bgEsXuJXMP4LmiDQE')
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
                                'BQACAgIAAxkBAAILAmX23xTN8Dg3lx4N2lC1XJQi75KyAAJSPgACXluASx2wbcg-wI5dNAQ')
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
                                'BQACAgIAAxkBAAILBGX23xmBNX7U0NXTiiJTQWlcC62-AAJTPgACXluAS_nkRMCePb_zNAQ')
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
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice='AwACAgIAAxkBAAIOzmac8_tsDD3kLLFgl24iWckgOn_-AALQRQACMOeQSd1z4YZ85VykNQQ',
                             caption='🎙#РАБОТАСГОЛОВОЙ №7 Быстрый результат или результат навсегда. '
                                     'Успех-это постоянный процесс.')
        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id, document=
                                'BQACAgIAAxkBAAILBmX23yZDC6e0mgb2E4tC72ytuUCFAAJUPgACXluAS1Hl2zZGXNgqNAQ')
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
        await bot.send_voice(chat_id=chat_id,
                             message_thread_id=thread_id,
                             voice='AwACAgIAAxkBAAIO0Gac9EmxklSGki1fuWqKSGgtnO6uAAI4QQAC_t2gSQfagio3l12yNQQ',
                             caption='🎙#РАБОТАСГОЛОВОЙ №8. Страховка. Ты страхуешься в жизни так, будто ждёшь,'
                                     ' когда во всём городе загорится зелёный свет и только тогда поедешь.'
                                     ' Это так не работает. Каждый перекрёсток преодолевается.')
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
                             video='BAACAgIAAxkBAAILCGX234oLvXb877fzI_yXtrfyDaGNAAINIwAC2t9gSCwfSS0g9W5CNAQ')
        await bot.send_message(chat_id=chat_id,
                               message_thread_id=thread_id, text='''Тема недели: вода / витамины / минералы.

Что можно посоветовать (ведь обязательных пунктов уже нет):

1. Обращайте внимание на цвет мочи. Это самый объективный фактор оценки питьевого режима. В целом, лучше пить немного больше.
2. Соль не враг, солите по вкусу. Исключение: если вы очень пассивный товарищ и у вас нулевое следование остальным рекомендациям курса + гипертония.
3. Не забывайте наедать растительность. Это поможет соблюсти баланс в паре натрий-калий.
4. Сбалансированный рацион позволяет наесть все витамины и минералы в максимально биодоступных формах. БАДы в большинстве своём не нужны, если рацион выстроен (именно этим мы здесь и занимались первые три месяца))
5. Оценка уровня витамина Д в вашем организме и что с этим делать:
- Если вы живете ниже 37 параллели и проводите свыше часа в неделю на солнце, то риск дефицита минимален. То же касается тех, кто стабильно и долгосрочно потребляет 600-800 МЕ в день с витаминами/минералами.
- Учитывая, что большинство участников курса не попадают под эти критерии, рекомендую сдать анализ на витамин Д в сыворотке 25(ОН)D чтобы адекватно оценить уровень
- В случае дефицита, компенсируем его БАДами (до 10000 единиц в день, ежеквартально пересдавая)
- В случае отсутствия возможности регулярной сдачи, ограничиваемся 4000 единиц в день
- Альтернатива в летнее время: проводить время на солнце. 2-3 раза в неделю, ближе к полудню, минут 10-15 (в зависимости от вашего типа кожи) и с 40% и более открытой поверхности тела (это примерно как “без футболки”). В зимнее время, скорее всего придется все равно добавлять из БАДов.

Всех обнял! И до встречи!''')


async def week16(chat_id, times, day, thread_id=None):
    week = 16
    # понедельник
    if day == 1:
        await send_day(chat_id=chat_id, day=day)
        await bot.send_document(chat_id=chat_id,
                                message_thread_id=thread_id,
                                document='BQACAgIAAxkBAAILCmX24Nzyf79pJe1HiOAPW4GgAn6qAAJrHQACejIhSs27F0gojIuqNAQ')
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
                                'BQACAgIAAxkBAAILDGX24OU-QBRsLAlfWrDLE4rm9ft9AAL5PwACNgVgSfCPG6PaFxOlNAQ')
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
        await bot.send_video(chat_id=chat_id,
                             message_thread_id=thread_id, video=
                             'BAACAgIAAxkBAAILDmX24SZLfLGXbaPMOFg3o3Yea96QAAIGIQAClMSxSAujvZUPMExQNAQ')
