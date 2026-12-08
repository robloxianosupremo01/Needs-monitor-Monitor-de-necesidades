# ============================================================
# Monitor de Necesidades para Monika After Story
# Creado por jin_zo_songs
# Con texto blanco y un sutil borde gris para legibilidad perfecta en cualquier fondo
# ============================================================

init -990 python:

    # Variable de idioma para el monitor (por defecto español o inglés)
    if not hasattr(persistent, "monitor_language") or persistent.monitor_language is None:
        persistent.monitor_language = "es"

    def monitor_set_language(language):
        persistent.monitor_language = language
        renpy.save_persistent()
        renpy.restart_interaction()

    # --- COLORES DE LAS BARRAS ---
    def get_bar_colors():
        food = getattr(persistent, "monitor_col_food", "#FF7597")
        bath = getattr(persistent, "monitor_col_bath", "#75B7FF")
        sleep = getattr(persistent, "monitor_col_sleep", "#FFD166")

        is_dark = False
        if getattr(persistent, "_mas_dark_mode_enabled", False):
            is_dark = True
        try:
            if hasattr(store, "cozy_dark_mode") and store.cozy_dark_mode:
                is_dark = True
        except Exception:
            pass
        try:
            if 'qc_settings_button_dark' in globals() or hasattr(store, "qc_settings_button_dark"):
                is_dark = True
        except Exception:
            pass

        bar_bg = "#261a35" if is_dark else "#d0c0e2"

        return {
            "food": food,
            "bath": bath,
            "sleep": sleep,
            "bar_bg": bar_bg
        }

    # Variables temporales para los valores RGB (0-255) de las barras
    if not hasattr(store, "_m_slider_r"): store._m_slider_r = 255
    if not hasattr(store, "_m_slider_g"): store._m_slider_g = 117
    if not hasattr(store, "_m_slider_b"): store._m_slider_b = 151

    def hex_to_rgb(hex_str):
        if not hex_str: return (255, 117, 151)
        hex_str = hex_str.lstrip('#')
        try:
            return tuple(int(hex_str[i:i+2], 16) for i in (0, 2, 4))
        except:
            return (255, 117, 151)

    def rgb_to_hex(rgb):
        return "#{:02x}{:02x}{:02x}".format(int(rgb[0]), int(rgb[1]), int(rgb[2])).upper()

    def sync_with_mas_theme():
        persistent.monitor_col_food = None
        persistent.monitor_col_bath = None
        persistent.monitor_col_sleep = None

        renpy.save_persistent()
        renpy.restart_interaction()

    def set_editing_target(target):
        store._monitor_editing_target = target
        current_hex = "#FF7597"
        colors = get_bar_colors()
        if target == "food": current_hex = colors["food"]
        elif target == "bath": current_hex = colors["bath"]
        elif target == "sleep": current_hex = colors["sleep"]

        r, g, b = hex_to_rgb(current_hex)
        store._m_slider_r = r
        store._m_slider_g = g
        store._m_slider_b = b
        renpy.restart_interaction()

    def modify_rgb_value(channel, amount):
        if channel == 'r':
            store._m_slider_r = max(0, min(255, store._m_slider_r + amount))
        elif channel == 'g':
            store._m_slider_g = max(0, min(255, store._m_slider_g + amount))
        elif channel == 'b':
            store._m_slider_b = max(0, min(255, store._m_slider_b + amount))

        target = getattr(store, "_monitor_editing_target", "food")
        new_hex = rgb_to_hex((store._m_slider_r, store._m_slider_g, store._m_slider_b))

        if target == "food": persistent.monitor_col_food = new_hex
        elif target == "bath": persistent.monitor_col_bath = new_hex
        elif target == "sleep": persistent.monitor_col_sleep = new_hex

        renpy.save_persistent()
        renpy.restart_interaction()

    if not hasattr(store, "_monitor_editing_target"):
        store._monitor_editing_target = "food"

    def get_monitor_name():
        if persistent.monitor_language == "en":
            return "Needs Monitor"
        return "Monitor de Necesidades"

    def get_monitor_description():
        if persistent.monitor_language == "en":
            return (
                "Adds status bars (Hunger, Hygiene, Sleep) and an interactive floating control menu.\n"
                "Includes background tracking, native menu theme inheritance, and compatibility features.\n"
                "Note: At least one submod from each category is required for this submod to work.\n\n"
                "Compatible mods:\n"
                "• {a=https://github.com/zer0fixer/MAS-Extraplus}{i}{u}Extra+{/u}{/i}{/a} (hunger)\n"
                "• {a=https://www.reddit.com/r/MASFandom/comments/1xmdd8a/lets_play_house_an_acts_of_love_and_service_submod/}{i}{u}Let's Play House{/u}{/i}{/a} (hunger and hygiene / TOTALLY NECESSARY)\n"
                "• {a=https://www.reddit.com/r/MASFandom/comments/1u4ytb3/more_meals_submod/}{i}{u}More Meals{/u}{/i}{/a} (hunger)\n"
                "• {a=https://www.reddit.com/r/MASFandom/comments/1w7b442/nap_with_monika_submod_release/?share_id=dGvXourlp2DsqULd9T1jh&utm_content=2&utm_medium=android_app&utm_name=androidcss&utm_source=share&utm_term=1}{i}{u}Nap with Monika{/u}{/i}{/a} (sleep)\n"
                "• {a=https://www.reddit.com/r/MASFandom/comments/1uiyb8l/yes_chibika_now_we_can_under_the_same_blanket/}{i}{u}Under the Same Blanket{/u}{/i}{/a} (sleep)\n"
                "• {a=https://www.reddit.com/r/MASFandom/comments/1wq4l3r/under_the_same_blanket_stars_blanket_version/}{i}{u}Under the Same Blanket - Stars Blanket version{/u}{/i}{/a} (sleep)"
            )
        else:
            return (
                "Añade barras de estado (Hambre, Higiene, Sueño) y un menú de control flotante interactivo.\n"
                "Incluye seguimiento en segundo plano, herencia nativa de temas de menú y compatibilidades.\n"
                "Nota: Se requiere al menos un submod de cada categoría para que este submod funcione.\n\n"
                "Mods compatibles:\n"
                "• {a=https://github.com/zer0fixer/MAS-Extraplus}{i}{u}Extra+{/u}{/i}{/a} (hambre)\n"
                "• {a=https://www.reddit.com/r/MASFandom/comments/1xmdd8a/lets_play_house_an_acts_of_love_and_service_submod/}{i}{u}Let's Play House{/u}{/i}{/a} (hambre e higiene / TOTALMENTE NECESARIO)\n"
                "• {a=https://www.reddit.com/r/MASFandom/comments/1u4ytb3/more_meals_submod/}{i}{u}More Meals{/u}{/i}{/a} (hambre)\n"
                "• {a=https://www.reddit.com/r/MASFandom/comments/1w7b442/nap_with_monika_submod_release/?share_id=dGvXourlp2DsqULd9T1jh&utm_content=2&utm_medium=android_app&utm_name=androidcss&utm_source=share&utm_term=1}{i}{u}Nap with Monika{/u}{/i}{/a} (sueño)\n"
                "• {a=https://www.reddit.com/r/MASFandom/comments/1uiyb8l/yes_chibika_now_we_can_under_the_same_blanket/}{i}{u}Under the Same Blanket{/u}{/i}{/a} (sueño)\n"
                "• {a=https://www.reddit.com/r/MASFandom/comments/1wq4l3r/under_the_same_blanket_stars_blanket_version/}{i}{u}Under the Same Blanket - Stars Blanket version{/u}{/i}{/a} (sueño)"
            )

    store.mas_submod_utils.Submod(
        author="jin_zo_songs",
        name=get_monitor_name(),
        description=get_monitor_description(),
        version="1.0.0",
        settings_pane="monitor_settings_pane"
    )

