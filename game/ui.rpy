screen hBarLeft:
    frame:
        background "UI/hBar.png"
        xalign 0
        yalign 0.95

        hbox:
            spacing 12
            pos (23, 22)
            imagebutton idle "UI/map_button.png" hover "UI/map_button_hover.png" action [Show("map_base"), Play("sound", "audio/book_sound.wav")]
            imagebutton idle "UI/inv_idle.png" hover "UI/inv_hover.png" action [Show("inventory"), Play("sound", "audio/inv_open.wav")]
            imagebutton:
                if time_of_day == 1:
                    idle "UI/morning_idle.png"
                    hover "UI/morning_hover.png"
                if time_of_day == 2:
                    idle "UI/noon_idle.png"
                    hover "UI/noon_hover.png"
                if time_of_day == 3:
                    idle "UI/evening_idle.png"
                    hover "UI/evening_hover.png"
                if time_of_day == 4:
                    idle "UI/night_idle.png"
                    hover "UI/night_hover.png"
                action Jump("what_time")

            imagebutton idle "UI/quest_log_button.png" hover "UI/quest_log_button_hover.png" action Show("quests")
    frame:
        if tracking == "":
            background None
        else:
            background "UI/track_bg.png"
        xpos 0
        ypos 250
        if tracking == "e1m2":
            text "{b}{color=#BDCCD4}Connections{/color}{/b}" pos(0, 10)
            if e1m2_phase == 0:
                text "{color=#FFFFFF}{size=-3}Leave for Soldier's Rest.{/size}{/color}" pos(0, 55)
            elif e1m2_phase == 1:
                text "{color=#FFFFFF}{size=-3}I need rest, time to go home.{/size}{/color}" pos(0, 55)
            elif e1m2_phase == 2:
                text "{color=#FFFFFF}{size=-3}I should go see Sam.{/size}{/color}" pos(0, 55)
        if tracking == "e1m3":
            text "{b}{color=#BDCCD4}Wanted Fugitive{/color}{/b}" pos(0, 10)
            if e1m3_phase == 0:
                text "{color=#FFFFFF}{size=-3}Go to Ironville{/size}{/color}" pos(0, 55)
            elif e1m3_phase == 1:
                text "{color=#FFFFFF}{size=-3}Tell Sam that the job's done.{/size}{/color}" pos(0, 55)
            elif e1m3_phase == 2:
                text "{color=#FFFFFF}{size=-3}Tell Sam what happened.{/size}{/color}" pos(0, 55)
            elif e1m3_phase == 3:
                text "{color=#FFFFFF}{size=-3}Pay back your debt.(G1500){/size}{/color}" pos(0, 55)

screen hBarRight:
    frame:
        background "UI/hBar.png"
        xpos 0.84
        ypos 0.89

        vbox:
            spacing 10
            pos (23, 15)
            text "{color=#FFFFFF}G [money]{/color}"
            if day == 0:
                $ day_name = "{size=-10}{color=#FFFFFF}Monday{/color}{/size}"
            elif day == 1:
                $ day_name = "{size=-10}{color=#FFFFFF}Tuesday{/color}{/size}"
            elif day == 2:
                $ day_name = "{size=-10}{color=#FFFFFF}Wednesday{/color}{/size}"
            elif day == 3:
                $ day_name = "{size=-10}{color=#FFFFFF}Thursday{/color}{/size}"
            elif day == 4:
                $ day_name = "{size=-10}{color=#FFFFFF}Friday{/color}{/size}"
            elif day == 5:
                $ day_name = "{size=-10}{color=#FFFFFF}Saturday{/color}{/size}"
            elif day == 6:
                $ day_name = "{size=-10}{color=#FFFFFF}Sunday{/color}{/size}"
            text [day_name]

        vbox:
            spacing 10
            pos (153, 51)
            if time_of_day == 1:
                $ day_part = "{color=#FFFFFF}Morning{/color}"
            elif time_of_day == 2:
                $ day_part = "{color=#FFFFFF}Noon{/color}"
            elif time_of_day == 3:
                $ day_part = "{color=#FFFFFF}Evening{/color}"
            elif time_of_day == 4:
                $ day_part = "{color=#FFFFFF}Night{/color}"
            text [day_part]

screen inventory:
    modal True
    frame:
        background "UI/inv.png"
        xalign 0
        yalign 0.4
        imagebutton idle "UI/bakk_idle.png" hover "UI/bakk_hover.png" xpos 27 ypos 475 action [Hide("inventory"), Play("sound", "audio/inv_close.wav")]
    frame:
        background None
        side ("c r"):
            area (20,500,385,350)
            viewport id "inv":
                draggable True mousewheel True
                vbox:
                    spacing 25
                    if knife:
                        text "{color=#FFFFFF}Stranger's Knife{/color}"
                    if sam_package:
                        text "{color=#FFFFFF}Sam's Package{/color}"
                    if broken_gun:
                        text "{color=#FFFFFF}Broken Handgun{/color}"
            vbar value YScrollValue("inv")
    null height 20

screen quickf:
    imagemap:
        xalign quickX
        yalign quickY
        if quick_state == 0:
            ground "UI/quickf_idle.png"
        if quick_state == 1:
            ground "UI/quickf_press.png"
        if quick_state == -1:
            ground "UI/quickf_fail.png"
    key "f" action [SetVariable("quick_state", 1), Jump("eval")]

label eval:
    jump expression quick_dest

screen rel_down:
    imagemap:
        ground "UI/rel_down.png"
        xalign 0.995
        yalign 0.01

screen rel_up:
    imagemap:
        ground "UI/rel_up.png"
        xalign 0.995
        yalign 0.01

label show_hud:
    show screen hBarLeft
    show screen hBarRight
    if location == "home":
        show screen home_btns
    return

label hide_hud:
    hide screen hBarLeft
    hide screen hBarRight
    hide screen home_btns
    hide screen sam
    return

####################################################################################
#This code is reponsible for the behavior of fast-forwarding to the next time of day
####################################################################################

label what_time:
    if e1m2_phase >= 1:
        if location == "home":
            $ time_of_day += 1
            $ location = ""
            call travel_home from _call_travel_home
        elif time_of_day == 4:
            "{i}Time to call it a day.{/i}"
            window hide
            $ renpy.pause(hard=True)
        elif time_of_day == 3:
            $ location = ""
            $ time_of_day = 4
            call travel_home from _call_travel_home_1
        else:
            $ time_of_day += 1
            if location == "iv_foggy":
                $ location = ""
                call travel_iv_foggy from _call_travel_iv_foggy
            if location == "sr_trading":
                $ location = ""
                call travel_sr_trading from _call_travel_sr_trading
    else:
        $ renpy.pause(hard=True)
