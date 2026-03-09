label open_vannessa:
    call close_people from _call_close_people
    show screen vannessa
    $ renpy.pause(hard=True)

screen vannessa:
    modal False
    frame:
        background "UI/vannessa_thumb.png"
        xpos 900
        ypos -120
    frame:
        modal False
        background None
        text "{font=agencyfb.ttf}{color=#FFFFFF}{size=75}Vannessa{/size}{/color}{/font}" pos(930, 40)
        text "{color=#FFFFFF}Relationship:  [rel_vannessa]{/color}" pos(660, 200)
        text "{color=#FFFFFF}Bio:{/color}" pos(660, 240)
        text "{color=#FFFFFF}[vannessa_bio]{/color}" pos(660, 280)

label open_marcus:
    call close_people from _call_close_people_1
    show screen marcus
    $ renpy.pause(hard=True)

screen marcus:
    modal False
    frame:
        background "UI/marcus_thumb.png"
        xpos 970
        ypos -90
    frame:
        modal False
        background None
        text "{font=agencyfb.ttf}{color=#FFFFFF}{size=75}Marcus{/size}{/color}{/font}" pos(980, 40)
        text "{color=#FFFFFF}Relationship:  [rel_marcus]{/color}" pos(660, 200)
        text "{color=#FFFFFF}Bio:{/color}" pos(660, 240)
        text "{color=#FFFFFF}[marcus_bio]{/color}" pos(660, 280)

label open_samuel:
    call close_people from _call_close_people_2
    show screen samuel
    $ renpy.pause(hard=True)

screen samuel:
    modal False
    frame:
        background "UI/samuel_thumb.png"
        xpos 1000
        ypos -65
    frame:
        modal False
        background None
        text "{font=agencyfb.ttf}{color=#FFFFFF}{size=75}Samuel{/size}{/color}{/font}" pos(980, 40)
        text "{color=#FFFFFF}Relationship:  [rel_samuel]{/color}" pos(660, 200)
        text "{color=#FFFFFF}Bio:{/color}" pos(660, 240)
        text "{color=#FFFFFF}[samuel_bio]{/color}" pos(660, 280)

label open_alfred:
    call close_people from _call_close_people_3
    show screen alfred
    $ renpy.pause(hard=True)

screen alfred:
    modal False
    frame:
        background "UI/alfred_thumb.png"
        xpos 950
        ypos -90
    frame:
        modal False
        background None
        text "{font=agencyfb.ttf}{color=#FFFFFF}{size=75}Alfred Millman{/size}{/color}{/font}" pos(820, 40)
        text "{color=#FFFFFF}Relationship:  [rel_alfred]{/color}" pos(660, 200)
        text "{color=#FFFFFF}Bio:{/color}" pos(660, 240)
        text "{color=#FFFFFF}[alfred_bio]{/font}" pos(660, 280)

label open_clara:
    call close_people from _call_close_people_4
    show screen clara
    $ renpy.pause(hard=True)

screen clara:
    modal False
    frame:
        background "UI/clara_thumb.png"
        xpos 935
        ypos -50
    frame:
        modal False
        background None
        text "{font=agencyfb.ttf}{color=#FFFFFF}{size=75}Clara{/size}{/color}{/font}" pos(1030, 40)
        text "{color=#FFFFFF}Relationship:  [rel_clara]{/color}" pos(660, 200)
        text "{color=#FFFFFF}Bio:{/color}" pos(660, 240)
        text "{color=#FFFFFF}[clara_bio]{/font}" pos(660, 280)

label open_martin:
    call close_people from _call_close_people_5
    show screen martin
    $ renpy.pause(hard=True)

screen martin:
    modal False
    frame:
        background "UI/martin_thumb.png"
        xpos 970
        ypos -10
    frame:
        modal False
        background None
        text "{font=agencyfb.ttf}{color=#FFFFFF}{size=75}Martin{/size}{/color}{/font}" pos(1000, 40)
        text "{color=#FFFFFF}Relationship:  [rel_martin]{/color}" pos(660, 200)
        text "{color=#FFFFFF}Bio:{/color}" pos(660, 240)
        text "{color=#FFFFFF}[martin_bio]{/color}" pos(660, 280)

label open_cora:
    call close_people from _call_close_people_7
    show screen cora
    $ renpy.pause(hard=True)

screen cora:
    modal False
    frame:
        background "UI/cora_thumb.png"
        xpos 930
        ypos -75
    frame:
        modal False
        background None
        text "{font=agencyfb.ttf}{color=#FFFFFF}{size=75}Cora{/size}{/color}{/font}" pos(1040, 40)
        text "{color=#FFFFFF}Relationship:  [rel_cora]{/color}" pos(660, 200)
        text "{color=#FFFFFF}Bio:{/color}" pos(660, 240)
        text "{color=#FFFFFF}[cora_bio]{/color}" pos(660, 280)

label close_people:
    hide screen vannessa
    hide screen marcus
    hide screen samuel
    hide screen alfred
    hide screen clara
    hide screen martin
    hide screen cora
    return