init -989 python:
    import datetime

    if persistent.stat_comida is None:
        persistent.stat_comida = 100.0
    if persistent.stat_bano is None:
        persistent.stat_bano = 100.0
    if persistent.stat_sueno is None:
        persistent.stat_sueno = 100.0

    if persistent.show_status_bars is None:
        persistent.show_status_bars = True

    # Modos de Falling sleep: "nap", "utsb", "none", "both"
    MONITOR_FALLING_SLEEP_MODES = ["nap", "utsb", "none", "both"]
    if not hasattr(persistent, "monitor_falling_sleep_mode") or persistent.monitor_falling_sleep_mode not in MONITOR_FALLING_SLEEP_MODES:
        persistent.monitor_falling_sleep_mode = "nap"

    def cycle_falling_sleep_mode():
        current = getattr(persistent, "monitor_falling_sleep_mode", "nap")
        if current not in MONITOR_FALLING_SLEEP_MODES:
            idx = 0
        else:
            idx = (MONITOR_FALLING_SLEEP_MODES.index(current) + 1) % len(MONITOR_FALLING_SLEEP_MODES)
        persistent.monitor_falling_sleep_mode = MONITOR_FALLING_SLEEP_MODES[idx]
        renpy.save_persistent()
        renpy.restart_interaction()

    def get_falling_sleep_mode_label():
        mode = getattr(persistent, "monitor_falling_sleep_mode", "nap")
        is_en = (persistent.monitor_language == "en")
        if mode == "nap":
            return "nap"
        elif mode == "utsb":
            return "utsb"
        elif mode == "none":
            return "none"
        elif mode == "both":
            return "both" if is_en else "ambos"
        return "nap"

    # Sonido de hambre al llegar a 15%: prendido / apagado
    if not hasattr(persistent, "monitor_hunger_sound_enabled") or persistent.monitor_hunger_sound_enabled is None:
        persistent.monitor_hunger_sound_enabled = True

    def toggle_hunger_sound_mode():
        current = bool(getattr(persistent, "monitor_hunger_sound_enabled", True))
        persistent.monitor_hunger_sound_enabled = not current
        if not persistent.monitor_hunger_sound_enabled and "_funny_reset_hunger_sound_state" in globals():
            globals()["_funny_reset_hunger_sound_state"]()
        renpy.save_persistent()
        renpy.restart_interaction()

    def get_hunger_sound_mode_label():
        is_enabled = bool(getattr(persistent, "monitor_hunger_sound_enabled", True))
        is_en = (persistent.monitor_language == "en")
        if is_enabled:
            return "on" if is_en else "prendido"
        return "off" if is_en else "apagado"

    # Bostezos al llegar el sueño a <= 10%: prendido / apagado
    if not hasattr(persistent, "monitor_yawns_enabled") or persistent.monitor_yawns_enabled is None:
        persistent.monitor_yawns_enabled = True

    def toggle_yawns_mode():
        current = bool(getattr(persistent, "monitor_yawns_enabled", True))
        persistent.monitor_yawns_enabled = not current
        if not persistent.monitor_yawns_enabled and "_funny_reset_yawn_state" in globals():
            globals()["_funny_reset_yawn_state"]()
        renpy.save_persistent()
        renpy.restart_interaction()

    def get_yawns_mode_label():
        is_enabled = bool(getattr(persistent, "monitor_yawns_enabled", True))
        is_en = (persistent.monitor_language == "en")
        if is_enabled:
            return "on" if is_en else "prendido"
        return "off" if is_en else "apagado"

    valid_monitor_positions = [0, 1, 2, 3, 4, 5, 6, 7]
    if persistent.monitor_button_pos is None:
        persistent.monitor_button_pos = 2
    elif persistent.monitor_button_pos not in valid_monitor_positions:
        persistent.monitor_button_pos = 2

    if persistent.monitor_button_hidden is None:
        persistent.monitor_button_hidden = False

    def monitor_set_position(position):
        persistent.monitor_button_pos = position
        persistent.monitor_button_hidden = False
        monitor_sync_journal_position()
        renpy.save_persistent()
        renpy.restart_interaction()

    def monitor_hide_button():
        persistent.monitor_button_hidden = True
        monitor_sync_journal_position()
        renpy.save_persistent()
        renpy.restart_interaction()

    def monitor_button_ypos():
        pos_map = {0: 15, 1: 55, 2: 95, 3: 135, 4: 175, 5: 215, 6: 255, 7: 295}
        return pos_map.get(persistent.monitor_button_pos, 95)

    def monitor_sync_journal_position():
        if not hasattr(store, "journal_left_stack_ypos"):
            return

        old_ypos = getattr(store, "_monitor_journal_registered_ypos", None)
        if old_ypos is not None:
            try:
                while old_ypos in store.journal_left_stack_ypos:
                    store.journal_left_stack_ypos.remove(old_ypos)
            except (AttributeError, ValueError):
                pass
        store._monitor_journal_registered_ypos = None

        if persistent.monitor_button_hidden:
            return

        if hasattr(store, "journal_register_left_button"):
            ypos = monitor_button_ypos() + 35
            store.journal_register_left_button(ypos)
            store._monitor_journal_registered_ypos = ypos

    def toggle_status_bars():
        persistent.show_status_bars = not persistent.show_status_bars
        renpy.restart_interaction()

    # --- FUNCIÓN DE ACTUALIZACIÓN EN VIVO (SINCRONIZADA CON MARCA DE TIEMPO) ---
    def bajar_necesidades_en_vivo():
        # Solo drena sueño si NO está durmiendo ni acurrucado (la subida va en la integración)
        if not is_really_sleeping() and not is_cuddling_utcb():
            persistent.stat_sueno = max(0.0, persistent.stat_sueno - (100.0 / 960.0))

        persistent.stat_comida = max(0.0, persistent.stat_comida - (100.0 / 240.0))

        if not getattr(persistent, "hygiene_is_showering", False):
            persistent.stat_bano = max(0.0, persistent.stat_bano - (90.0 / 1440.0))

        persistent.monitor_offline_last_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        renpy.restart_interaction()

    def monitor_text(text_id):
        lang = persistent.monitor_language
        if text_id == "settings_title":
            return "Needs Monitor Settings" if lang == "en" else "Ajustes del Monitor de Necesidades"
        elif text_id == "lang_label":
            return "Language:" if lang == "en" else "Idioma:"
        elif text_id == "pos_label":
            return "Button Position:" if lang == "en" else "Posición del botón:"
        elif text_id == "hide_btn":
            return "Hide Button" if lang == "en" else "Ocultar botón"
        elif text_id == "close_btn":
            return "Close" if lang == "en" else "Cerrar"
        return text_id

