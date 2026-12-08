# ============================================================
# Disparador automático de Under the Same Blanket al llegar Sueño a 0%
# Cooldown compartido de 60s SOLO si al despertar la barra está en 0%
# Archivo: funny_utsb.rpy
# Creado por jin_zo_songs
# ============================================================

init -985 python:
    import datetime
    import time

    if "_funny_utsb_triggered" not in globals():
        _funny_utsb_triggered = False

    if "_funny_sleep_in_progress" not in globals():
        _funny_sleep_in_progress = False

    if "_funny_both_chosen_runner" not in globals():
        _funny_both_chosen_runner = None

    if "_funny_utsb_last_dream_line" not in globals():
        _funny_utsb_last_dream_line = None

    if "_funny_utsb_saved_desk_acs" not in globals():
        _funny_utsb_saved_desk_acs = []

    if "_funny_shared_cooldown_until" not in globals():
        _funny_shared_cooldown_until = 0.0

    FUNNY_SHARED_WAKE_COOLDOWN_SECONDS = 60.0

    _funny_utsb_dream_lines_es = [
        ("5hub", "Estaba soñando con nuestro futuro juntos..."),
        ("1ekb", "Soñaba que estábamos pasando el día tranquilos, tú y yo..."),
        ("5lubsb", "Estaba teniendo un sueño muy lindo contigo, [player]..."),
        ("1eka", "Me quedé pensando en cosas bonitas mientras dormía..."),
        ("2ekb", "Creo que soñé que estábamos descansando sin preocupaciones...")
    ]

    _funny_utsb_dream_lines_en = [
        ("5hub", "I was dreaming about our future together..."),
        ("1ekb", "I dreamed we were just spending a quiet day together, you and me..."),
        ("5lubsb", "I was having a really sweet dream with you, [player]..."),
        ("1eka", "I drifted off thinking about nice things while sleeping..."),
        ("2ekb", "I think I dreamed we were resting without a care in the world...")
    ]

    def _funny_get_current_sleep_pct():
        sueno = getattr(persistent, "stat_sueno", 100.0)
        if sueno is None:
            sueno = 100.0
        try:
            return int(float(sueno))
        except Exception:
            return 100

    def _funny_utsb_apply_post_wake_cooldown(seconds=FUNNY_SHARED_WAKE_COOLDOWN_SECONDS):
        if "_funny_shared_apply_post_wake_cooldown" in globals():
            globals()["_funny_shared_apply_post_wake_cooldown"](seconds)
            return
        if _funny_get_current_sleep_pct() <= 0:
            globals()["_funny_shared_cooldown_until"] = time.time() + float(seconds)
        else:
            globals()["_funny_shared_cooldown_until"] = 0.0

    def _funny_utsb_in_cooldown():
        if "_funny_shared_in_cooldown" in globals():
            return globals()["_funny_shared_in_cooldown"]()
        if _funny_get_current_sleep_pct() > 0:
            globals()["_funny_shared_cooldown_until"] = 0.0
            return False
        return time.time() < float(globals().get("_funny_shared_cooldown_until", 0.0))

    def _funny_is_sleep_at_zero():
        pct = _funny_get_current_sleep_pct()
        if pct > 0:
            globals()["_funny_both_chosen_runner"] = None
            globals()["_funny_utsb_triggered"] = False
            globals()["_funny_shared_cooldown_until"] = 0.0
            if "_funny_nap_triggered" in globals():
                globals()["_funny_nap_triggered"] = False
            if "_funny1_nap_triggered" in globals():
                globals()["_funny1_nap_triggered"] = False
            return False
        return True

    def _funny_resolve_runner_for_zero():
        if not _funny_is_sleep_at_zero():
            return None

        mode = getattr(persistent, "monitor_falling_sleep_mode", "nap")
        if mode == "none":
            globals()["_funny_both_chosen_runner"] = None
            return None

        if mode in ("nap", "utsb"):
            globals()["_funny_both_chosen_runner"] = mode
            return mode

        if mode == "both":
            chosen = globals().get("_funny_both_chosen_runner", None)
            if chosen not in ("nap", "utsb"):
                chosen = renpy.random.choice(["nap", "utsb"])
                globals()["_funny_both_chosen_runner"] = chosen
            return chosen

        return None

    def _funny_utsb_hide_desk_and_table():
        global _funny_utsb_saved_desk_acs
        _funny_utsb_saved_desk_acs = []
        try:
            for acs_name in store.monika_chr.acs_list_map:
                _acs = store.mas_sprites.ACS_MAP.get(acs_name, None)
                if _acs and getattr(_acs, "keep_on_desk", False):
                    if store.monika_chr.is_wearing_acs(_acs):
                        _funny_utsb_saved_desk_acs.append(_acs)
            for _acs in _funny_utsb_saved_desk_acs:
                store.monika_chr.remove_acs(_acs)
        except Exception:
            pass

        try:
            store.monika_chr.tablechair.table = None
            store.monika_chr.tablechair.chair = None
        except Exception:
            pass

    def _funny_utsb_restore_desk_and_table(prev_table, prev_chair):
        global _funny_utsb_saved_desk_acs
        try:
            store.monika_chr.tablechair.table = prev_table
            store.monika_chr.tablechair.chair = prev_chair
        except Exception:
            pass

        try:
            if _funny_utsb_saved_desk_acs:
                for _acs in _funny_utsb_saved_desk_acs:
                    store.monika_chr.wear_acs(_acs)
                _funny_utsb_saved_desk_acs = []
        except Exception:
            pass

    def _funny_utsb_get_player_name():
        try:
            if hasattr(store, "mas_get_player_nickname"):
                nick = store.mas_get_player_nickname()
                if nick:
                    return str(nick)
        except Exception:
            pass
        return str(getattr(store, "player", "player"))

    def _funny_utsb_format_text(text):
        if not text:
            return ""
        p_name = _funny_utsb_get_player_name()
        return text.replace("[player]", p_name)

    def _funny_utsb_is_en():
        return getattr(persistent, "monitor_language", "es") == "en"

    def _funny_utsb_text(key):
        is_en = _funny_utsb_is_en()
        if key == "yawn":
            raw = "*yawn*..." if is_en else "*bostezo*..."
        elif key == "fell_asleep":
            raw = "Sorry, [player], I think I fell asleep..." if is_en else "Lo siento, [player], creo que me quedé dormida..."
        elif key == "getting_up":
            raw = "Let me get up and sit back down..." if is_en else "Déjame me levanto y me vuelvo a sentar..."
        elif key == "where_were_we":
            raw = "Where were we?" if is_en else "¿En qué estábamos?"
        else:
            raw = ""
        return _funny_utsb_format_text(raw)

    def _funny_utsb_pick_dream_line():
        global _funny_utsb_last_dream_line
        source_pool = _funny_utsb_dream_lines_en if _funny_utsb_is_en() else _funny_utsb_dream_lines_es
        pool = [item for item in source_pool if item[1] != _funny_utsb_last_dream_line]
        if not pool:
            pool = source_pool
        chosen = renpy.random.choice(pool)
        _funny_utsb_last_dream_line = chosen[1]
        return (chosen[0], _funny_utsb_format_text(chosen[1]))

    def _funny_utsb_can_trigger():
        if main_menu:
            return False
        if _funny_utsb_in_cooldown():
            return False
        if globals().get("_funny_sleep_in_progress", False):
            return False
        if getattr(store.mas_globals, "dlg_workflow", False):
            return False
        if renpy.get_screen("monika_stop_nap_button") is not None:
            return False
        if renpy.get_screen("alan_sleeping_wake_up_screen") is not None:
            return False
        try:
            if not mas_HKBIsVisible():
                return False
        except Exception:
            pass
        if getattr(store.mas_submod_utils, "current_label", None) == "mas_piano_setupstart":
            return False
        return True

    def _funny_utsb_check_sleep_zero():
        global _funny_utsb_triggered

        if not _funny_is_sleep_at_zero():
            return

        if _funny_utsb_in_cooldown():
            return

        if _funny_utsb_triggered:
            return

        # Estricto: solo dispara UTSB si el modo elegido/sorteado es "utsb"
        if _funny_resolve_runner_for_zero() != "utsb":
            return

        if not _funny_utsb_can_trigger():
            return

        _funny_utsb_triggered = True
        globals()["_funny_sleep_in_progress"] = True
        globals()["_funny_both_chosen_runner"] = None
        renpy.jump("funny_utsb_auto_sleep_start")

