# ============================================================
# Sonido de hambre (rugido) aleatorio mientras Hambre <= 15%
# Se detiene si la barra empieza a subir (mientras come)
# Archivo: funny_hambre.rpy
# Creado por jin_zo_songs
# ============================================================

init -975 python:
    import time

    if not hasattr(persistent, "monitor_hunger_sound_enabled"):
        persistent.monitor_hunger_sound_enabled = True

    if "_funny_hunger_next_play_at" not in globals():
        _funny_hunger_next_play_at = 0.0

    if "_funny_hunger_was_in_range" not in globals():
        _funny_hunger_was_in_range = False

    if "_funny_last_hunger_val" not in globals():
        _funny_last_hunger_val = None

    FUNNY_HUNGER_RUMBLE_SFX = "Submods/barras de vida/sounds/hungryyeiiii.mp3"

    # Rango en segundos entre rugidos aleatorios mientras está en <= 15%
    FUNNY_HUNGER_MIN_DELAY = 12.0
    FUNNY_HUNGER_MAX_DELAY = 28.0

    def _funny_is_hunger_sound_enabled():
        return bool(getattr(persistent, "monitor_hunger_sound_enabled", True))

    def _funny_reset_hunger_sound_state():
        globals()["_funny_hunger_next_play_at"] = 0.0
        globals()["_funny_hunger_was_in_range"] = False

    def _funny_toggle_hunger_sound():
        current = _funny_is_hunger_sound_enabled()
        persistent.monitor_hunger_sound_enabled = not current
        if not persistent.monitor_hunger_sound_enabled:
            _funny_reset_hunger_sound_state()
        renpy.save_persistent()
        renpy.restart_interaction()

    def _funny_get_hunger_raw():
        hambre = getattr(persistent, "stat_comida", 100.0)
        if hambre is None:
            return 100.0
        try:
            return float(hambre)
        except Exception:
            return 100.0

    def _funny_play_hunger_rumble():
        sfx_path = globals().get("FUNNY_HUNGER_RUMBLE_SFX", "")
        if not sfx_path:
            return
        try:
            if renpy.loadable(sfx_path):
                renpy.sound.play(sfx_path, channel="sound")
        except Exception:
            pass

    def _funny_schedule_next_rumble():
        delay = renpy.random.uniform(FUNNY_HUNGER_MIN_DELAY, FUNNY_HUNGER_MAX_DELAY)
        globals()["_funny_hunger_next_play_at"] = time.time() + float(delay)

    def _funny_check_hunger_15():
        global _funny_hunger_next_play_at, _funny_hunger_was_in_range, _funny_last_hunger_val

        raw_val = _funny_get_hunger_raw()
        display_pct = int(raw_val)
        prev_val = _funny_last_hunger_val
        _funny_last_hunger_val = raw_val

        if not _funny_is_hunger_sound_enabled() or main_menu:
            _funny_reset_hunger_sound_state()
            return

        # Si está por encima de 15%, reseteamos estado
        if display_pct > 15:
            _funny_reset_hunger_sound_state()
            return

        # Si la barra está subiendo respecto al tick anterior (comiendo), se pausa y reinicia el ciclo
        if prev_val is not None and raw_val > (prev_val + 0.0001):
            _funny_reset_hunger_sound_state()
            return

        now = time.time()

        # Recién entró a <= 15% (o acaba de terminar de subir): suena al instante y programa el siguiente al azar
        if not _funny_hunger_was_in_range:
            _funny_hunger_was_in_range = True
            _funny_play_hunger_rumble()
            _funny_schedule_next_rumble()
            return

        # Ya estaba en <= 15% y bajando/estable: espera a que llegue la hora aleatoria programada
        if now >= float(_funny_hunger_next_play_at):
            _funny_play_hunger_rumble()
            _funny_schedule_next_rumble()

screen funny_hunger_15_watcher():
    zorder 51
    timer 1.0 action Function(_funny_check_hunger_15) repeat True

init 5 python:
    if "funny_hunger_15_watcher" not in config.overlay_screens:
        config.overlay_screens.append("funny_hunger_15_watcher")