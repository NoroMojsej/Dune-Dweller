label e1m3_phase0:
    scene black with fade
    pause(1.0)
    scene e1m3_1 with fade
    "{i}This should be the place if I'm not mistaken.{/i}"
    "{i}Now, where is the guy I'm supposed to meet? Better have a look around.{/i}"
    scene e1m3_2 with dissolve
    "{i}This is one creepy building, if i'm being honest.{/i}"
    pause(1.0)
    scene e1m3_3 with dissolve
    pause(0.5)
    "<crash>" with hpunch
    "What the fuck was that?"
    scene e1m3_4 with dissolve
    pause(1.0)
    scene e1m3_5 with dissolve
    pause(0.25)
    scene e1m3_6 with vpunch
    "???" "You got anything interesting for me?"
    "???" "What do you have in that package there? Show me."
    mc "Man, I have nothing of interest to you, let me go!"
    "???" "Give me everything you have! I won't ask again!"
    "{i}He's trembling. He's probably high out of his mind.{/i}"
    "{i}I need to be careful.{/i}"
    menu e1m3_ambush:
        "<Fight him>":
            jump fight_e1m3
        "<Reason with him>":
            jump reason_e1m3

label fight_e1m3:
    #Quick time event
    $ quickX = 0.7
    $ quickY = 0.37
    $ quick_dest = "after_fight"
    show screen quickf
    $ renpy.pause(hard=True)

label after_fight:
    pause(0.3)
    hide screen quickf
    $ quick_state = 0

    scene e1m3_7 with dissolve
    pause(0.3)
    scene e1m3_8 with hpunch
    pause(0.3)
    scene e1m3_8 with dissolve
    pause(0.5)
    scene e1m3_9 with dissolve
    pause(0.3)
    scene e1m3_10 with dissolve
    "???" "ehh....eh"
    scene e1m3_11 with dissolve
    pause(0.5)
    scene e1m3_12 with dissolve
    pause(1.5)
    scene e1m3_13 with dissolve
    "{i}He dropped his gun.{/i}"
    scene e1m3_14 with dissolve
    $ renpy.notify("Broken Handgun Added.")
    play sound "audio/notify.wav" volume 0.15
    $ broken_gun = True
    "{i}The trigger is broken and the magazine is missing.{/i}"
    "{i}He though he could play me.{/i}"
    scene e1m3_15 with dissolve
    "{i}Empty.{/i}"
    "???" "Hey you!" with hpunch
    "???" "Put the gun down, and stand up."
    "???" "Slowly."
    scene e1m3_16 with dissolve
    "{i}Fuck, who is this guy now?{/i}"
    "???" "You the delivery man?"
    mc "Yeah, Sam sent me. You must be the guy this package is for right?"
    scene e1m3_17 with dissolve
    "???" "Yes."
    scene e1m3_18 with dissolve
    $ renpy.notify("You Lost: Sam's Package.")
    play sound "audio/notify.wav" volume 0.15
    $ sam_package = False
    "???" "Pleasure doing business. Be careful, lots of junkies around here."
    "{i}Already had the pleasure unfortunately.{/i}"
    mc "Take care."
    $ e1m3_phase = 1
    $ time_of_day += 1
    $ location = ""
    jump travel_iv_foggy

label reason_e1m3:
    mc "Look man, I don't want any trouble."
    mc "I'm just going to leave, ok?"
    scene e1m3_19 with hpunch
    "???" "Shut the fuck up! I can't listen to this anymore."
    scene e1m3_6 with dissolve
    "???" "If you don't want any trouble, give me that package."
    mc "No way I'm giving it to you."
    menu usure:
        "<Fight him>":
            jump fight_e1m3
        "<See how it plays out>":
            jump ufucked

label ufucked:
    "???" "Then I will just have to take it!"
    $ renpy.notify("You Lost: Sam's Package.")
    play sound "audio/notify.wav" volume 0.15
    $ sam_package = False
    scene e1m3_20 with dissolve
    pause(1.5)
    scene e1m3_13 with dissolve
    "{i}He dropped his gun.{/i}"
    scene e1m3_14 with dissolve
    $ renpy.notify("Broken Handgun Added.")
    play sound "audio/notify.wav" volume 0.15
    $ broken_gun = True
    "{i}The trigger is broken and the magazine is missing.{/i}"
    "{i}This is just fucking great.{/i}"
    "{i}Fuck, I can't believe I got played like that.{/i}"
    "???" "Hey you!" with hpunch
    "???" "Put the gun down, and stand up."
    "???" "Slowly."
    scene e1m3_16 with dissolve
    "{i}Fuck, who is this guy now?{/i}"
    "???" "Are you here to deliver a package?"
    mc "Yeah I was, but i just got mugged."
    mc "And he took the package."
    scene e1m3_21 with dissolve
    "???" "Are you fucking kidding me?" with hpunch
    scene e1m3_22 with dissolve
    "???" "Tell Samuel he should hire someone competent next time."
    "???" "And I expect my money back by tommorow. Now get lost before I get angry."
    $ e1m3_phase = 2
    $ time_of_day += 1
    $ location = ""
    jump travel_iv_foggy

label e1m3_p1:
    hide sam_2

    $ e1m3_finished = True
    if tracking == "e1m3":
        $ tracking = ""

label e1m3_p2:
    hide sam_2

label e1m3_p3:
