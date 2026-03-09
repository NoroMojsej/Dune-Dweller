label e1m1_start:

    scene black
    with fade

    $ mc_name = renpy.input("What is your name?")
    $ mc_name = mc_name.strip()
    if not mc_name:
         $ mc_name = "David"

    "{i}I was just a simple nobody, wandering the desert this continent has become.{/i}"
    "{i}It's been almost 10 years since I last saw her pretty face.{/i}"
    "{i}You see, I've been searching for my sister ever since she was dragged off by those slavers, thanks to the pig I used to call my dad.{/i}"
    "{i}You might be thinking, 10 years? She's probably long gone, rotting somewhere in a pile of trash.{/i}"
    "{i}Don't get me wrong, I have those thoughts as well sometimes, but I can't lose hope. The possibility of seeing her ever again is what keeps me going, when I'm dragging myself along the dunes.{/i}"
    "{i}The thing is, if she's still alive, I have no idea where to look, or as a matter of fact, I don't even know what she might look like after all those years.{/i}"
    "{i}You might call it desperation, carelessness, or even pure stupidity, but I've spent these past few days drinking my way to insanity, thanks to the errands I've been running in this little town.{/i}"
    "{i}And that's where our story begins. Me, face down on a concrete sidewalk, still drunk from yesterday.{/i}"

    play sound "audio/footsteps.wav" volume 0.35
    pause(2.5)

    stop sound
    "{color=#883bcc}???{/color}" "So, your worthless ass managed to survive the night afterall."
    "{color=#883bcc}???{/color}" "Impressive. I was almost certain that after the stunts you pulled yesterday, someone would drag your ass away, and chop you up into minced meat."
    "."
    ".."
    "..."
    "{color=#883bcc}???{/color}" "Enough playing around meat, get up before I drag your ass through barbed wire."

    menu:
        "You sure say ass a lot, don't you?":
            jump beating
        "Fine, I'm going.":
            jump after_beating


label beating:
    play sound "audio/kick.wav" volume 0.75
    "{color=#883bcc}???{/color}" "Get" with vpunch
    play sound "audio/kick.wav" volume 0.85
    "{color=#883bcc}???{/color}" "Your" with vpunch
    play sound "audio/kick.wav" volume 0.55
    "{color=#883bcc}???{/color}" "Ass" with vpunch
    play sound "audio/kick.wav" volume 0.65
    "{color=#883bcc}???{/color}" "Off" with vpunch
    play sound "audio/kick.wav" volume 0.70
    "{color=#883bcc}???{/color}" "The" with vpunch
    play sound "audio/kick.wav" volume 0.9
    "{color=#883bcc}???{/color}" "Ground!" with vpunch
    mc "Jesus fucking christ, I'll stand up if you stop kicking me!"
    jump after_beating

label after_beating:
    scene e1m1_1 with fade
    "{color=#883bcc}???{/color}" "Finally."
    "{color=#883bcc}???{/color}" "You're going to have a lot of explaining to do, when I drag your ass to the boss. So I suggest you go willingly."
    "{color=#883bcc}???{/color}" "Trust me, It's better for both of us."
    scene e1m1_2 with dissolve
    mc "Okay, let's back it up a little bit."
    mc "First of all, who are you?"
    mc "Second of all, do I know you?"
    mc "And lastly, what the actual fuck are you talking about?"
    scene e1m1_1 with dissolve
    "{color=#883bcc}???{/color}" "You caused a lot of trouble in our peaceful little town, disturbing the locals and all that."
    "{color=#883bcc}???{/color}" "So you're coming with me, the boss wants to see you."
    scene e1m1_3 with dissolve
    "{color=#883bcc}???{/color}" "After all, you need to pay for the mess you made."
    scene black with fade
    pause(0.3)
    scene e1m1_4 with fade
    "{i}I must say, this place really has changed. Everything our society built here was destroyed after the last war.{/i}"
    "{i}It seems like people will never learn. Always fighting among themselves for the stupidest reasons imaginable.{/i}"
    "{i}Although, it's not all bad.{/i}"
    "{i}The rest of the world lives peacefully, unaware of what’s happening here.{/i}"
    "{i}But now, all that remains of Australia is this rotting wasteland.{/i}"
    scene e1m1_5 with dissolve
    mc "So what is this about 'the boss'?"
    mc "And what did I do last night? My memory is a little foggy on that."
    scene e1m1_6 with dissolve
    "{color=#883bcc}???{/color}" "He's in charge here, everything you see around you belongs to him. Even that sidewalk you slept on."
    "{color=#883bcc}???{/color}" "I guess you could say he's the mayor, even though he dislikes people calling him that."
    "{color=#883bcc}???{/color}" "As to what you did last night, I only heard rumors. I was out of town all day."
    scene e1m1_7 with dissolve
    pause(1.0)
    mc "By the way, I'm [mc_name], you?"
    scene e1m1_8 with dissolve
    "{color=#883bcc}???{/color}" "My name is not important, I just have to deliver you to the boss, and then I'm out of here."
    scene black with fade
    pause(0.2)
    scene e1m1_9 with fade
    mc "These don't look very inviting."
    mc "I'd imagine this town would have better living conditions than that."
    scene e1m1_10 with dissolve
    "{color=#883bcc}???{/color}" "This is foggy town, almost no one lives here, except for junkies and drug dealers."
    "{color=#883bcc}???{/color}" "This part of town was abandoned a long time ago."
    scene e1m1_11 with dissolve
    "{color=#883bcc}???{/color}" "Now please, would you be so kind and shut up?"
    "{color=#883bcc}???{/color}" "I've had enough of your stupid questions."
    scene e1m1_12 with dissolve
    pause(0.5)
    mc "There's someone there, I think he's coming towards us."
    mc "He looks like he's up to something. I don't like this."
    scene e1m1_13 with dissolve
    pause(1.0)
    scene e1m1_14 with dissolve
    "{color=#6133f5}???{/color}" "Catch!"
    scene e1m1_15 with hpunch
    pause(0.5)
    "{i}Damn, those are some impressive reflexes.{/i}"
    scene e1m1_16 with dissolve
    "{color=#883bcc}???{/color}" "Oh my god, you found Jack! Thank you, I was so lost without him."
    "{color=#38d963}???{/color}" "Hey Vannessa, who you got here?"

    $ renpy.notify("Character Added")
    play sound "audio/notify.wav" volume 0.15
    $ know_vannessa = True
    menu:
        "Who the fuck calles his blade Jack?":
            jump van_angry
        "<Say nothing>":
            jump not_angry

