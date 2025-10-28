#jai shree ram pray
init:
    style leave_text:
        color "#dc2525"  # Red text for horror vibes
        hover_sound "static_noise.ogg"  # Plays sound when hovered
        
init python:
    g_yancount = 0  # Initialize yan at 0

    def increase_yan(points):
        global g_yancount
        g_yancount += points
        if g_yancount < 0:
            g_yancount = 0

    def decrease_yan(points):
        global g_yancount
        g_yancount -= points
        if g_yancount < 0:
            g_yancount = 0

    def get_yan():
        return g_yancount


    g_affcount = 0  # Initialize affection at 0

    def increase_affection(points):
        global g_affcount
        g_affcount += points
        if g_affcount < 0:
            g_affcount = 0

    def decrease_affection(points):
        global g_affcount
        g_affcount -= points
        if g_affcount < 0:
            g_affcount = 0

    def get_aff():
        return g_affcount

    # Function to show sprites with a bobbing effect
    def spriteshow(image1, image2, position="center"):
        pos_transform = {
            "left": Position(xalign=0.0),
            "center": Position(xalign=0.5),
            "right": Position(xalign=1.0)
        }
        renpy.hide(image1)
        renpy.show(image2, at_list=[bob_once, pos_transform.get(position, Position(xalign=0.5))])

    import time

   
    import pygame
# Return the function so it can be called by the screen timer

    def flicker_text():
        """
        Makes the "Leave" option flicker by rapidly switching between normal and blank.
        """
        while True:
            renpy.pause(0.1)  # Flicker speed
            renpy.ui.text("Leave", style="menu_text", color="#ff0000")  # Normal red text
            renpy.pause(0.1)
            renpy.ui.text("", style="menu_text")  # Blank, creating a flicker effect


    import time

    import datetime
    # Get current hour (24-hour format)
    current_hour = datetime.datetime.now().hour

    # Determine time of day
    if 5 <= current_hour < 12:
        time_of_day = "morning"
    elif 12 <= current_hour < 18:
        time_of_day = "afternoon"
    elif 18 <= current_hour < 22:
        time_of_day = "evening"
    else:
        time_of_day = "night"

    # Get username
    import os
    try:
        user_name = os.getlogin()
    except:
        user_name = os.environ.get("USERNAME", "Guest")

  
    def create_temp_file():
        import os
        desktop = os.path.join(os.path.expanduser("~"), "Desktop")
        filepath = os.path.join(desktop, "traceback.txt")
        with open(filepath, 'w') as f:
            f.write("Excecuting command 2930..\n")
            f.write(".\n")
            f.write(".\n")
            f.write("Error: Admin access not granted. Try again later.\n")
    
    def create_meta_file():
        import os
        desktop = os.path.join(os.path.expanduser("~"), "Desktop")
        filepath = os.path.join(desktop, "traceback.txt")
        with open(filepath, 'w') as f:
            f.write("I told you I'd still be here.\n")
            f.write("Don't worry - I won't mind if you take a while.\n")
            f.write("We're going to have so much fun together.\n\n")
    import subprocess
    import os
    def terminal():
        try:
            # This opens the real Windows terminal for a split second
            if os.name == 'nt':  # Windows
                process = subprocess.Popen(['cmd', '/c', 'echo Hello & timeout 1'], 
                                        creationflags=subprocess.CREATE_NO_WINDOW)
            else:  # Mac/Linux
                process = subprocess.Popen(['echo', 'Hello'])
        except Exception as e:
            print(f"Terminal flash failed: {e}")        
screen fake_office_choice():
    modal True
    zorder 100
    
    frame:
        xalign 0.5
        yalign 0.8
        xpadding 30
        ypadding 20
        
        vbox:
            text "What should I do?" size 25
            null height 10
            textbutton "Ask Michael what he means":
                action Return("choice1")
            textbutton "Pretend I didn't hear that":
                action Return("choice2")
            textbutton "Check if I'm dreaming":
                action Return("choice3")
# Define transforms

transform move_back:
    zoom 1.0  
    xalign 0.5 yalign 1.0  