# --- WIDGET DE BARRAS DE ESTADO (Texto blanco con borde gris sutil) ---
screen status_bars_overlay():
    zorder 50

    if persistent.show_status_bars:
        timer 60.0 action Function(bajar_necesidades_en_vivo) repeat True

        python:
            colors = get_bar_colors()

        frame:
            xalign 0.98
            yalign 0.05
            padding (14, 12)

            vbox:
                spacing 6
                xsize 160

                # HAMBRE
                vbox:
                    spacing 2
                    hbox:
                        text ("Hunger" if persistent.monitor_language == "en" else "Hambre") color "#FFFFFF" outlines [(1, "#444444", 0, 0)] size 12 font "gui/font/Aller_Rg.ttf" yalign 0.5
                        text "{}%".format(int(persistent.stat_comida)) color "#FFFFFF" outlines [(1, "#444444", 0, 0)] size 11 font "gui/font/Aller_Rg.ttf" xalign 1.0 yalign 0.5
                    bar:
                        value persistent.stat_comida
                        range 100
                        xmaximum 160
                        ymaximum 8
                        left_bar Solid(colors["food"])
                        right_bar Solid(colors["bar_bg"])

                # HIGIENE
                vbox:
                    spacing 2
                    hbox:
                        text ("Hygiene" if persistent.monitor_language == "en" else "Higiene") color "#FFFFFF" outlines [(1, "#444444", 0, 0)] size 12 font "gui/font/Aller_Rg.ttf" yalign 0.5
                        text "{}%".format(int(persistent.stat_bano)) color "#FFFFFF" outlines [(1, "#444444", 0, 0)] size 11 font "gui/font/Aller_Rg.ttf" xalign 1.0 yalign 0.5
                    bar:
                        value persistent.stat_bano
                        range 100
                        xmaximum 160
                        ymaximum 8
                        left_bar Solid(colors["bath"])
                        right_bar Solid(colors["bar_bg"])

                # SUEÑO
                vbox:
                    spacing 2
                    hbox:
                        text ("Sleep" if persistent.monitor_language == "en" else "Sueño") color "#FFFFFF" outlines [(1, "#444444", 0, 0)] size 12 font "gui/font/Aller_Rg.ttf" yalign 0.5
                        text "{}%".format(int(persistent.stat_sueno)) color "#FFFFFF" outlines [(1, "#444444", 0, 0)] size 11 font "gui/font/Aller_Rg.ttf" xalign 1.0 yalign 0.5
                    bar:
                        value persistent.stat_sueno
                        range 100
                        xmaximum 160
                        ymaximum 8
                        left_bar Solid(colors["sleep"])
                        right_bar Solid(colors["bar_bg"])

