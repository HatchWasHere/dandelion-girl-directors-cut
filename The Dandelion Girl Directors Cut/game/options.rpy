
## This file contains options that can be changed to customize your game.
##
## Lines beginning with two '#' marks are comments, and you shouldn't uncomment
## them. Lines beginning with a single '#' mark are commented-out code, and you
## may want to uncomment them when appropriate.


## Basics ######################################################################

## A human-readable name of the game. This is used to set the default window
## title, and shows up in the interface and error reports.
##
## The _() surrounding the string marks it as eligible for translation.

define config.name = _("The Dandelion Girl: Don't You Remember Me?")


define config.play_channel = "audio"

## Determines if the title given above is shown on the main menu screen.

define gui.show_name = True


## The version of the game.

define config.version = "1.0"


## Text that is placed on the game's about screen.

define gui.about = _p("""
""")


## A short name for the game used for executables and directories in the built
## distribution.

define build.name = "TheDandelionGirlDirectorsCut"


## Developer settings ##########################################################

## Disable developer tools and console access for the public release.

define config.developer = False
define config.console = False


## Sounds and music ############################################################

define config.has_sound = True
define config.has_music = True
define config.has_voice = True


## Sample sounds.

# define config.sample_sound = "sample-sound.ogg"
# define config.sample_voice = "sample-voice.ogg"


## Main menu music.

define config.main_menu_music = None


## Transitions #################################################################

## Entering or exiting the game menu.

define config.enter_transition = Dissolve(0.05)
define config.exit_transition = Dissolve(0.05)


## Between screens of the game menu.

define config.intra_transition = Dissolve(0.05)


## A transition that is used after a game has been loaded.

define config.after_load_transition = None


## Used when entering the main menu after the game has ended.

define config.end_game_transition = None


## Window management ###########################################################

define config.window = "auto"


## Transitions used to show and hide the dialogue window.

define config.window_show_transition = Dissolve(.2)
define config.window_hide_transition = Dissolve(.2)


## Preference defaults #########################################################

## Default text speed.

default preferences.text_cps = 38


## Default auto-forward delay.

default preferences.afm_time = 15


## Save directory ##############################################################

define config.save_directory = "TheDandelionGirlDirectorsCut-1790467939"


## Icon ########################################################################

define config.window_icon = "gui/window_icon.png"


## Build configuration #########################################################

init python:

    ## Disable opening the game menu with right-click.

    if "mouseup_3" in config.keymap["game_menu"]:
        config.keymap["game_menu"].remove("mouseup_3")


    ## Exclude unnecessary and temporary files.
    ## Classification rules are evaluated in order.
    ## The first matching rule is used.

    build.classify("**~", None)
    build.classify("**.bak", None)
    build.classify("**/.**", None)
    build.classify("**/#**", None)
    build.classify("**/thumbs.db", None)


    ## Exclude local development cache and save data.

    build.classify("game/cache/**", None)
    build.classify("game/saves/**", None)


    ## Exclude uncompiled Ren'Py source scripts.

    build.classify("game/**.rpy", None)
    build.classify("game/**.rpym", None)


    ## Create distribution archives.

    build.archive("scripts", "all")
    build.archive("graphics", "all")
    build.archive("audio", "all")
    build.archive("resources", "all")


    ## Archive compiled Ren'Py scripts.

    build.classify("game/**.rpyc", "scripts")
    build.classify("game/**.rpymc", "scripts")


    ## Archive graphical assets.

    build.classify("game/bg/**", "graphics")
    build.classify("game/cg/**", "graphics")
    build.classify("game/char/**", "graphics")
    build.classify("game/gui/**", "graphics")
    build.classify("game/images/**", "graphics")


    ## Archive audio assets.

    build.classify("game/audio/**", "audio")
    build.classify("game/bgm/**", "audio")
    build.classify("game/sfx/**", "audio")


    ## Archive remaining game resources.

    build.classify("game/credits/**", "resources")
    build.classify("game/fonts/**", "resources")
    build.classify("game/memorandum/**", "resources")
    build.classify("game/story/**", "resources")
    build.classify("game/sys/**", "resources")
    build.classify("game/tl/**", "resources")


    ## Keep external libraries accessible.

    build.classify("game/libs/**", "all")


    ## Files matching documentation patterns are duplicated in a mac app build.

    build.documentation("*.html")
    build.documentation("*.txt")


## Google Play licensing #######################################################

# define build.google_play_key = "..."


## Itch.io project #############################################################

# define build.itch_project = "renpytom/test-project"


# ==============================================================
# CUSTOM CONTROLLER CONFIGURATION
# ==============================================================

define _game_menu_screen = "hamburger_menu"

init 10 python:

    config.pad_bindings = {

        # Right trigger: Select / advance dialogue.
        "pad_righttrigger_pos": [
            "dismiss",
            "button_select"
        ],

        # Left trigger: Alternate click.
        "pad_lefttrigger_pos": [
            "button_alternate"
        ],

        # Y / Triangle: Hamburger menu.
        "pad_y_press": ["game_menu"],

        # Start: Hamburger menu.
        "pad_start_press": ["game_menu"],

        # Directional pad: UI navigation.
        "pad_dpup_press": ["focus_up"],
        "pad_dpdown_press": ["focus_down"],
        "pad_dpleft_press": ["focus_left"],
        "pad_dpright_press": ["focus_right"],

    }