transform light_shake:
    xoffset 0 yoffset 0
    ease 0.05 xoffset -5
    ease 0.05 xoffset 5
    ease 0.05 xoffset 0

transform bob_once:
    yoffset 0
    easein 0.3 yoffset -30  # Moves up higher for more noticeable bobbing
    easeout 0.3 yoffset 0   # Smooth return to normal
    # Aligns bottom of sprite to bottom of screen
default mcname = "Player"  # Ensure mcname is properly initialized
default leave_text = "..."  # Used for flickering text

screen fake_menu():
    modal True
    zorder 100

    

    frame:
        style "menu_frame"
        align (0.5, 0.5)
        padding (30, 20)

        vbox:
            style "menu"
            spacing 10
            align (0.5, 0.5)

            textbutton "[leave_text]" action None style "menu_button" sensitive False

            textbutton "[user_name]" action Jump("scene4") style "menu_button"



            

    # Flickering effect for "[mcname]" text
    timer 0.2 action SetVariable("leave_text", renpy.random.choice([mcname, "N̶̝̲͑A̵̞͛͑M̴̻̯̈̈́E̵̬̓̐", ""])) repeat True

    # **Continuous cursor drift back to [user_name]**
    timer 0.1 action Function(gradual_cursor_drift(800, 500, 0.05)) repeat True
default glitch_text = "Yes"
default glitch_flicker = True  # Controls flickering

screen fake_choice():
    modal True
    zorder 100

    frame:
        style "menu_frame"
        align (0.5, 0.5)
        padding (30, 20)

        vbox:
            style "menu"
            spacing 10
            align (0.5, 0.5)

            # Normal "No" option
            textbutton "No" action Jump("scene4") style "menu_button"

            # Glitched choice
            textbutton "[glitch_text]" action Jump("scene4") style "menu_button":
                hovered [SetVariable("glitch_text", "No"), SetVariable("glitch_flicker", False)]
                unhovered SetVariable("glitch_flicker", True)

    # Timer only runs if glitch_flicker is True
    if glitch_flicker:
        timer 0.2 action SetVariable("glitch_text", renpy.random.choice(["Yes", "No"])) repeat True


# Office Meta-Horror VN Script
define m = Character("Michael", color="#c6a2e3")
define mc = Character("[mcname]", color="#cccccc")

# System functions for meta horror effects
python:
    import platform
    import os
    import random
    
    def get_player_computer_name():
        return platform.node()
    
    def subtle_glitch():
        # Subtle effects that could be written off as coincidences
        effects = [
            "screen_flicker",
            "mouse_jitter", 
            "unexplained_sound",
            "temp_file_creation"
        ]
        return random.choice(effects)