# --- BOTÓN IZQUIERDO Y MENÚ DESPLEGABLE INTERACTIVO ---
screen monitor_toggle_button():
    zorder 16

    if not persistent.monitor_button_hidden:
        if mas_HKBIsVisible() and store.mas_submod_utils.current_label != "mas_piano_setupstart":
            textbutton "Monitor":
                style "hkb_button"
                xpos 0.05
                ypos monitor_button_ypos()
                action Show("monitor_quick_menu")

# --- MENÚ FLOTANTE PRINCIPAL ---
screen monitor_quick_menu():
    modal True
    zorder 200

    python:
        if persistent._mas_dark_mode_enabled or ('qc_settings_button_dark' in globals()):
            _m_btn = "qc_settings_button_dark" if 'qc_settings_button_dark' in globals() else "generic_button_dark"
            _m_txt = "qc_settings_button_text_dark" if 'qc_settings_button_text_dark' in globals() else "generic_button_text_dark"
            _m_lbl = "qc_settings_text_dark" if 'qc_settings_text' in globals() else "generic_button_text_light"
        else:
            _m_btn = "qc_settings_button" if 'qc_settings_button' in globals() else "generic_button_light"
            _m_txt = "qc_settings_button_text" if 'qc_settings_button_text' in globals() else "generic_button_text_light"
            _m_lbl = "qc_settings_text" if 'qc_settings_text' in globals() else "generic_button_text_light"

        is_en = (persistent.monitor_language == "en")
        toggle_text = ("Hide Bars" if persistent.show_status_bars else "Show Bars") if is_en else ("Ocultar barras" if persistent.show_status_bars else "Mostrar barras")

    frame:
        padding (25, 20, 25, 20)
        xalign 0.5
        yalign 0.5
        xsize 320

        vbox:
            spacing 8
            xalign 0.5

            text ("Needs Monitor" if is_en else "Monitor de Necesidades") style _m_lbl xalign 0.5
            null height 4

            textbutton toggle_text:
                style _m_btn text_style _m_txt xalign 0.5
                action Function(toggle_status_bars)

            textbutton ("Customize Colors..." if is_en else "Personalizar colores..."):
                style _m_btn text_style _m_txt xalign 0.5
                action Show("monitor_customize_menu")

            textbutton "Funny":
                style _m_btn text_style _m_txt xalign 0.5
                action [Hide("monitor_quick_menu"), Show("monitor_funny_menu")]

            null height 4
            textbutton ("Close" if is_en else "Cerrar"):
                style _m_btn text_style _m_txt xalign 0.5
                action Hide("monitor_quick_menu")

