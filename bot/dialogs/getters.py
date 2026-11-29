from aiogram_dialog import DialogManager
from ..misc.missions import day_mission


async def main_getter(dialog_manager: DialogManager, **middleware_data):
    weekday = int(dialog_manager.start_data['day'])
    complete = dialog_manager.dialog_data.get("complete")
    if complete is None:
        complete = dialog_manager.start_data.get('complete') or []
    complete = list(complete)

    missions = []
    buttons = []
    i = 1
    for mis in day_mission[weekday]:
        if i in complete:
            missions.append(["<s>" + mis['mission'] + "</s>"])
            buttons.append({
                "id": i,
                "text": mis['mission'] + "✅"
            })
        else:
            missions.append([mis['mission']])
            buttons.append({
                "id": i,
                "text": mis['mission']
            })
        i += 1

    return {
        'missions': missions,
        'buttons': buttons
    }


async def in_mission_getter(dialog_manager: DialogManager, **middleware_data):
    weekday = int(dialog_manager.start_data['day'])
    i_miss = dialog_manager.dialog_data.get('i_miss')
    if i_miss is None:
        i_miss = dialog_manager.start_data.get('i_miss')
    i_miss = int(i_miss)
    text = day_mission[weekday][i_miss]['more']
    title = day_mission[weekday][i_miss]['mission']
    return {
        'text': text,
        'title': title
    }
