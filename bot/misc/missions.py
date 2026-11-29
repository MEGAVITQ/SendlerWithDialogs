send_morning = {
    1 : "С добрым утром! Просыпайся!",
    2 : "Просыпайся, соня!",
    3 : "Новый день, новые задания. Подъем!",
    4 : "Пора вставать, работа сама себя не сделает.",
    5 : "По-моему тебе вставать. А ну-ка встал!",
    6 : "А ну давай вставай. У тебя тут куча не выполненной работы. И неважно, что суббота.",
    7 : "Адекватные люди по воскресеньям только и работают. Поднимайся!",
    "mission": "Приветствие",
    "more": """

Поприветсвуй же меня.""",
    "weekdays_time": "03:40",
    "weekends_time": "07:00",
}

ants = {
    "mission" : "Налить воды муравьям",
    "more" : """
    
Налить в камеру 0.5 миллилитра воды и добавить воды в пробирку, если надо то и покормить.""",
    "second_step" : None,
    "weekdays_time" : "17:00",
    "weekends_time" : "17:00",
}

fish_second_step = {
    "mission" : 'Включить фильтр рыбкам',
    "more" : '''
2) этап 2:
    - включить фильтр и подачу воздуха.
    ''',
    "second_step" : None,
    "dates" : None,
    "weekdays_time" : None,
    "weekends_time" : None
}

fish = {
    "mission": 'Покормить рыбок',
    "more": '''

Миcсия состоит из 2-ух этапов:

1) этап 1:
    - включить рыбкам свет;
    - выключить фильтр и подачу воздуха;
    - закинуть корм в аквариум.

Уже после выполнения первого этапа нажимай кнопку выполнено. Через 10 мин я пришлю тебе напоминание о 2-ом этапе.

<i>2) этап 2:
    - включить фильтр и подачу воздуха (через 10 мин после выключения).</i>
    ''',
    "second_step": "fish",
    "dates" : None,
    "weekdays_time" : "03:40",
    "weekends_time" : "07:00"
}

fish_evening = {
    "mission" : 'Выключить свет у рыбок',
    "more" : '''
    
- выключить свет у рыбок.''',
    "second_step" : None,
    "dates" : None,
    "weekdays_time" : "15:00",
    "weekends_time" : "15:00"
}

koren_flower_second_step = {
    "mission" : 'Вылить воду из цветка',
    "more" : '''
    
2) этап 2:
    - слить воду из цветка с корнями и отнести обратно в мамину комнату.''',
    "second_step" : None,
    "weekdays_time" : None,
    "weekends_time" : None
}


flowers_tuesday = {
    "mission" : 'Полить цветы',
    "more" : '''
Миcсия:
    - полить 5 цветков на стеклопакете на кухне;
''',
    "dates" : None,
    "weekdays_time" : "17:30",
    "weekends_time" : "17:30"
}

flowers_friday = {
    "mission" : 'Полить цветы',
    "more" : '''
Миcсия:
1) этап 1:
    - залить цветок с корнями у мамы в комнате водой комнатной температуры;
    - 4 спящих;
    - полить 5 цветков на стеклопакете на кухне;
Уже после выполнения первого этапа нажимай кнопку выполнено. Через 30 мин я пришлю тебе напоминание о 2-ом этапе.

2) этап 2:
    - слить воду из цветка с корнями и отнести обратно в мамину комнату.''',
    "second_step" : "koren_flower",
    "dates" : None,
    "weekdays_time" : "17:30",
    "weekends_time" : "17:30"
}



gotoless = {
    "mission" : 'Все проверить перед выходом в уник',
    "more" : '''
    
проверь перед уходом в уник следующие веши:
    - воду;
    - свет дома;
    - включенность фильтров у рыбок;
    - закрытость двери.''',
    "second_step" : None,
    "dates" : None,
    "weekdays_time" : "04:00",
    "weekends_time" : "04:00"
}

laundry_2step = {
    "mission" : 'Развесить стирку',
    "more" : '''
2-ой этап миссии "Стирка одежды":
    - переложи одежду из барабана в тазик;
    - развесь одежду.''',
    "second_step" :None,
    "dates" : None,
    "weekdays_time" : None,
    "weekends_time" : None
}

laundry = {
    "mission" : 'Стирка одежды',
    "more" : '''
    
миссия состоит из 2 этапов:
1) этап 1:
    - забрось таблетку в барабан (пустой);
    - забрось одежду;
    - программа быстро 30, температура 30 градусов, отжим 1200, и кнопка полоскание+ и интенсивная;
    - запускай!

2-ой этап описан в следующем задании''',
    "second_step" : "laundry",
    "dates" : None,
    "weekdays_time" : "16:00",
    "weekends_time" : "16:00"
}

cloth = {
    "mission" : 'Подготовить одежду к унику',
    "more" : '''

повесь себе на стойку одежду в уник''',
    "second_step" : None,
    "dates" : None,
    "weekdays_time" : "17:30",
    "weekends_time" : "17:30"
    }

close_window_small_balcony={
 "mission": 'Закрыть окно на балконе',
    "more": '''

Закрой окно на балконе через 30 минут после открытия''',
    "second_step": None,
    "dates" : None,
    "weekdays_time" : None,
    "weekends_time" : None
}

open_window_small_balcony = {
    "mission": 'Проветрить маленький балкончик',
    "more": '''

тебе нужно проветрить маленький балкон:
    - открой окно на балконе и жми выполнить.
    Через 30 мин пришлю уведомление о закрытии балкона''',
    "second_step": "small_balcony",
    "dates" : None,
    "weekdays_time" : None,
    "weekends_time" : "18:00"
}


# каждое воскресенье в 16:00 UTC
chemistry_for_fishes = {
    "mission": 'Залить химию рыбкам',
    "more": '''
    
Залить химию в аквариум 1 крышку + добавить воды из левого краника 1-2 литра''',
    "second_step": None,
    "dates" : None,
    "weekdays_time" : None,
    "weekends_time" : "16:00"
}


monday = [send_morning, fish, fish_second_step, gotoless, fish_evening]
tuesday = [send_morning, fish, fish_second_step,gotoless, fish_evening, flowers_tuesday]
wednesday = [send_morning, fish, fish_second_step, gotoless, fish_evening, ants]
thursday = [send_morning, fish, fish_second_step, gotoless, fish_evening]
friday = [send_morning, fish, fish_second_step, gotoless, fish_evening, flowers_friday, koren_flower_second_step]
saturday = [send_morning, fish, fish_second_step, fish_evening, laundry, laundry_2step]
sunday = [send_morning, fish, fish_second_step, fish_evening, cloth, open_window_small_balcony, close_window_small_balcony, chemistry_for_fishes, ants]

day_mission = {
    1 : monday,
    2 : tuesday,
    3 : wednesday,
    4 : thursday,
    5 : friday,
    6 : saturday,
    7 : sunday
}