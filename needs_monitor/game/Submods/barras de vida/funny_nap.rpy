# ============================================================
# Disparador automático de Siesta al llegar Sueño a 0% visual
# Con cooldown compartido de 60s SOLO si al despertar la barra está en 0%
# Archivo: funny_1.rpy
# Creado por jin_zo_songs
# ============================================================

init -980 python:
    import time

    _funny1_nap_triggered = False
    _funny1_last_dream_line = None

    if "_funny_shared_cooldown_until" not in globals():
        _funny_shared_cooldown_until = 0.0

    if "_funny_sleep_in_progress" not in globals():
        _funny_sleep_in_progress = False

    if "_funny_both_chosen_runner" not in globals():
        _funny_both_chosen_runner = None

    FUNNY_SHARED_WAKE_COOLDOWN_SECONDS = 60.0

    _funny1_dream_lines_es = [
        ("5hub", "Estaba soñando con nuestro futuro juntos..."),
        ("1ekb", "Soñaba que estábamos pasando el día tranquilos, tú y yo..."),
        ("5lubsb", "Estaba teniendo un sueño muy lindo contigo, [player]..."),
        ("1eka", "Me quedé pensando en cosas bonitas mientras dormía..."),
        ("2ekb", "Creo que soñé que estábamos descansando sin preocupaciones...")
    ]

    _funny1_dream_lines_en = [
        ("5hub", "I was dreaming about our future together..."),
        ("1ekb", "I dreamed we were just spending a quiet day together, you and me..."),
        ("5lubsb", "I was having a really sweet dream with you, [player]..."),
        ("1eka", "I drifted off thinking about nice things while sleeping..."),
        ("2ekb", "I think I dreamed we were resting without a care in the world...")
    ]

    def _funny1_get_sleep_pct():
        sueno = getattr(persistent, "stat_sueno", 100.0)
        if sueno is None:
            sueno = 100.0
        try:
            return int(float(sueno))
        except Exception:
            return 100

    def _funny_shared_apply_post_wake_cooldown(seconds=FUNNY_SHARED_WAKE_COOLDOWN_SECONDS):
        # Solo aplica espera de 60s si al despertar la barra estaba en 0%
        if _funny1_get_sleep_pct() <= 0:
            globals()["_funny_shared_cooldown_until"] = time.time() + float(seconds)
        else:
            globals()["_funny_shared_cooldown_until"] = 0.0

    def _funny_shared_in_cooldown():
        if _funny1_get_sleep_pct() > 0:
            globals()["_funny_shared_cooldown_until"] = 0.0
            return False
        return time.time() < float(globals().get("_funny_shared_cooldown_until", 0.0))

    def _funny1_get_player_name():
        try:
            if hasattr(store, "mas_get_player_nickname"):
                nick = store.mas_get_player_nickname()
                if nick:
                    return str(nick)
        except Exception:
            pass
        return str(getattr(store, "player", "player"))

    def _funny1_format_text(text):
        if not text:
            return ""
        p_name = _funny1_get_player_name()
        return text.replace("[player]", p_name)

    def _funny1_is_en():
        return getattr(persistent, "monitor_language", "es") == "en"

    def _funny1_text(key):
        is_en = _funny1_is_en()
        if key == "yawn":
            raw = "*yawn*..." if is_en else "*bostezo*..."
        elif key == "fell_asleep":
            raw = "Sorry, [player], I think I fell asleep..." if is_en else "Lo siento, [player], creo que me quedé dormida..."
        elif key == "where_were_we":
            raw = "Where were we?" if is_en else "¿En qué estábamos?"
        else:
            raw = ""
        return _funny1_format_text(raw)

    def _funny1_pick_dream_line():
        global _funny1_last_dream_line
        source_pool = _funny1_dream_lines_en if _funny1_is_en() else _funny1_dream_lines_es
        pool = [item for item in source_pool if item[1] != _funny1_last_dream_line]
        if not pool:
            pool = source_pool
        chosen = renpy.random.choice(pool)
        _funny1_last_dream_line = chosen[1]
        return (chosen[0], _funny1_format_text(chosen[1]))

    def _funny1_fallback_resolve_runner():
        if "_funny_resolve_runner_for_zero" in globals():
            return globals()["_funny_resolve_runner_for_zero"]()

        mode = getattr(persistent, "monitor_falling_sleep_mode", "nap")
        if mode == "none":
            return None
        if mode in ("nap", "utsb"):
            return mode
        if mode == "both":
            chosen = globals().get("_funny_both_chosen_runner", None)
            if chosen not in ("nap", "utsb"):
                chosen = renpy.random.choice(["nap", "utsb"])
                globals()["_funny_both_chosen_runner"] = chosen
            return chosen
        return None

    def _funny1_check_sleep_zero():
        global _funny1_nap_triggered

        display_pct = _funny1_get_sleep_pct()

        # Reinicia el seguro cuando el número mostrado en pantalla vuelve a ser mayor que 0
        if display_pct > 0:
            _funny1_nap_triggered = False
            globals()["_funny_shared_cooldown_until"] = 0.0
            globals()["_funny_both_chosen_runner"] = None
            return

        if _funny_shared_in_cooldown():
            return

        if _funny1_nap_triggered:
            return

        if globals().get("_funny_sleep_in_progress", False):
            return

        if _funny1_fallback_resolve_runner() != "nap":
            return

        if main_menu:
            return

        if getattr(store.mas_globals, "dlg_workflow", False):
            return

        if renpy.get_screen("monika_stop_nap_button") is not None:
            return

        if renpy.get_screen("alan_sleeping_wake_up_screen") is not None:
            return

        try:
            if not mas_HKBIsVisible():
                return
        except Exception:
            pass

        if store.mas_submod_utils.current_label == "mas_piano_setupstart":
            return

        _funny1_nap_triggered = True
        globals()["_funny_sleep_in_progress"] = True
        globals()["_funny_both_chosen_runner"] = None
        renpy.jump("funny1_auto_nap_start")

