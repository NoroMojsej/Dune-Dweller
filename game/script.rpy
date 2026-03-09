define config.rollback_enabled = False
define gui.notify_ypos = 105
default preferences.text_cps = 30

init:
    $ config.keymap['skip'].remove('K_LCTRL')
    $ config.keymap['skip'].remove('K_RCTRL')
    $ config.keymap['toggle_skip'].remove('K_TAB')

label splashscreen:
    pause(1)
    show bcs_splash
    with fade
    play sound "audio/meow.wav" volume 0.25
    pause(1)
    show dd_splash
    with fade
    pause(0.5)
    show dd_splash2
    with fade
    pause(1.5)
    return

label start:
    stop music fadeout 1.0
    jump e1m1_start

label free_roam:
    window hide
    call show_hud from _call_show_hud_2
    $ renpy.pause(hard=True)
