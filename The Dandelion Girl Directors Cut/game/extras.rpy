
define archive_header_font = "fonts/ShipporiMincho-Bold.ttf"


# ==============================================================
# AUTOMATIC IMAGE DISCOVERY
# ==============================================================

init python:

    def get_archive_images(category):

        folder = "images/extras/" + category + "/"

        return sorted([
            path for path in renpy.list_files()
            if path.startswith(folder)
            and path.lower().endswith(
                (".png", ".jpg", ".jpeg", ".webp")
            )
        ])


# ==============================================================
# DEVELOPMENT ARCHIVE SCREEN
# ==============================================================

screen development_archive():

    tag menu

    add Transform(
        "images/save_bg.png",
        xysize=(config.screen_width, config.screen_height),
        alpha=0.5
    )

    vbox:

        xalign 0.5
        yalign 0.5
        spacing 15

        textbutton "CONCEPT":
            style "archive_button"
            text_style "archive_button_text"
            action ShowMenu("archive_viewer", category="concept")

        textbutton "STORYBOARDS":
            style "archive_button"
            text_style "archive_button_text"
            action ShowMenu("archive_viewer", category="storyboards")

        textbutton "SKETCHBOOK":
            style "archive_button"
            text_style "archive_button_text"
            action ShowMenu("archive_viewer", category="sketchbook")

        null height 5

        textbutton "Return":
            style "archive_return_button"
            text_style "archive_return_button_text"
            action [
                Play("audio", audio.click),
                ShowMenu("memorandum")
            ]


# ==============================================================
# DEVELOPMENT ARCHIVE VIEWER
# ==============================================================

screen archive_viewer(category):

    tag menu

    default current_index = 0
    default artwork = get_archive_images(category)

    add "images/save_bg.png"


    # ----------------------------------------------------------
    # CATEGORY TITLE
    # ----------------------------------------------------------

    text category.upper():

        xalign 0.5
        ypos 25

        size 32
        font archive_header_font
        color "#E8E2D6"


    if artwork:

        # ------------------------------------------------------
        # CURRENT ARTWORK
        # ------------------------------------------------------

        add Transform(
            artwork[current_index],
            xysize=(960, 450),
            fit="contain"
        ):

            xpos 640
            ypos 325

            xanchor 0.5
            yanchor 0.5


        # ------------------------------------------------------
        # PREVIOUS IMAGE
        # ------------------------------------------------------

        textbutton "❮":

            style "archive_arrow_button"
            text_style "archive_arrow_button_text"

            xpos 125
            ypos 325

            xanchor 0.5
            yanchor 0.5

            sensitive current_index > 0

            action SetScreenVariable(
                "current_index", current_index - 1
            )


        # ------------------------------------------------------
        # NEXT IMAGE
        # ------------------------------------------------------

        textbutton "❯":

            style "archive_arrow_button"
            text_style "archive_arrow_button_text"

            xpos 1155
            ypos 325

            xanchor 0.5
            yanchor 0.5

            sensitive current_index < len(artwork) - 1

            action SetScreenVariable(
                "current_index", current_index + 1
            )


        # ------------------------------------------------------
        # IMAGE COUNTER
        # ------------------------------------------------------

        text "[current_index + 1] / [len(artwork)]":

            xalign 0.5
            ypos 570

            size 20
            color "#E8E2D6"


        # ------------------------------------------------------
        # KEYBOARD NAVIGATION
        # ------------------------------------------------------

        key "K_LEFT" action If(
            current_index > 0,
            SetScreenVariable("current_index", current_index - 1),
            NullAction()
        )

        key "K_RIGHT" action If(
            current_index < len(artwork) - 1,
            SetScreenVariable("current_index", current_index + 1),
            NullAction()
        )


    else:

        text "No images available.":

            align (0.5, 0.5)

            size 28
            color "#E8E2D6"


    # ----------------------------------------------------------
    # RETURN BUTTON
    # ----------------------------------------------------------

    textbutton "Return":

        style "archive_return_button"
        text_style "archive_return_button_text"

        xalign 0.5
        ypos 600

        action ShowMenu("development_archive")



# ==============================================================
# CATEGORY BUTTON STYLE
# ==============================================================

style archive_button is button:

    xsize 520
    ysize 100

    xalign 0.5

    padding (20, 20, 20, 20)

    idle_background Frame(
        "extras/extras_menu_button_idle.png",
        20, 20
    )

    hover_background Frame(
        "extras/extras_menu_button_hover.png",
        20, 20
    )


style archive_button_text is button_text:

    size 32

    idle_color "#51483C"
    hover_color "#30281F"
    font "fonts/ShipporiMincho-Bold.ttf"

    xalign 0.5
    yalign 0.5

    outlines []


# ==============================================================
# RETURN BUTTON STYLE
# ==============================================================

style archive_return_button is button:

    xsize 150
    ysize 65

    xalign 0.5

    padding (20, 20, 20, 20)

    idle_background Frame(
        "extras/extras_menu_button_idle.png",
        20, 20
    )

    hover_background Frame(
        "extras/extras_menu_button_hover.png",
        20, 20
    )


style archive_return_button_text is button_text:

    size 18
    font "fonts/ShipporiMincho-Bold.ttf"
    idle_color "#302B24"
    hover_color "#1C1915"

    xalign 0.5
    yalign 0.5

    outlines []


# ==============================================================
# ARROW BUTTON STYLE
# ==============================================================

style archive_arrow_button is button:

    xsize 65
    ysize 100

    background None

    padding (0, 0, 0, 0)


style archive_arrow_button_text is button_text:

    size 52

    xalign 0.5
    yalign 0.5

    idle_color "#FFFFFF"
    hover_color "#CCCCCC"
    insensitive_color "#666666"

    outlines []

