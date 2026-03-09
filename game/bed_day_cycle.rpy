screen home_btns:
    imagebutton:
        idle "sleep_idle.png"
        hover "sleep_hover.png"
        xalign 0.985
        yalign 0.815
        action Jump("sleep")

screen new_day:
    vbox:
        spacing 15
        align(0.5,0.5)
        text "{color=#FFFFFF}{size=+20}Day [day_count]{/size}{/color}"
        if day == 0:
            $ day_name = "Monday"
        elif day == 1:
            $ day_name = "Tuesday"
        elif day == 2:
            $ day_name = "Wednesday"
        elif day == 3:
            $ day_name = "Thursday"
        elif day == 4:
            $ day_name = "Friday"
        elif day == 5:
            $ day_name = "Saturday"
        elif day == 6:
            $ day_name = "Sunday"
        text "{color=#FFFFFF}{size=+20}[day_name]{/size}{/color}"

label sleep:
        if time_of_day < 3:
            "I'm not tired."
            window hide
            $ renpy.pause(hard=True)
        else:
            menu:
                "Go to Sleep":
                    jump sleep_true
                "Back":
                    jump sleep_false

            label sleep_true:
                if e1m2_phase == 1:
                    $ e1m2_phase = 2
                call hide_hud from _call_hide_hud_5
                $ day_count += 1
                $ day += 1
                scene black
                with fade
                show screen new_day
                pause(2)
                hide screen new_day
                with fade
                if day > 6:
                    $ day = 0
                $ time_of_day = 1

                scene sr_home with fade
                call show_hud from _call_show_hud_4
                $ renpy.pause(hard=True)


            label sleep_false:
                $ renpy.pause(hard=True)