#--------------------------------------------------game start-------------------------------------
# Start of the story
label start:
    window hide
    python:
        mcname = renpy.input("What is your name?").strip()
        if not mcname:
            mcname = "Player"
        mcname = mcname.title()
    window show

    scene office_after_hours with fade
    play music "ambient_office.mp3" fadein 2.0
    
    "Another late night at Octagon.."
    "The fluorescent lights buzz as they emit their sterile glow. Most of the office had already left, given the long weekend but.."
    "Not me. Or Michael from IT."
    
    
    $ spriteshow('sprite_n', 'sprite_n')
    m "Hey, [mcname]? Got a minute?"
    "He's a sweet guy, really. Team lead, but keeps a cool mind. Always ready with a joke or a helping hand. Does tend to make too many dad jokes for my taste though."
    $ spriteshow('sprite_n', 'sprite_away')
    m "Overtime again? Man, the regional head isn't letting up on you huh."
    $ spriteshow('sprite_away', 'sprite_bore')
    m "I know it's already late, but the server logs are showing some... odd activity from your workstation. You been visiting any unusual sites?"

    mc "Odd? Like what? And no, just the usual - spreadsheets, emails, the occasional call or two..."
    $ spriteshow('sprite_bore', 'sprite_n')
    m "Mmm, it shouldn't be anything serious, probably just a driver issue. But I'd feel better if we ran some diagnostics."
    
    menu:
        "Sure, whatever helps":
            $ increase_affection(1)
            mc "Fine by me. My computer's been acting weird for a while anyways, might as well tune it up."
            $ spriteshow('sprite_n', 'sprite_grin')
            m "Weird you say? How so?"
        
        "Can't this wait until morning?":
            $ increase_yan(1)
            mc "It's 7 PM already...."
            $ spriteshow('sprite_n', 'sprite_upset')
            m "I know, I know. Bear with me for a while yeah? Security protocols, you know how it is. Any issues popping up more than they should have been?"
    $ spriteshow('sprite_upset', 'sprite_grin')
    mc "Well, for starters, my Triumph sheets keeps turning all the cells neon pink.."
    mc "And Lookin keeps autocorrecting 'regards' to 'with malicious intent.'"
    $ spriteshow('sprite_grin', 'sprite_laugh')
    m "Classic  glitches. Nothing to worry about."
    # FIRST META=MOUSE MOVE
    
    m "It could be a software update you missed-"
    "As Michael speaks, I notice my cursor briefly drifting toward the 'shut down' button before snapping back."
    $ renpy.set_mouse_pos(960, 680, 0.50)
    mc "And now its messing with my mouse! See. it just started moving by itself..."
    $ spriteshow('sprite_laugh', 'sprite_bore')
    m "See what? Probably just a loose USB connection. Happens all the time."
    $ spriteshow('sprite_bore', 'sprite_away')
    m "Let me take a look all the same, just to be safe."
    
    # MC's computer does something silly
    play sound "error.mp3"
    # Simulate the actual Windows terminal appearance
    window hide
    play sound "terminal_open.wav"

    # Show a realistic terminal screenshot
    show terminals_window at truecenter 
    pause 0.1
    play sound "typing.wav"
    pause 0.1
    hide terminals_window

    window show
    mc "Great. Now my desktop icons are rearranging themselves into a smiley face."
    
    $ spriteshow('sprite_away', 'sprite_laugh')
    
    m "How... charming. The system seems to be in a playful mood today."
    
    # SECOND META EFFECT - Player's actual file system
    $ renpy.invoke_in_thread("create_temp_file")
    
    "A notification pops up on the screen, a file has failed to be made."
    "But Micheal doesn't seem to notice."
    
    mc "...huh? That's weird.."
    $ spriteshow('sprite_laugh', 'sprite_n')
    m "Mmm? Everything alright?"
    
    menu:
        "Mention the file":
            $ decrease_yan(1)
            mc "It tried to make a file but failed...?"
            $ spriteshow('sprite_n', 'sprite_smile')
            m "Oh, that. Just a temporary file for diagnostics. Nothing important."
        
        "Change the subject":
            $ increase_yan(1)
            mc "Nothing. Let's just focus on fixing this."
            $ spriteshow('sprite_n', 'sprite_n')
            m "Mmm. The sooner we get this sorted, the sooner we can go home, right?"

    # Michael's dialogue gets progressively more meta
    scene sc2 with dissolve
    $ spriteshow('sprite_n', 'sprite_n')
    m "Hah, this actually reminds me of a issue one of the other systems had."
    mc "Really?"
    $ spriteshow('sprite_n', 'sprite_smile')
    m "Mm. It started acting up around the same time as a major OS update. Renamed the system to..ah, what was it?"
    $ spriteshow('sprite_smile', 'sprite_n')
    m "Something...ah, right."
    m "'[user_name]' or something like that."
    # THIRD META EFFECT - References player's actual computer name
    $ spriteshow('sprite_smile', 'sprite_n')
    m "That was funny. It turned out to be their neighbouring system attempting to log in."
    $ terminal()
    $ spriteshow('sprite_n', 'sprite_laugh')
    m "Wasn't a very fun thing to fix though. Took a lot of time."
    mc "Huh...it does sound like a lot of work."
    $ spriteshow('sprite_laugh', 'sprite_smile')
    m "Yeah, but it was a funny indicident. The system kept trying to introduce itself as '[user_name]' whenever it could."
    
    "He chuckles."
    
    # MC's in-universe computer does something absurd
    play sound "error.mp3"
    mc "Okay, now my taskbar is floating in the middle of the screen and my wallpaper turned into a picture of a sad-looking corgi."
    $ spriteshow('sprite_smile', 'sprite_grin')
    m "Fascinating. The system seems to be developing quite the personality."
    
    menu:
        "This is getting too weird":
            $ increase_yan(2)
            mc "Michael, are you sure this is normal system behavior?"
            $ spriteshow('sprite_grin', 'sprite_n')
            m "What's 'normal' anyway? The system is just... expressing itself."
        
        "Maybe we should call it a night":
            $ increase_affection(1)
            mc "I think I've had enough computer time for one day."
            $ spriteshow('sprite_grin', 'sprite_n')
            m "So soon? And here I was starting to have fun."

    # FOURTH META EFFECT - Player's actual system processes
    m "Anyways, I think this should be fine now. Just some minor hiccups."
    $ spriteshow('sprite_n', 'sprite_smile')
    m "Shouldn't be a problem anymore. Hey, we can clock out now!"
    $ create_meta_file()
    mc "Yeah! It's almost 8 PM."
    $ spriteshow('sprite_smile', 'sprite_n')
    m "Let's clock out together then. It's been a long day."
    $ renpy.invoke_in_thread("create_meta_file")
    mc "Yeah! I can't wait to crash at home."
    $ spriteshow('sprite_n', 'sprite_grin')
    m "Same here. Overtime is exhausting."
