# ============================================================
# Integración de Under the Same Blanket para el Monitor de Necesidades
# Creado por jin_zo_songs
# ============================================================

init -991 python:
    import datetime

    if not hasattr(persistent, "_monitor_utcb_cuddling_activo"):
        persistent._monitor_utcb_cuddling_activo = False
    if not hasattr(persistent, "_monitor_utcb_sleeping_activo"):
        persistent._monitor_utcb_sleeping_activo = False
    if not hasattr(persistent, "_monitor_utcb_last_tick"):
        persistent._monitor_utcb_last_tick = None
    if not hasattr(persistent, "_monitor_utcb_cuddle_start"):
        persistent._monitor_utcb_cuddle_start = None

    UTCB_SLEEP_REFILL_PER_MIN = 12.5 / 60.0
    UTCB_CUDDLE_REFILL_PER_MIN = (12.5 / 60.0) * 0.75

    def is_cuddling_utcb():
        has_sleep_screen = renpy.get_screen("alan_sleeping_wake_up_screen") is not None
        if not has_sleep_screen:
            return False

        is_sleeping_var = bool(getattr(store, "_mas_is_sleeping", False))
        if is_sleeping_var:
            return False

        return True

    def is_really_sleeping():
        has_sleep_screen = renpy.get_screen("alan_sleeping_wake_up_screen") is not None
        if not has_sleep_screen:
            return False

        is_sleeping_var = bool(getattr(store, "_mas_is_sleeping", False))
        if not is_sleeping_var:
            return False

        is_excluded_mod = False
        try:
            current_ev = getattr(store.mas_globals, "this_evl", None)
            ev_str = str(current_ev).lower() if current_ev else ""
            if "silent" in ev_str or "destiny_" in ev_str:
                is_excluded_mod = True
        except Exception:
            pass

        if is_excluded_mod:
            return False

        return True

    def utcb_sincronizar_estado_persistent():
        persistent._monitor_utcb_sleeping_activo = bool(is_really_sleeping())
        persistent._monitor_utcb_cuddling_activo = bool(is_cuddling_utcb())
        persistent._monitor_utcb_last_tick = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def aplicar_sueno_utcb_en_vivo(minutos=1.0):
        dt = max(0.0, float(minutos))
        if dt <= 0.0:
            return

        sueno_actual = getattr(persistent, "stat_sueno", None)
        if sueno_actual is None:
            sueno_actual = 100.0
        sueno_val = float(sueno_actual)

        if is_really_sleeping():
            persistent.stat_sueno = min(100.0, sueno_val + (UTCB_SLEEP_REFILL_PER_MIN * dt))
            persistent._monitor_utcb_sleeping_activo = True
            persistent._monitor_utcb_cuddling_activo = False
        elif is_cuddling_utcb():
            persistent.stat_sueno = min(100.0, sueno_val + (UTCB_CUDDLE_REFILL_PER_MIN * dt))
            persistent._monitor_utcb_cuddling_activo = True
            persistent._monitor_utcb_sleeping_activo = False
        else:
            persistent._monitor_utcb_sleeping_activo = False
            persistent._monitor_utcb_cuddling_activo = False

        persistent._monitor_utcb_last_tick = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def _utcb_timer_callback():
        if is_really_sleeping() or is_cuddling_utcb():
            aplicar_sueno_utcb_en_vivo(1.0)
            try:
                renpy.restart_interaction()
            except Exception:
                pass
        else:
            persistent._monitor_utcb_sleeping_activo = False
            persistent._monitor_utcb_cuddling_activo = False

    def _utcb_al_guardar_o_salir():
        utcb_sincronizar_estado_persistent()

    if hasattr(config, "quit_callbacks") and _utcb_al_guardar_o_salir not in config.quit_callbacks:
        config.quit_callbacks.append(_utcb_al_guardar_o_salir)

    if hasattr(config, "save_persistent_callbacks") and _utcb_al_guardar_o_salir not in config.save_persistent_callbacks:
        config.save_persistent_callbacks.append(_utcb_al_guardar_o_salir)

# Timer dedicado únicamente en la integración para disparar la subida cada 60s
screen monitor_utcb_refill_timer():
    zorder 51
    if is_really_sleeping() or is_cuddling_utcb():
        timer 60.0 action Function(_utcb_timer_callback) repeat True

init 5 python:
    if "monitor_utcb_refill_timer" not in config.overlay_screens:
        config.overlay_screens.append("monitor_utcb_refill_timer")