screen shop:
    modal True
    frame:
        background "UI/shop_base.png"
        xpos 1000
        ypos 50
        imagebutton idle "UI/bakk_idle.png" hover "UI/bakk_hover.png" xpos 200 ypos 905 action Jump("close_shop")
        text "{font=agencyfb.ttf}{color=#FFFFFF}{size=75}Sam's Shop{/size}{/color}{/font}" pos(440, 3)
    frame:
        background None
        side ("c r"):
            area (1030,170,685,750)
            viewport id "shop":
                draggable True mousewheel True
                vbox:
                    spacing 15
                    if e1m2_ongoing:
                        textbutton "item"
                        textbutton "item" 
                        textbutton "item"
            vbar value YScrollValue("shop")
    null height 20

label close_shop:
    hide screen shop
    hide sam_shop
    show sam_2
    jump sam_base
