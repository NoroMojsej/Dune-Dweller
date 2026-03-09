screen quests:
    modal True
    frame:
        background "UI/quests.png"
        xpos 30
        ypos 30
        imagebutton idle "UI/people_idle.png" hover "UI/people_hover.png" xpos 12 ypos 170 action Jump("open_people")
        imagebutton idle "UI/bakk_idle.png" hover "UI/bakk_hover.png" xpos 770 ypos 905 action Jump("close_diary")

        frame:
            background None
            side ("c r"):
                area (70,125,500,750)
                viewport id "quests":
                    draggable True mousewheel True
                    vbox:
                        spacing 15
                        if e1m2_ongoing:
                            textbutton "Connections" action Jump("open_e1m2")
                        if e1m3_ongoing:
                            textbutton "Wanted Fugitive" action Jump("open_e1m3")
                vbar value YScrollValue("quests")
        null height 20

screen people:
    modal True
    frame:
        background "UI/people.png"
        xpos 30
        ypos 30
        imagebutton idle "UI/quest_idle.png" hover "UI/quest_hover.png" xpos 11 ypos 20 action Jump("open_quests")
        imagebutton idle "UI/bakk_idle.png" hover "UI/bakk_hover.png" xpos 770 ypos 905 action Jump("close_diary")

        frame:
            background None
            side ("c r"):
                area (70,125,500,750)
                viewport id "people":
                    draggable True mousewheel True
                    vbox:
                        spacing 15
                        if know_vannessa:
                            textbutton "Vannessa" action Jump("open_vannessa")
                        if know_marcus:
                            textbutton "Marcus" action Jump("open_marcus")
                        if know_samuel:
                            textbutton "Samuel" action Jump("open_samuel")
                        if know_alfred:
                            textbutton "Alfred Millman" action Jump("open_alfred")
                        if know_clara:
                            textbutton "Clara" action Jump("open_clara")
                        if know_martin:
                            textbutton "Martin" action Jump("open_martin")
                        if know_cora:
                            textbutton "Cora" action Jump("open_cora")
                vbar value YScrollValue("people")
        null height 20

label open_people:
    call close_quests from _call_close_quests_3
    hide screen quests
    show screen people
    call rel_update from _call_rel_update_1
    $ renpy.pause(hard=True)

label open_quests:
    hide screen vannessa
    hide screen marcus
    hide screen alfred
    hide screen samuel
    hide screen clara
    hide screen martin
    hide screen cora
    hide screen people
    show screen quests
    $ renpy.pause(hard=True)

label close_diary:
    hide screen quests
    hide screen people
    call close_people from _call_close_people_6
    call close_quests from _call_close_quests_1
    $ renpy.pause(hard=True)