screen funny1_sleep_zero_watcher():
    zorder 52
    timer 5.0 action Function(_funny1_check_sleep_zero) repeat True

init 5 python:
    if "funny1_sleep_zero_watcher" not in config.overlay_screens:
        config.overlay_screens.append("funny1_sleep_zero_watcher")

label funny1_auto_nap_start:
    $ mas_HKBRaiseShield()
    $ store.hkb_button.music_enabled = True
    $ store.mas_globals.dlg_workflow = True

    if hasattr(persistent, "_mas_nap_count"):
        $ persistent._mas_nap_count += 1

    # Salto directo a la escena de siesta saltándose los diálogos previos
    hide monika with dissolve
    show black zorder 50 with dissolve
    pause 0.4
    hide black with dissolve

    # Activa la imagen nm9 para que is_melixir_nap_active() en la integración reconozca la siesta
    show nm9 at zoomnt zorder 25 with dissolve

    show screen monika_stop_nap_button
    $ ui.interact()

    hide screen monika_stop_nap_button

    show nm6 at zoomnt zorder 25 with dissolve
    m "¿Hm?"
    m "..."

    show black zorder 50 with dissolve

    hide nm1
    hide nm2
    hide nm3
    hide nm4
    hide nm5
    hide nm6
    hide nm7
    hide nm8
    hide nm9

    show monika 5dso at t11 zorder MAS_MONIKA_Z
    with Dissolve(0.3)

    hide black with dissolve

    # 1. Primer diálogo: bostezo visual + acción escrita y disculpa
    $ _funny1_yawn_txt = _funny1_text("yawn")
    $ _funny1_sleep_txt = _funny1_text("fell_asleep")
    m 5dso "{w=0.35}"
    m 5huw "[_funny1_yawn_txt]"
    m 5ekb "[_funny1_sleep_txt]"

    # 2. Segundo diálogo aleatorio de sueño
    $ _dream_exp, _dream_line = _funny1_pick_dream_line()
    $ renpy.show("monika " + _dream_exp, at_list=[t11])
    m "[_dream_line]"

    # 3. Tercer diálogo
    $ _funny1_where_txt = _funny1_text("where_were_we")
    m 1eka "[_funny1_where_txt]"

    python:
        _funny_shared_apply_post_wake_cooldown(60.0)
        globals()["_funny1_nap_triggered"] = False
        globals()["_funny_sleep_in_progress"] = False

    $ mas_HKBDropShield()
    $ store.mas_globals.dlg_workflow = False

    jump ch30_loop