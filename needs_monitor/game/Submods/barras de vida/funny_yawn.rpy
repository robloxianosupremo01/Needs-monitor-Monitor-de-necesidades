# ============================================================
# Bostezos automáticos al llegar Sueño <= 10%
# Escribe el texto en ~1.5s, mantiene el cuadro 30s más y cierra solo,
# con blindaje para que nunca se quede trabado ni bugueado.
# Archivo: funny_yawn.rpy
# Creado por jin_zo_songs
# ============================================================

init -972 python:
    import time

    if not hasattr(persistent, "monitor_yawns_enabled"):
        persistent.monitor_yawns_enabled = True

    if "_funny_yawn_next_at" not in globals():
        _funny_yawn_next_at = 0.0

    if "_funny_yawn_was_in_range" not in globals():
        _funny_yawn_was_in_range = False

    if "_funny_yawn_busy" not in globals():
        _funny_yawn_busy = False

    if "_funny_yawn_started_at" not in globals():
        _funny_yawn_started_at = 0.0

    # Tiempo en segundos entre cada bostezo (bastante espaciado: entre 75 y 140 segundos)
    FUNNY_YAWN_MIN_DELAY = 75.0
    FUNNY_YAWN_MAX_DELAY = 140.0

    # Tiempo en segundos que tarda en escribirse el texto
    FUNNY_YAWN_TEXT_SECONDS = 1.5

    # Tiempo en segundos (medio minuto = 30.0s) que queda el cuadro tras terminar el texto
    FUNNY_YAWN_HOLD_SECONDS = 30.0

    # Tiempo máximo de seguridad antes de destrabar _funny_yawn_busy si algo raro pasa
    FUNNY_YAWN_SAFETY_TIMEOUT = 36.0

    def _funny_is_yawns_enabled():
        return bool(getattr(persistent, "monitor_yawns_enabled", True))

    def _funny_reset_yawn_state():
        globals()["_funny_yawn_next_at"] = 0.0
        globals()["_funny_yawn_was_in_range"] = False

    def _funny_clear_yawn_busy():
        globals()["_funny_yawn_busy"] = False
        globals()["_funny_yawn_started_at"] = 0.0
        try:
            renpy.hide_screen("funny_yawn_auto_close_timer")
        except Exception:
            pass

    def _funny_toggle_yawns():
        current = _funny_is_yawns_enabled()
        persistent.monitor_yawns_enabled = not current
        if not persistent.monitor_yawns_enabled:
            _funny_reset_yawn_state()
            _funny_clear_yawn_busy()
        renpy.save_persistent()
        renpy.restart_interaction()

    def _funny_get_sleep_pct_yawn():
        sueno = getattr(persistent, "stat_sueno", 100.0)
        if sueno is None:
            return 100
        try:
            return int(float(sueno))
        except Exception:
            return 100

    def _funny_schedule_next_yawn():
        delay = renpy.random.uniform(FUNNY_YAWN_MIN_DELAY, FUNNY_YAWN_MAX_DELAY)
        globals()["_funny_yawn_next_at"] = time.time() + float(delay)

    def _funny_yawn_text():
        is_en = getattr(persistent, "monitor_language", "es") == "en"
        return "*yawn*..." if is_en else "*bostezo*..."

    def _funny_can_yawn_now():
        if main_menu:
            return False

        # Destraba automática si _funny_yawn_busy quedó colgado más del límite de seguridad
        if globals().get("_funny_yawn_busy", False):
            started = float(globals().get("_funny_yawn_started_at", 0.0))
            safety = float(globals().get("FUNNY_YAWN_SAFETY_TIMEOUT", 36.0))
            if started > 0.0 and (time.time() - started) >= safety:
                _funny_clear_yawn_busy()
            else:
                return False

        if globals().get("_funny_sleep_in_progress", False):
            return False
        if getattr(store.mas_globals, "dlg_workflow", False):
            return False
        if renpy.get_screen("monika_stop_nap_button") is not None:
            return False
        if renpy.get_screen("alan_sleeping_wake_up_screen") is not None:
            return False
        if renpy.get_screen("monitor_quick_menu") is not None:
            return False
        if renpy.get_screen("monitor_funny_menu") is not None:
            return False
        if renpy.get_screen("monitor_customize_menu") is not None:
            return False
        if renpy.get_screen("monitor_color_slider_menu") is not None:
            return False
        if renpy.get_screen("monitor_settings_window") is not None:
            return False
        try:
            if not mas_HKBIsVisible():
                return False
        except Exception:
            pass
        if getattr(store.mas_submod_utils, "current_label", None) == "mas_piano_setupstart":
            return False
        try:
            if hasattr(store, "is_really_sleeping") and store.is_really_sleeping():
                return False
        except Exception:
            pass
        return True

    def _funny_trigger_auto_close():
        """Intenta cerrar/avanzar el diálogo automáticamente sin depender de clic."""
        try:
            renpy.timeout(0.0)
        except Exception:
            pass
        try:
            renpy.restart_interaction()
        except Exception:
            pass

    def _funny_run_yawn_dialogue_step(line_text):
        prev_cps = getattr(preferences, "text_cps", 0)
        prev_afm_enable = getattr(preferences, "afm_enable", False)
        prev_afm_time = getattr(preferences, "afm_time", 0)

        text_sec = max(0.5, float(globals().get("FUNNY_YAWN_TEXT_SECONDS", 1.5)))
        hold_sec = max(0.0, float(globals().get("FUNNY_YAWN_HOLD_SECONDS", 30.0)))
        total_wait = text_sec + hold_sec

        text_len = max(1, len(line_text))
        fixed_cps = max(8, int(round(text_len / text_sec)))

        try:
            preferences.text_cps = fixed_cps
            preferences.afm_enable = True
            # En Ren'Py afm_time es segundos por carácter; dividimos el total para que cierre cerca de total_wait
            preferences.afm_time = max(1, int(round(total_wait / float(text_len))))
            renpy.show_screen("funny_yawn_auto_close_timer", _delay=total_wait)
            m(line_text)
        finally:
            try:
                renpy.hide_screen("funny_yawn_auto_close_timer")
            except Exception:
                pass
            preferences.text_cps = prev_cps
            preferences.afm_enable = prev_afm_enable
            preferences.afm_time = prev_afm_time

    def _funny_check_yawn_10():
        global _funny_yawn_next_at, _funny_yawn_was_in_range

        pct = _funny_get_sleep_pct_yawn()

        if not _funny_is_yawns_enabled() or main_menu:
            _funny_reset_yawn_state()
            return

        # Si el sueño sube por encima de 10%, reseteamos el ciclo
        if pct > 10:
            _funny_reset_yawn_state()
            return

        if not _funny_can_yawn_now():
            return

        now = time.time()

        # Al entrar a <= 10%, bosteza una vez y programa el siguiente bostezo espaciado al azar
        if not _funny_yawn_was_in_range:
            _funny_yawn_was_in_range = True
            _funny_schedule_next_yawn()
            globals()["_funny_yawn_busy"] = True
            globals()["_funny_yawn_started_at"] = now
            renpy.call_in_new_context("funny_yawn_auto_dialogue")
            return

        if now >= float(_funny_yawn_next_at):
            _funny_schedule_next_yawn()
            globals()["_funny_yawn_busy"] = True
            globals()["_funny_yawn_started_at"] = now
            renpy.call_in_new_context("funny_yawn_auto_dialogue")

screen funny_yawn_auto_close_timer(_delay=31.5):
    zorder 999
    timer _delay action Function(_funny_trigger_auto_close) repeat False

screen funny_yawn_10_watcher():
    zorder 51
    timer 2.0 action Function(_funny_check_yawn_10) repeat True

init 5 python:
    if "funny_yawn_10_watcher" not in config.overlay_screens:
        config.overlay_screens.append("funny_yawn_10_watcher")

label funny_yawn_auto_dialogue:
    python:
        try:
            _yawn_line = _funny_yawn_text()
            renpy.show("monika 5huw", at_list=[t11], zorder=MAS_MONIKA_Z)
            _funny_run_yawn_dialogue_step(_yawn_line)
            renpy.hide("monika")
            renpy.show("monika 1eka", at_list=[t11], zorder=MAS_MONIKA_Z)
        except Exception:
            pass
        finally:
            _funny_clear_yawn_busy()
    return