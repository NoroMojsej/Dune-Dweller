screen map_local:
    frame:
        modal True
        if place_show == "bandit_trading":
            background "UI/map_center.png"

        elif place_show == "ironville":
            background "UI/ironville_map.png"
            if iron_access:
                imagebutton idle "iv_foggy_idle.png" hover "iv_foggy_hover.png" xpos 1002 ypos 634 action [Hide("map_local"), Jump("travel_iv_foggy")]

        elif place_show == "soldiersrest":
            background "UI/soldiers_rest.png"
            if e1m2_phase > 0:
                imagebutton idle "home_idle.png" hover "home_hover.png" xpos 980 ypos 620 action [Hide("map_local"), Jump("travel_home")]
            imagebutton idle "sr_trading_idle.png" hover "sr_trading_hover.png" xpos 1014 ypos 734 action [Hide("map_local"), Jump("travel_sr_trading")]

        imagebutton idle "UI/map_back_idle.png" hover "UI/map_back_hover.png" xalign 0.01 yalign 0.99 action [Hide("map_local"), Show("map_base")]
        imagebutton idle "UI/bakk_idle.png" hover "UI/bakk_hover.png" xpos 780 ypos 1010 action [Hide("map_local"), Play("sound", "audio/book_close.wav")]

screen map_base:
    frame:
        modal True
        background "UI/map_base.png"
        imagebutton idle "UI/bakk_idle.png" hover "UI/bakk_hover.png" xpos 780 ypos 1010 action [Hide("map_base"), Play("sound", "audio/book_close.wav")]

        imagebutton idle "UI/map_selection_idle.png" hover "UI/map_selection_hover.png" xpos 140 ypos 750 action [Hide("map_base"), SetVariable("place_show", "soldiersrest"), Show("map_local")]
        imagebutton idle "UI/map_selection_idle.png" hover "UI/map_selection_hover.png" xpos 1190 ypos 100 action [Hide("map_base"), SetVariable("place_show", "ironville"), Show("map_local")]
        imagebutton idle "UI/map_selection_idle.png" hover "UI/map_selection_hover.png" xpos 1080 ypos 535 action [Hide("map_base"), SetVariable("place_show", "bandit_trading"), Show("map_local")]
        imagebutton idle "UI/map_selection_idle.png" hover "UI/map_selection_hover.png" xpos 627 ypos 785 action [Hide("map_base"), SetVariable("place_show", "bandit_trading"), Show("map_local")]

####################################################################################
#Traveling to locations
####################################################################################

label travel_sr_trading:
    if e1m2_phase == 0 and e1m2_ongoing and not e1m2_finished:
        call hide_hud from _call_hide_hud_3
        $ location = "sr_trading"
        jump e1m2_phase0

    if location == "sr_trading":
        "{i}I'm already here.{/i}"
        $ renpy.pause(hard=True)
    if time_of_day == 4:
        "It's too late."
        window hide
        $ renpy.pause(hard=True)
    else:
        call hide_hud from _call_hide_hud
        scene black with fade
        pause(1.0)
        if day > 4 and time_of_day < 3:
            scene soldiersrest with fade
        elif time_of_day == 3:
            scene soldiersrest_ev with fade
        else:
            scene soldiersrest_sam with fade
            show screen sam
        $ location = "sr_trading"
        call show_hud from _call_show_hud
        $ renpy.pause(hard=True)

label travel_iv_foggy:
    if e1m3_phase == 0 and e1m3_ongoing and not e1m3_finished:
        call hide_hud from _call_hide_hud_6
        $ location = "iv_foggy"
        jump e1m3_phase0
    if location == "iv_foggy":
        "{i}I'm already in Ironville.{/i}"
        $ renpy.pause(hard=True)
    else:
        if time_of_day == 4:
            "It's too late."
            window hide
            $ renpy.pause(hard=True)
        else:
            call hide_hud from _call_hide_hud_1
            scene black with fade
            pause(1.0)
            if time_of_day == 3:
                scene foggytown_ev with fade
            else:
                scene foggytown with fade
            $ location = "iv_foggy"
            call show_hud from _call_show_hud_1
            $ renpy.pause(hard=True)

label travel_home:
    if location == "home":
        "{i}I'm already at home.{/i}"
        $ renpy.pause(hard=True)
    else:
        call hide_hud from _call_hide_hud_2
        scene black with fade
        pause(1.0)
        if time_of_day > 2:
            scene sr_home_ev with fade
        else:
            scene sr_home with fade
        $ location = "home"
        call show_hud from _call_show_hud_3
        $ renpy.pause(hard=True)
