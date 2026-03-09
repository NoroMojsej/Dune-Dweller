default state = 0

screen tutorial:
    modal True
    frame:
        background "UI/frame.png"
        xpos 970
        ypos 300
        text "{font=agencyfb.ttf}{color=#FFFFFF}{size=75}Tutorial{/size}{/color}{/font}" xpos 30
        if state == 0:
            text "Welcome to the tutorial! Here I will explain how to\nnavigate through the world, and also how to keep\ntrack of your progress. Press the arrow button if\nyou wish to continue." pos(30, 100)
        if state == 1:
            text "On the lower left corner of your screen, you can see\nyour HUD. It consists of four buttons, where each has\nit's own function. You can also see your current tracked\nquest on the left side of your screen. It shows your\ncurrent objective, as well as the name of the quest." pos(30,100)
        if state == 2:
            text "So let's start with your hud. The leftmost button is\nyour world map. Here you can select a destination\nand fast travel there. The map is primarily used to\ntravel around the world. More locations on your map\nwill unlock as you play." pos(30, 100)
        if state == 3:
            text "The next button, depicting a suitcase, is your\ninventory. Here you can browse all the items in\nyour possession. These include items you find,\nbuy or those that are given to you. Some items\nmay by important for some quests." pos(30, 100)
        if state == 4:
            text "The button in the shape of the sun, is used to skip\ncertain parts of a day. A day consists of four parts:\nmorning, noon, evening, night. This button allows\nyou to fast-forward to the next part of a day." pos(30, 100)
        if state == 5:
            text "The rightmost button is your journal. Here you can\nbrowse your active quests, as well as find information\non the people you meet throughout the game." pos(30, 100)
        if state == 6:
            text "On the lower right corner of your screen, you can see\ninformation regarding the amount of money you have,\nas well as the current day and part of day." pos(30, 100)
        if state == 7:
            text "One last thing before I finally let you play. Sometimes\nyou can find things in the world you can interact with.\nSo be sure to explore! Anyway, that concludes the tutorial.\nEnjoy and have fun!\n\n\n                                                                                        Triton" pos(30, 100)
        imagebutton idle "UI/tut_idle.png" hover "UI/tut_hover.png" pos(860, 375) action Jump("inc_tut")
        imagebutton idle "UI/skipt_idle.png" hover "UI/skipt_hover.png" pos(10, 375) action Jump("conclude_tut")
        if state > 0:
            imagebutton idle "UI/map_back_idle.png" hover "UI/map_back_hover.png" pos(800, 375) action Jump("dec_tut")

label inc_tut:
    if state == 7:
        jump conclude_tut
    else:
        $ state += 1
        $ renpy.pause(hard=True)

label dec_tut:
    $ state -= 1
    $ renpy.pause(hard=True)

label tutorial:
    pause(0.5)
    show trans_bg with dissolve
    pause(0.5)
    call show_hud from _call_show_hud_6
    show screen tutorial
    $ renpy.pause(hard=True)

label conclude_tut:
    hide screen tutorial
    hide trans_bg with dissolve
    call hide_hud from _call_hide_hud_7
    $ renpy.notify("Quest Added: Connections")
    play sound "audio/notify.wav" volume 0.15
    jump free_roam
