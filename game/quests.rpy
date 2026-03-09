default tracking = "e1m2"

default e1m2_ongoing = True
default e1m2_phase = 0
default e1m2_finished = False

label open_e1m2:
    call close_quests from _call_close_quests
    show screen e1m2
    $ renpy.pause(hard=True)

screen e1m2:
    modal False
    frame:
        background None
        text "{font=agencyfb.ttf}{color=#FFFFFF}{size=75}Connections{/size}{/color}{/font}" pos(640, 150)
        text "{color=#FFFFFF}Quest Type:  Main{/color}" pos(1400, 190)
        if e1m2_finished:
            text "{color=#FFFFFF}Quest Status: {/color}{color=#40f55e} Completed{/color}" pos(1400, 240)
        else:
            text "{color=#FFFFFF}Quest Status: {/color}{color=#51e8f0} In Progress{/color}" pos(1400, 240)

        if not e1m2_finished:
            if e1m2_phase == 0:
                text "{color=#FFFFFF}Objective: Leave for Soldier's Rest.{/color}" pos(640, 290)
            elif e1m2_phase == 1:
                text "{color=#FFFFFF}Objective: I need rest, time to go home.{/color}" pos(640, 290)
            elif e1m2_phase == 2:
                text "{color=#FFFFFF}Objective: I should go see Sam.{/color}" pos(640, 290)
            if tracking != "e1m2":
                imagebutton idle "UI/track_idle.png" hover "UI/track_hover.png" pos(1600, 850) action SetVariable("tracking", "e1m2")
            else:
                imagebutton idle "UI/stoptrack_idle.png" hover "UI/stoptrack_hover.png" pos(1600, 850) action SetVariable("tracking", "")

default e1m3_ongoing = False
default e1m3_phase = 0
default e1m3_finished = False

label open_e1m3:
    call close_quests from _call_close_quests_2
    show screen e1m3
    $ renpy.pause(hard=True)

screen e1m3:
    modal False
    frame:
        background None
        text "{font=agencyfb.ttf}{color=#FFFFFF}{size=75}Wanted Fugitive{/size}{/color}{/font}" pos(640, 150)
        text "{color=#FFFFFF}Quest Type:  Main{/color}" pos(1400, 190)
        if e1m3_finished:
            text "{color=#FFFFFF}Quest Status: {/color}{color=#40f55e} Completed{/color}" pos(1400, 240)
        else:
            text "{color=#FFFFFF}Quest Status: {/color}{color=#51e8f0} In Progress{/color}" pos(1400, 240)

        if not e1m3_finished:
            if e1m3_phase == 0:
                text "{color=#FFFFFF}Objective: Go to Ironville.{/color}" pos(640, 290)
            elif e1m3_phase == 1:
                text "{color=#FFFFFF}Objective: Tell Sam that the job's done.{/color}" pos(640, 290)
            elif e1m3_phase == 2:
                text "{color=#FFFFFF}Objective: Tell Sam what happened.{/color}" pos(640, 290)
            elif e1m3_phase == 3:
                text "{color=#FFFFFF}Objective: Pay back your debt.(G1500){/color}" pos(640, 290)
            if tracking != "e1m3":
                imagebutton idle "UI/track_idle.png" hover "UI/track_hover.png" pos(1600, 850) action SetVariable("tracking", "e1m3")
            else:
                imagebutton idle "UI/stoptrack_idle.png" hover "UI/stoptrack_hover.png" pos(1600, 850) action SetVariable("tracking", "")

label close_quests:
    hide screen e1m2
    hide screen e1m3
    return