# --- MENÚ FUNNY ---
screen monitor_funny_menu():
    modal True
    zorder 210

    python:
        if persistent._mas_dark_mode_enabled or ('qc_settings_button_dark' in globals()):
            _m_btn = "qc_settings_button_dark" if 'qc_settings_button_dark' in globals() else "generic_button_dark"
            _m_txt = "qc_settings_button_text_dark" if 'qc_settings_button_text_dark' in globals() else "generic_button_text_dark"
            _m_lbl = "qc_settings_text_dark" if 'qc_settings_text' in globals() else "generic_button_text_light"
        else:
            _m_btn = "qc_settings_button" if 'qc_settings_button' in globals() else "generic_button_light"
            _m_txt = "qc_settings_button_text" if 'qc_settings_button_text' in globals() else "generic_button_text_light"
            _m_lbl = "qc_settings_text" if 'qc_settings_text' in globals() else "generic_button_text_light"

        is_en = (persistent.monitor_language == "en")
        mode_label = get_falling_sleep_mode_label()
        hunger_sound_label = get_hunger_sound_mode_label()
        hunger_sound_title = ("hunger sound" if is_en else "sonido de hambre")
        yawns_label = get_yawns_mode_label()
        yawns_title = ("yawns" if is_en else "bostezos")

    frame:
        padding (25, 20, 25, 20)
        xalign 0.5
        yalign 0.5
        xsize 380

        vbox:
            spacing 8
            xalign 0.5

            text "Funny" style _m_lbl xalign 0.5
            null height 4

            hbox:
                xalign 0.5
                spacing 10
                text "falling sleep" style _m_lbl yalign 0.5
                textbutton mode_label:
                    style _m_btn text_style _m_txt xsize 95 yalign 0.5
                    action Function(cycle_falling_sleep_mode)

            hbox:
                xalign 0.5
                spacing 10
                text hunger_sound_title style _m_lbl yalign 0.5
                textbutton hunger_sound_label:
                    style _m_btn text_style _m_txt xsize 105 yalign 0.5
                    action Function(toggle_hunger_sound_mode)

            hbox:
                xalign 0.5
                spacing 10
                text yawns_title style _m_lbl yalign 0.5
                textbutton yawns_label:
                    style _m_btn text_style _m_txt xsize 105 yalign 0.5
                    action Function(toggle_yawns_mode)

            null height 6
            textbutton ("Back" if is_en else "Regresar"):
                style _m_btn text_style _m_txt xalign 0.5
                action [Hide("monitor_funny_menu"), Show("monitor_quick_menu")]

