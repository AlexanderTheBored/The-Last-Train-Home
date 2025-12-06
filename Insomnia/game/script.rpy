# The script of the game goes in this file.

init python:
    # Create a TRUE separate channel for main menu BGM
    renpy.music.register_channel("mainmenu", mixer=None, loop=True)

## CTC (click to continue) animation.
image ctc:
    align (0.82, 0.9)
    "gui/ctc.png"
    subpixel True
    easein 1.0 ypos 0.89
    pause 0.4
    easein 1.0 ypos 0.9
    pause 0.4
    repeat

# Subway backgrounds (images/subway/*.jpg)
image bg subway c3           = "subway/c3.jpg"
image bg subway c3_light     = "subway/c3_light.jpg"
image bg subway c5           = "subway/c5.jpg"
image bg subway c5_light     = "subway/c5_light.jpg"
image bg subway window       = "subway/window.jpg"
image bg subway window_light = "subway/window_light.jpg"

default nvl = False ## Make sure to change this to TRUE if you're using NVL mode.

# Characters
define narrator = nvl_narrator
define n = Character(None, ctc="ctc", ctc_position="fixed", kind=adv)

transform centered:
    xalign 0.5
    ypos -100

label main_menu:

    # Start the main menu music on its own channel, but only if it's not already playing
    if not renpy.music.is_playing(channel="mainmenu"):
        $ renpy.music.play("audio/main_menu.mp3", channel="mainmenu")

    # Actually show the main menu screen
    call screen main_menu

    return



# The game starts here.

label start:

    scene black
    $ quick_menu = False

    menu:
        n "Do you want to try NVL mode?"

        "Yes":
            $ quick_menu = True
            $ nvl = True
            jump nvl_start

        "No":
            $ quick_menu = True
            jump adv_start


############################
# ADV VERSION OF INTRO
############################
label adv_start:
    

    play music "audio/start.flac" fadein 3.0 loop

    scene bg subway c3
    with fade

    n "The carriage hums softly around you."

    n "Metal ribs overhead hold the ceiling in place, a neat white spine that runs from one end of the car to the other."

    n "Fluorescent lights buzz above the aisle. The color washes everything in pale blue, like old hospital tiles."

    n "Seats sit empty on both sides. Green cushions, clean enough to look unused."

    n "You try to remember anyone sitting there before."

    n "Nothing comes."

    n "You search for something familiar. An advertisement you recognize. A warning sign in a language you know."

    n "There is no station name on the maps above the doors. Just scraped paint and pale scars where letters should be."

    n "You cannot remember the last station you passed."

    n "You are not sure you can remember the first."

    n "Maybe you fell asleep. Maybe you missed your stop. Maybe this is the last train home."

    scene bg subway window
    with dissolve

    n "You turn to the window, hoping to see the city rushing by. Lights. Buildings. Anything."

    n "Outside, there is only darkness. Not a tunnel. Not night. Just a wall of black that presses against the glass."

    n "You look closer. The reflection that looks back at you is slightly slower than you are."

    n "When you blink, it takes a heartbeat to catch up."

    n "The air in the carriage tastes like metal and old dust. Every breath feels borrowed."

    n "Someone must be driving this train."

    scene bg subway c3
    with dissolve

    n "You look toward the far door at the end of the carriage."

    n "It is closed."

    n "You are almost sure it was open when you boarded."

    n "You are almost sure you boarded at all."

    # Begin non-interactive flicker sequence.
    # The player does not control the speed of these visual changes.

    $ _window_hide()        # hide text box and CTC during the main flicker

    # Slow flicker - about 6 seconds total
    scene bg subway c3_light
    with dissolve
    pause 2.0

    scene bg subway c3
    with dissolve
    pause 2.0

    scene bg subway window_light
    with dissolve
    pause 2.0

    # Medium flicker - speed increases
    scene bg subway window
    with dissolve
    pause 1.5

    scene bg subway c5_light
    with dissolve
    pause 1.2

    scene bg subway c5
    with dissolve
    pause 1.2

    # Brief intrusive whisper 1
    $ _window_show()
    n "{size=-10}Did something move?{/size}"
    $ _window_hide()

    # Faster flicker - shorter pauses to reach total 12-15 seconds
    scene bg subway window
    with dissolve
    pause 0.9

    scene bg subway window_light
    with dissolve
    pause 0.9

    scene bg subway c5
    with dissolve
    pause 0.7

    scene bg subway c5_light
    with dissolve
    pause 0.7

    scene bg subway c3
    with dissolve
    pause 0.5

    # Brief intrusive whisper 2
    $ _window_show()
    n "{size=-10}Do not look at the window.{/size}"
    $ _window_hide()

    # Final stuttering flashes
    scene bg subway window
    with dissolve
    pause 0.4

    scene bg subway window_light
    with dissolve
    pause 0.4

    scene bg subway window
    with dissolve
    pause 0.3

    scene bg subway c5
    with dissolve
    pause 0.3

    # End of flicker, show window again for normal dialogue
    scene bg subway c5_light
    with dissolve
    $ _window_show()

    n "The lights settle, but the afterimages cling to your vision. Bright. Dark. Bright again."

    n "For a moment, you are certain there was someone standing in the aisle when the car went dark."

    n "You can still feel the shape of them in the space where the air is colder."

    scene bg subway c3
    with dissolve

    n "The far door remains closed."

    n "You do not remember hearing it shut."

    scene bg subway c5
    with hpunch

    n "The carriage lurches. The steady hum dies in an instant."

    stop music fadeout 2.0

    scene bg subway window
    with fade

    n "Outside, the darkness hangs motionless now, thick and heavy, as if the glass holds it back."

    scene bg subway window_light
    with dissolve

    n "A pale strip of light seeps through it, slowly resolving into the hint of a platform."

    n "You do not remember the train slowing down."

    scene black
    with fade

    n "Somewhere behind you, the doors hiss open."

    n "You do not remember standing up, yet your feet are already in the aisle."

    n "The space beyond the open doors waits, a cold breath against your face."

    # From here you can branch to the next scene, outside the train.
    # jump next_scene

    return