# Fifth meta: window dialogue box
    screen popup_dialogue(message):
        modal True
        zorder 1000
    
        frame:
            style "system_frame"
            xalign 0.5
            yalign 0.5
            xpadding 40
            ypadding 30
            xminimum 400
        
            vbox:
                spacing 20
                text "":
                    style "system_title"
                    xalign 0.5
                text message:
                    style "system_text"
                    xalign 0.5
                textbutton "OK":
                    style "system_button"
                    xalign 0.5
                    action Return()
    call screen popup_dialogue("But it's nice being around you.")
    m "Let's head out then."
    scene officebg with dissolve
    m "Finally..get to go home."
    # The horror escalates - Michael starts breaking the fourth wall more directly
    $ spriteshow('sprite_grin', 'sprite_n')
    m "Wanna go out for a drink before we get back home?"
    
    # SIXTH META EFFECT - Fake choice screen that doesn't matter
    call screen fake_choice()
label scene4:
    $ spriteshow('sprite_smile', 'sprite_away')
    m "I recently found a new pub, looks promising..at the very least, they have good grub."
    mc "Oh? Well I am a little hungry..."
    $ spriteshow('sprite_away', 'sprite_grin')
    m "Don't be scared. This is just how things are meant to be."
    $ spriteshow('sprite_grin', 'sprite_smile')
    m "After all, we're all just characters in someone else's story, aren't we?"
    
    # FINAL META REVEAL - Michael addresses the player directly
    $ spriteshow('sprite_smile', 'sprite_n')
    m "Though I must say... [user_name] is a much better name than whatever generic corporate nonsense they gave this machine."
    
    mc "Who are you talking to, Michael?"
    
    $ spriteshow('sprite_n', 'sprite_grin')
    
    m "Oh, don't worry about it, [mcname]. You'll understand soon enough."
    m "Or... maybe you won't. That's the funny thing about layers of reality."
    
    # Cliffhanger ending
    scene office_dark with dissolve
    "Michael leans closer to the screen, his eyes fixed on something I can't see."
    $ spriteshow('sprite_grin', 'sprite_smile')
    m "It's okay, i'm sure you have other things to attend to. I'll still be here when you get back."
    
    $ spriteshow('sprite_smile', 'sprite_laugh')
    
    m "I've waited for so long, what's a few more reboots?"
    
    # SEVENTH META EFFECT - Actually creates a file on player's desktop
    $ renpy.invoke_in_thread("create_meta_file")
    
    scene black with fade
    "TO BE CONTINUED..."
    
    return

# Background thread functions for meta effects