# --- MENÚ 1: SELECCIONAR QUÉ ELEMENTO MODIFICAR ---
screen monitor_customize_menu():
    modal True
    zorder 210

    python:
        if persistent._mas_dark_mode_enabled or ('qc_settings_button_dark' in globals()):
            _m_btn = "qc_settings_button_dark" if 'qc_settings_button_dark' in globals() else "generic_button_dark"
            _m_txt = "qc_settings_button_text_dark" if 'qc_settings_button_text_dark' in globals() else "generic_button_text_dark"
            _m_lbl = "qc_settings_text_dark" if 'qc_settings_text' in globals() else "generic_button_text_light"
        else:
            _m_btn = "qc_settings_button" if 'qc_settings_button' in globals() else "generic_button_light"
            _m_txt = "qc_settings_button_text" if 'qc_settings_button_text' in globals() else "generic_button_text_light"
            _m_lbl = "qc_settings_text" if 'qc_settings_text' in globals() else "generic_button_text_light"

        is_en = (persistent.monitor_language == "en")

    frame:
        padding (25, 20, 25, 20)
        xalign 0.5
        yalign 0.5
        xsize 320

        vbox:
            spacing 6
            xalign 0.5

            text ("Select Element to Edit" if is_en else "Elige elemento a editar") style _m_lbl xalign 0.5
            null height 4

            textbutton ("Hunger Bar" if is_en else "Barra de Hambre"):
                style _m_btn text_style _m_txt xalign 0.5
                action [Function(set_editing_target, "food"), Hide("monitor_customize_menu"), Show("monitor_color_slider_menu")]

            textbutton ("Hygiene Bar" if is_en else "Barra de Higiene"):
                style _m_btn text_style _m_txt xalign 0.5
                action [Function(set_editing_target, "bath"), Hide("monitor_customize_menu"), Show("monitor_color_slider_menu")]

            textbutton ("Sleep Bar" if is_en else "Barra de Sueño"):
                style _m_btn text_style _m_txt xalign 0.5
                action [Function(set_editing_target, "sleep"), Hide("monitor_customize_menu"), Show("monitor_color_slider_menu")]

            null height 4
            textbutton ("Back" if is_en else "Regresar"):
                style _m_btn text_style _m_txt xalign 0.5
                action [Hide("monitor_customize_menu"), Show("monitor_quick_menu")]

