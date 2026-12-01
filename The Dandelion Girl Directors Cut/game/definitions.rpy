init python:
    renpy.music.register_channel(
        "ui",
        mixer="sfx",
        loop=False
    )

default persistent.gallery_unlocked = False

define narrator = Character(None,
    ctc="dialogue_cursor",
    ctc_pause="dialogue_cursor",
    ctc_position="nestled-close")


define mark = Character("Mark",
    ctc="dialogue_cursor",
    ctc_pause="dialogue_cursor",
    ctc_position="nestled-close")
define girl = Character("Strange Girl",
    ctc="dialogue_cursor",
    ctc_pause="dialogue_cursor",
    ctc_position="nestled-close")
define julie = Character("Julie",
    ctc="dialogue_cursor",
    ctc_pause="dialogue_cursor",
    ctc_position="nestled-close")
define anne = Character("Anne",
    ctc="dialogue_cursor",
    ctc_pause="dialogue_cursor",
    ctc_position="nestled-close")

define audio.click = "audio/sfx/click.mp3"
define audio.click_2 = "audio/sfx/click_2.mp3"
define audio.curtain_fall = "audio/bgm/curtain fall alt.mp3"
define audio.passing_time = "audio/bgm/on the passing of time.mp3"
define audio.calm = "audio/bgm/calm.mp3"
define audio.maid_with_the_flaxen_hair = "audio/bgm/maidwiththeflaxenhair.ogg"
define audio.blue_feather = "audio/bgm/bluefeather.mp3"
define audio.sad_slow = "audio/bgm/sadslowcut.mp3"
define audio.moody_princess = "audio/bgm/moody princess snip.mp3"
define audio.fragrant_olive = "audio/bgm/fragrant_olive.mp3"
define audio.gloomy = "audio/bgm/gloomy.mp3"
define audio.autumn_and_sadness = "audio/bgm/autumn_and_sadness.mp3"
define audio.longing_still_goes_on = "audio/bgm/longing_still_goes_on.mp3"
define audio.looking_on_the_fall = "audio/bgm/looking_on_the_fall.mp3"
define audio.dandelion_outro = "audio/bgm/dandelion.mp3"

define audio.door_close = "audio/sfx/door_close.mp3"
define audio.crickets = "audio/sfx/crickets.mp3"
define footsteps_in_grass = "audio/sfx/footsteps_in_grass.mp3"
define audio.dialing_phone = "audio/sfx/dialing_phone.mp3"
define audio.phone_pickup = "audio/sfx/phone_pickup.mp3"
define audio.warp = "audio/sfx/warp.mp3"

define audio.shy_love_stinger = "audio/sfx/shy_love_stinger.mp3"
define audio.piano_stinger = "audio/sfx/piano_stinger.mp3"

define sprite_dissolve = Dissolve(0.12)
define slow_sprite_dissolve = Dissolve(1.0)

define down_fade = ImageDissolve(
    Transform(
        "sys/fade_masks/down.jpg",
        xysize=(1920, 1080)
    ),
    2.5,
    ramplen=128
)

define corner_fade = ImageDissolve(
    Transform(
        "sys/fade_masks/top_right_corner_dissolve.jpg",
        xysize=(1920, 1080)
    ),
    2.5,
    ramplen=128
)

define cross_fade = ImageDissolve(
    Transform(
        "sys/fade_masks/x_mask.jpg",
        xysize=(1920, 1080)
    ),
    2.5,
    ramplen=128
)



## TRANSFORMS ##


transform custom_hpunch(old_widget, new_widget):
    delay 0.4

    contains:
        new_widget
        xoffset 0
        linear 0.08 xoffset -35
        linear 0.08 xoffset 35
        linear 0.08 xoffset -25
        linear 0.08 xoffset 15
        linear 0.08 xoffset 0

transform hamburger_fade:
    alpha 0.0
    linear 0.05 alpha 1.0


image dialogue_cursor:
    "gui/ctc.png"
    alpha 1.0
    pause 0.6
    linear 0.3 alpha 0.0
    pause 0.4
    linear 0.3 alpha 1.0
    repeat

## NEW OST ##

define audio.time_to_sleep = "audio/bgm/time_to_sleep.mp3"
define audio.seasons = "audio/bgm/seasons.mp3"
define audio.sunshine_doll = "audio/bgm/sunshine_doll.mp3"
define audio.sweet_potato = "audio/bgm/sweet_potato.mp3"

define audio.credits_fast = "audio/bgm/creditsfast.mp3"
define audio.fall = "audio/sfx/fall.wav"
define audio.heartbeat = "audio/sfx/heartbeat.mp3"

define audio.dark_blue_night = "audio/bgm/dark_blue_night.mp3"
define audio.dianthus = "audio/bgm/dianthus.mp3"

define audio.cold_funk = "audio/bgm/coldfunk.mp3"
define audio.sproing = "audio/sfx/sproing.wav"