screen funny_utsb_sleep_zero_watcher():
    zorder 53
    timer 5.0 action Function(_funny_utsb_check_sleep_zero) repeat True

init 5 python:
    if "funny_utsb_sleep_zero_watcher" not in config.overlay_screens:
        config.overlay_screens.append("funny_utsb_sleep_zero_watcher")

label funny_utsb_auto_sleep_start:
    $ mas_HKBRaiseShield()
    $ store.hkb_button.music_enabled = True
    $ store.mas_globals.dlg_workflow = True
    $ _mas_is_sleeping = True

    if getattr(persistent, "_mas_total_sleep_sessions", 0) == 0:
        $ persistent._mas_total_sleep_sessions = 1

    window hide
    hide monika with dissolve
    show black zorder 50 with dissolve
    pause 0.35

    python:
        persistent._mas_sleep_start_time = datetime.datetime.now()
        if hasattr(persistent, "_mas_total_sleep_sessions"):
            persistent._mas_total_sleep_sessions += 1

        _utsb_prev_bg = mas_current_background
        _utsb_prev_table = store.monika_chr.tablechair.table
        _utsb_prev_chair = store.monika_chr.tablechair.chair
        _utsb_prev_zoom = store.mas_sprites.zoom_level

        store.monika_chr.save()
        _funny_utsb_hide_desk_and_table()

        store.mas_sprites.zoom_level = 0
        store.mas_sprites.adjust_zoom()

    show plushie zorder persistent.plushie_zorder
    show blanket_sleeping zorder MAS_MONIKA_Z+2

    call alan_patch_background_change(mas_getBackground("just_azura_no_background_place"), skip_transition=True, skip_leadin=True, skip_outro=True)
    show monika 5dsc at sleeping_monika_transform
    hide black with dissolve

    $ sleeping_loop = True
    call screen alan_sleeping_wake_up_screen

    if renpy.get_screen("plushie_tuner") is not None:
        hide screen plushie_tuner

    # --- DIÁLOGOS DE DESPERTAR TODAVÍA ACOSTADA ---
    $ _utsb_yawn_txt = _funny_utsb_text("yawn")
    $ _utsb_sleep_txt = _funny_utsb_text("fell_asleep")
    $ _utsb_dream_exp, _utsb_dream_line = _funny_utsb_pick_dream_line()
    $ _utsb_get_up_txt = _funny_utsb_text("getting_up")

    show monika 5dso at sleeping_monika_transform
    m 5dso "{w=0.35}"
    m 5huw "[_utsb_yawn_txt]"
    m 5ekb "[_utsb_sleep_txt]"
    m "[_utsb_dream_line]"
    m 5eua "[_utsb_get_up_txt]"

    # --- REGRESO CONTINUO A LA SILLA SIN PARPADEO ---
    show black zorder 50 with dissolve

    hide monika
    hide plushie_day
    hide plushie_sunset
    hide plushie_night
    hide plushie
    hide blanket_sleeping

    python:
        if persistent._mas_sleep_start_time:
            _sleep_end = datetime.datetime.now()
            _sleep_duration = _sleep_end - persistent._mas_sleep_start_time
            _total_seconds = int(_sleep_duration.total_seconds())

            if hasattr(persistent, "_mas_last_sleep_duration"):
                persistent._mas_last_sleep_duration = _total_seconds
            if hasattr(persistent, "_mas_longest_sleep_seconds") and _total_seconds > persistent._mas_longest_sleep_seconds:
                persistent._mas_longest_sleep_seconds = _total_seconds

            persistent._mas_sleep_start_time = None

        _funny_utsb_restore_desk_and_table(_utsb_prev_table, _utsb_prev_chair)
        store.monika_chr.load()
        store.mas_sprites.zoom_level = _utsb_prev_zoom
        store.mas_sprites.adjust_zoom()

    call mas_background_change(_utsb_prev_bg, skip_leadin=True, skip_outro=True)
    show monika 1eka at t11 zorder MAS_MONIKA_Z
    hide black with dissolve

    # --- DIÁLOGO FINAL YA EN SU SILLA ---
    $ _utsb_where_txt = _funny_utsb_text("where_were_we")
    m 1eka "[_utsb_where_txt]"

    python:
        _funny_utsb_apply_post_wake_cooldown(60.0)
        globals()["_funny_utsb_triggered"] = False
        globals()["_funny_sleep_in_progress"] = False

    $ mas_HKBDropShield()
    $ store.mas_globals.dlg_workflow = False

    jump ch30_loop