# --- MENÚ 2: SELECTOR DE COLOR POR BOTONES DE INCREMENTO (+ y -) ---
screen monitor_color_slider_menu():
    modal True
    zorder 220

    python:
        if persistent._mas_dark_mode_enabled or ('qc_settings_button_dark' in globals()):
            _m_btn = "qc_settings_button_dark" if 'qc_settings_button_dark' in globals() else "generic_button_dark"
            _m_txt = "qc_settings_button_text_dark" if 'qc_settings_button_text_dark' in globals() else "generic_button_text_dark"
            _m_lbl = "qc_settings_text_dark" if 'qc_settings_text' in globals() else "generic_button_text_light"
        else:
            _m_btn = "qc_settings_button" if 'qc_settings_button' in globals() else "generic_button_light"
            _m_txt = "qc_settings_button_text" if 'qc_settings_button_text' in globals() else "generic_button_text_light"
            _m_lbl = "qc_settings_text" if 'qc_settings_text' in globals() else "generic_button_text_light"

        is_en = (persistent.monitor_language == "en")
        current_hex = rgb_to_hex((store._m_slider_r, store._m_slider_g, store._m_slider_b))

    frame:
        padding (25, 20, 25, 20)
        xalign 0.5
        yalign 0.5
        xsize 360

        vbox:
            spacing 6
            xalign 0.5

            text ("Color Adjuster" if is_en else "Ajuste de Color") style _m_lbl xalign 0.5
            null height 2

            # VISTA PREVIA DEL COLOR
            hbox:
                xalign 0.5
                spacing 10
                text ("Resultado:" if not is_en else "Result:") style _m_lbl size 13 yalign 0.5
                frame:
                    xsize 120
                    ysize 25
                    background Solid(current_hex)
                    text current_hex style _m_lbl size 11 xalign 0.5 yalign 0.5

            null height 4

            # CONTROL ROJO (R)
            hbox:
                xalign 0.5
                spacing 10
                text "Rojo (R): [store._m_slider_r]" style _m_lbl size 12 yalign 0.5
                textbutton "-10" action Function(modify_rgb_value, 'r', -10) style _m_btn text_style _m_txt xsize 45 ysize 26
                textbutton "+10" action Function(modify_rgb_value, 'r', 10) style _m_btn text_style _m_txt xsize 45 ysize 26

            # CONTROL VERDE (G)
            hbox:
                xalign 0.5
                spacing 10
                text "Verde (G): [store._m_slider_g]" style _m_lbl size 12 yalign 0.5
                textbutton "-10" action Function(modify_rgb_value, 'g', -10) style _m_btn text_style _m_txt xsize 45 ysize 26
                textbutton "+10" action Function(modify_rgb_value, 'g', 10) style _m_btn text_style _m_txt xsize 45 ysize 26

            # CONTROL AZUL (B)
            hbox:
                xalign 0.5
                spacing 10
                text "Azul (B): [store._m_slider_b]" style _m_lbl size 12 yalign 0.5
                textbutton "-10" action Function(modify_rgb_value, 'b', -10) style _m_btn text_style _m_txt xsize 45 ysize 26
                textbutton "+10" action Function(modify_rgb_value, 'b', 10) style _m_btn text_style _m_txt xsize 45 ysize 26

            null height 6
            textbutton ("Back" if is_en else "Regresar"):
                style _m_btn text_style _m_txt xalign 0.5
                action [Hide("monitor_color_slider_menu"), Show("monitor_customize_menu")]

# --- PANEL DE AJUSTES EN EL MENÚ DE SUBMODS ---
screen monitor_settings_pane():

    python:
        if persistent._mas_dark_mode_enabled or ('qc_submod_settings_button_dark' in globals()):
            _btn_style = "qc_submod_settings_button_dark" if 'qc_submod_settings_button_dark' in globals() else "generic_button_dark"
            _txt_style = "qc_submod_settings_text_dark" if 'qc_submod_settings_text_dark' in globals() else "generic_button_text_light"
        else:
            _btn_style = "qc_submod_settings_button" if 'qc_submod_settings_button' in globals() else "generic_button_light"
            _txt_style = "qc_submod_settings_text" if 'qc_submod_settings_text' in globals() else "generic_button_text_light"

    textbutton ("Submod Settings" if persistent.monitor_language == "en" else "Ajustes del submod"):
        style _btn_style
        text_style _txt_style
        action Show("monitor_settings_window")

