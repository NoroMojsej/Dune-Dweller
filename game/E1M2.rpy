label e1m2_phase0:
    scene black with fade
    pause(1.0)
    scene soldiersrest with fade
    "{i}Soldier's rest.{/i}"
    "{i}I used to hang around here for a while, running errands and doing various dirty jobs.{/i}"
    scene e1m2_1 with dissolve
    "{i}I want to find Sam, hopefully he's in town.{/i}"
    "{i}He's become a good friend of mine lately. I did some jobs for him when I was in need of quick money. He also provided me with a place to stay, in one of the apartments he's renting.{/i}"
    "{i}With luck, he'll let me stay a while longer.{/i}"
    scene e1m2_2 with dissolve
    pause(0.75)
    scene e1m2_3 with dissolve
    sam "[mc_name], so you decided to stay for a while longer?"
    scene e1m2_4 with dissolve
    $ renpy.notify("Character Added")
    play sound "audio/notify.wav" volume 0.15
    $ know_samuel = True
    mc "Hey Sam, I was hoping I'd find you here."
    mc "So things got a little out of hand in Ironville. You mind if I stay at your place for a while longer?"
    scene e1m2_3 with dissolve
    sam "So I've heard."
    sam "Stay as long as you want, but do come see me when you have rested up, I might have a job for you."
    scene e1m2_4 with dissolve
    mc "How do you know what happened? It was just yesterday."
    scene e1m2_5 with dissolve
    sam "I have my ways. A man of my occupation has to keep informed."
    scene e1m2_4 with dissolve
    mc "Well thanks for the place, I'll see you tommorrow."
    scene e1m2_3 with dissolve
    sam "Take care [mc_name]."
    $ e1m2_phase = 1
    jump what_time

label next_meeting:
    $ e1m2_finished = True
    if tracking == "e1m2":
        $ tracking = ""
    mc "Hey Sam, so you got something for me?"
    hide sam_1
    hide sam_2
    if day_count > 2:
        $ samuel_val -=5
        call rel_update from _call_rel_update_2
        show screen rel_down
        show sam_1
        sam "You sure like to take your time, I told you to come see me right away."
        hide screen rel_down
        hide sam_1
        show sam_3
        sam "Anyway, I need this package delivered to a guy in Ironville asap."
    else:
        show sam_3
        sam "[mc_name], glad you came right away. I need this package delivered to a guy in Ironville asap."
    $ renpy.notify("Sam's Package Added")
    $ sam_package = True
    hide sam_3
    show sam_2
    mc "I don't know man, I caused quite a ruckus there two days ago. I wanted to stay clear of that place for a while."
    hide sam_2
    show sam_3
    sam "Well sadly, this can't wait."
    hide sam_3
    show sam_1
    sam "I guess you'll have to keep a low profile then."
    hide sam_1
    show sam_3
    sam "Look it's simple. You make your way to this address. Then you search the place for a guy. He's ex-military so he should be easy to spot."
    hide sam_3
    show sam_2
    "{i}Looks like I have no choice.{/i}"
    "{i}Well, let's get this over with. It's the least I can do to repay him.{/i}"
    mc "Okay I'm on it. See ya."
    $ e1m3_ongoing = True
    if tracking == "":
        $ tracking = "e1m3"
    $ renpy.notify("Quest Added: Wanted Fugitive")
    play sound "audio/notify.wav" volume 0.15
    $ iron_access = True
    jump sam_leave