############################
# NVL VERSION OF INTRO
############################
label nvl_start:

    play music "audio/start.flac" fadein 3.0 loop

    scene bg subway c3
    with fade

    narrator "The carriage hums softly around you."
    narrator "Fluorescent lights buzz overhead, washing everything in pale blue."
    narrator "Seats line both sides of the car, rows of empty green cushions that look too clean to be real."
    narrator "You try to remember anyone sitting there. A coat. A bag. A pair of shoes that were not yours."
    narrator "Nothing comes."

    narrator "Above the doors, maps show a tangle of colored lines, but every station name has been scraped away."
    narrator "Only pale rectangles remain, ghosts of letters that refuse to resolve into words."
    narrator "You cannot remember where you boarded."
    narrator "You cannot remember why you thought this was the right train."

    scene bg subway window
    with dissolve

    narrator "Outside the window there is no tunnel wall and no city skyline."
    narrator "A flat, patient darkness presses against the glass, as if the train is moving through ink."
    narrator "Your reflection is there, but it feels delayed, like a bad signal."
    narrator "When you blink, it lags behind for the length of a heartbeat."

    scene bg subway c3
    with dissolve

    narrator "The air tastes metallic, a thin layer of dust on every breath."
    narrator "Somewhere, far ahead or far behind, machinery turns and pulls and keeps the train in motion."
    narrator "Someone must be driving this train."
    narrator "You look toward the far door at the end of the carriage."
    narrator "It is closed. You are almost sure it was open when you first looked."

    # NVL flicker sequence, also outside player control
    $ _window_hide()

    # Slow flicker
    scene bg subway c3_light
    with dissolve
    pause 2.0

    scene bg subway c3
    with dissolve
    pause 2.0

    scene bg subway window_light
    with dissolve
    pause 2.0

    scene bg subway window
    with dissolve
    pause 1.5

    # Medium flicker
    scene bg subway c5_light
    with dissolve
    pause 1.2

    scene bg subway c5
    with dissolve
    pause 1.2

    # Whisper 1
    $ _window_show()
    narrator "{size=-10}Did something move?{/size}"
    $ _window_hide()

    scene bg subway window
    with dissolve
    pause 0.9

    scene bg subway window_light
    with dissolve
    pause 0.9

    scene bg subway c5
    with dissolve
    pause 0.7

    scene bg subway c5_light
    with dissolve
    pause 0.7

    scene bg subway c3
    with dissolve
    pause 0.5

    # Whisper 2
    $ _window_show()
    narrator "{size=-10}Do not look at the window.{/size}"
    $ _window_hide()

    # Final stutters
    scene bg subway window
    with dissolve
    pause 0.4

    scene bg subway window_light
    with dissolve
    pause 0.4

    scene bg subway window
    with dissolve
    pause 0.3

    scene bg subway c5
    with dissolve
    pause 0.3

    $ _window_show()

    scene bg subway c5_light
    with dissolve

    narrator "The lights settle into place again."
    narrator "The afterimages cling to your vision, shadows of seats and poles that do not line up where they should."
    narrator "For an instant, in the last slice of darkness, you felt another shape in the aisle with you."
    narrator "The space it occupied is still colder than the air around it."

    scene bg subway c3
    with dissolve

    narrator "The far door is still closed."
    narrator "You do not remember it making a sound."

    scene bg subway c5
    with hpunch

    narrator "The carriage jerks. The hum dies without warning."

    stop music fadeout 2.0

    scene bg subway window
    with fade

    narrator "Outside, the darkness no longer flows past the window."
    narrator "It hangs there, like a curtain that has finally stopped moving."

    scene bg subway window_light
    with dissolve

    narrator "A thin outline of pale light appears beyond it, framing the suggestion of a platform."
    narrator "You do not recall the train slowing down."
    narrator "You only know that it is no longer moving."

    scene black
    with fade

    narrator "The doors hiss open behind you."

    narrator "You do not remember deciding to stand, but your weight shifts forward, drawn toward the open space."

    narrator "Whatever waits outside feels less like escape and more like the next part of a sentence you do not remember starting."

    # Continue your NVL story here, outside the train.
    # jump next_scene_nvl

    return