screen monitor_settings_window():
    modal True
    zorder 200

    python:
        if persistent._mas_dark_mode_enabled or ('qc_settings_button_dark' in globals()):
            _m_btn = "qc_settings_button_dark" if 'qc_settings_button_dark' in globals() else "generic_button_dark"
            _m_txt = "qc_settings_button_text_dark" if 'qc_settings_button_text_dark' in globals() else "generic_button_text_dark"
            _m_lbl = "qc_settings_text_dark" if 'qc_settings_text' in globals() else "generic_button_text_light"
        else:
            _m_btn = "qc_settings_button" if 'qc_settings_button' in globals() else "generic_button_light"
            _m_txt = "qc_settings_button_text" if 'qc_settings_button_text' in globals() else "generic_button_text_light"
            _m_lbl = "qc_settings_text" if 'qc_settings_text' in globals() else "generic_button_text_light"

        _pos_prefix = "Position " if persistent.monitor_language == "en" else "Posición "

    frame:
        padding (25, 20, 25, 20)
        xalign 0.5
        yalign 0.5

        vbox:
            spacing 8
            xalign 0.5

            text monitor_text("settings_title") style _m_lbl xalign 0.5
            null height 8

            text monitor_text("lang_label") style _m_lbl xalign 0.5

            textbutton "English":
                style _m_btn text_style _m_txt xalign 0.5
                sensitive (persistent.monitor_language != "en")
                action Function(monitor_set_language, "en")

            textbutton "Español":
                style _m_btn text_style _m_txt xalign 0.5
                sensitive (persistent.monitor_language != "es")
                action Function(monitor_set_language, "es")

            null height 8
            text monitor_text("pos_label") style _m_lbl xalign 0.5

            textbutton "{}1".format(_pos_prefix):
                style _m_btn text_style _m_txt xalign 0.5
                sensitive (persistent.monitor_button_hidden or persistent.monitor_button_pos != 0)
                action Function(monitor_set_position, 0)
            textbutton "{}2".format(_pos_prefix):
                style _m_btn text_style _m_txt xalign 0.5
                sensitive (persistent.monitor_button_hidden or persistent.monitor_button_pos != 1)
                action Function(monitor_set_position, 1)
            textbutton "{}3".format(_pos_prefix):
                style _m_btn text_style _m_txt xalign 0.5
                sensitive (persistent.monitor_button_hidden or persistent.monitor_button_pos != 2)
                action Function(monitor_set_position, 2)
            textbutton "{}4".format(_pos_prefix):
                style _m_btn text_style _m_txt xalign 0.5
                sensitive (persistent.monitor_button_hidden or persistent.monitor_button_pos != 3)
                action Function(monitor_set_position, 3)
            textbutton "{}5".format(_pos_prefix):
                style _m_btn text_style _m_txt xalign 0.5
                sensitive (persistent.monitor_button_hidden or persistent.monitor_button_pos != 4)
                action Function(monitor_set_position, 4)
            textbutton "{}6".format(_pos_prefix):
                style _m_btn text_style _m_txt xalign 0.5
                sensitive (persistent.monitor_button_hidden or persistent.monitor_button_pos != 5)
                action Function(monitor_set_position, 5)
            textbutton "{}7".format(_pos_prefix):
                style _m_btn text_style _m_txt xalign 0.5
                sensitive (persistent.monitor_button_hidden or persistent.monitor_button_pos != 6)
                action Function(monitor_set_position, 6)
            textbutton "{}8".format(_pos_prefix):
                style _m_btn text_style _m_txt xalign 0.5
                sensitive (persistent.monitor_button_hidden or persistent.monitor_button_pos != 7)
                action Function(monitor_set_position, 7)

            textbutton monitor_text("hide_btn"):
                style _m_btn text_style _m_txt xalign 0.5
                sensitive (not persistent.monitor_button_hidden)
                action Function(monitor_hide_button)

            null height 10
            textbutton monitor_text("close_btn"):
                style _m_btn text_style _m_txt xalign 0.5
                action Hide("monitor_settings_window")

init 5 python:
    if "status_bars_overlay" not in config.overlay_screens:
        config.overlay_screens.append("status_bars_overlay")
    if "monitor_toggle_button" not in config.overlay_screens:
        config.overlay_screens.append("monitor_toggle_button")

    monitor_sync_journal_position()