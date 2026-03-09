screen sam:
    imagebutton:
        idle "sambtn_idle.png"
        hover "sambtn_hover.png"
        xalign 0.21852
        yalign 0.611
        action Jump("talk_sam")

label talk_sam:
    call hide_hud from _call_hide_hud_4
    scene sam_bgblur with dissolve
    show sam_1 with dissolve
    sam "What's up?"
    hide sam_1
    show sam_2
    menu sam_base:
        "{color=#0af0e0}About that package.{/color}" if e1m3_phase > 0 and not e1m3_finished:
            if e1m3_phase == 1:
                jump e1m3_p1
            else:
                jump e1m3_p2
        "{color=#0af0e0}What do you have for me?{/color}" if e1m2_phase == 2 and not e1m2_finished:
            jump next_meeting
        "<Work {color=#0ba603}+G100{/color}>" if e1m2_phase >= 2 and time_of_day == 1:
            jump work_sam
        "<Shop>":
            jump sam_shop
        "<Talk>":
            jump sam_talk
        "<Leave>":
            jump sam_leave

label work_sam:
    scene black with fade
    pause(0.5)
    scene ui_splash with fade
    "{i}You spend all morning working for Sam.{/i}"
    $ money += 100
    jump what_time

label sam_leave:
    scene soldiersrest_sam with dissolve
    show screen sam
    call show_hud from _call_show_hud_5
    $ renpy.pause(hard=True)

label sam_talk:
    hide sam_2
    show sam_1
    sam "Everything's alright?"
    show sam_2
    jump sam_base

label sam_shop:
    hide sam_2
    show sam_1
    sam "Take a look."
    hide sam_1
    show sam_shop
    show screen shop
    $ renpy.pause(hard=True)