label van_angry:
    scene e1m1_17 with dissolve
    $ vannessa_val -=5
    call rel_update from _call_rel_update
    show screen rel_down
    va "Mind your own bussiness, meat. Didn't I tell you something about those stupid questions of yours?"
    va "I've had about enough of your bullshit."
    hide screen rel_down
    scene e1m1_18 with dissolve
    "{color=#38d963}???{/color}" "Come on, don't be like that."
    jump after_angry

label not_angry:
    scene e1m1_19 with dissolve
    va "I just have to take this idiot to the boss."
    scene e1m1_20 with dissolve
    "{color=#38d963}???{/color}" "Oh yeah, I remember you, you put on quite a show last night."
    "{color=#38d963}???{/color}" "Last I saw you, you were fighting with a bunch of locals. They must have dragged you here afterwards."
    "{color=#38d963}???{/color}" "You're lucky you're still breathing."
    jump after_angry

label after_angry:
    scene e1m1_19 with dissolve
    va "Why are you here anyway, Marcus?"
    va "Didn't you have a delivery to take care of or something?"
    $ renpy.notify("Character Added")
    play sound "audio/notify.wav" volume 0.15
    $ know_marcus = True
    scene e1m1_21 with dissolve
    mar "I did, and as a matter of fact, I need your help. We need to go as soon as possible."
    scene e1m1_22 with dissolve
    va "Alright, let's just drop this guy off, and then we can go."
    scene e1m1_21 with dissolve
    mar "No, we have to go now, it's really important. Life and death situation and all that."
    scene e1m1_22 with dissolve
    va "And what do you want me to do with him? Tie him to fence and leave him here? We can't take him with us."
    scene e1m1_21 with dissolve
    mar "That's a good idea. Let's just tie him up, and then you can come back for him when we're done. It won't take long anyway."
    mc "Ehm, do I get to have a say in all this?"
    scene e1m1_24 with dissolve
    va "No you don't, imagine that."
    scene e1m1_21 with dissolve
    mar "Come on, Vannessa, tie him up already so we can go."
    scene e1m1_23 with dissolve
    va "I can't believe I'm doing this."
    scene black with fade
    pause(0.5)
    scene e1m1_25 with fade
    mar "There we go. Now you just sit tight, we'll be right back."
    scene e1m1_26 with dissolve
    "{i}Well, this is just my fucking luck.{/i}"
    "{i}I have to get out of here somehow.{/i}"
    scene black with fade
    pause(0.75)
    "???" "Where's my money Hank?"
    "???" "It's been a long time, and I'm getting tired of your excuses."
    "Hank" "I'm sorry, things didn't quite work out."
    scene e1m1_27 with fade
    "{i}What's going on...{/i}"
    "{i}Shit, I must have fallen asleep.{/i}"
    "Hank" "I'll get you the money I promise."
    "Hank" "I just need a bit more time."
    "???" "I know you will. Come here, I won't bite."
    scene e1m1_28 with dissolve
    "???" "You okay? You seem a bit nervous."
    "Hank" "I just though tha"
    scene e1m1_29 with hpunch
    "???" "Shhh, everything's fine."
    "???" "Rest now."
    scene e1m1_30 with dissolve
    pause(1.0)
    "{i}What the fuck!{/i}"
    "{i}I have to get myself free.{/i}"
    scene e1m1_31 with dissolve
    pause(1.5)
    scene e1m1_32 with dissolve
    "???" "I have a feeling we'll be seeing each other again."
    scene e1m1_33 with dissolve
    pause(1.0)
    scene e1m1_34 with dissolve

    #Quick time event
    $ quickX = 0.47
    $ quickY = 0.4
    $ quick_dest = "after_qte"
    show screen quickf
    $ renpy.pause(hard=True)

label after_qte:
    pause(0.3)
    hide screen quickf
    $ quick_state = 0

    scene e1m1_35 with dissolve
    pause(0.5)
    scene e1m1_36 with dissolve
    pause(1.0)
    scene black with fade
    pause(0.5)
    scene e1m1_37 with fade
    "{i}Finally, time to bail.{/i}"
    scene e1m1_38 with dissolve
    "{i}There's nothing I can do for him. He's gone.{/i}"
    "{i}Who the fuck was that guy?{/i}"
    scene black with fade
    pause(0.5)
    scene foggytown with fade
    jump tutorial
