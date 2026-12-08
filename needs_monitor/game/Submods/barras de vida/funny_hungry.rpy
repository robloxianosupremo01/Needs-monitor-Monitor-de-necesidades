# ============================================================
# Sonido de hambre (rugido) aleatorio mientras Hambre <= 15%
# Se detiene si sube la barra de comida o si está durmiendo (UTSB) o en siesta (nap)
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

    def _funny_stop_hunger_rumble():
        try:
            if renpy.sound.is_playing(channel="sound"):
                renpy.sound.stop(channel="sound")
        except Exception:
            pass

    def _funny_reset_hunger_sound_state(stop_audio=False):
        globals()["_funny_hunger_next_play_at"] = 0.0
        globals()["_funny_hunger_was_in_range"] = False
        if stop_audio:
            _funny_stop_hunger_rumble()

    def _funny_toggle_hunger_sound():
        current = _funny_is_hunger_sound_enabled()
        persistent.monitor_hunger_sound_enabled = not current
        if not persistent.monitor_hunger_sound_enabled:
            _funny_reset_hunger_sound_state(stop_audio=True)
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

    def _funny_is_sleeping_or_nap_rising():
        sleeping = False
        nap_active = False

        try:
            if "is_really_sleeping" in globals() and callable(globals()["is_really_sleeping"]):
                sleeping = bool(globals()["is_really_sleeping"]())
        except Exception:
            pass

        try:
            if "is_melixir_nap_active" in globals() and callable(globals()["is_melixir_nap_active"]):
                nap_active = bool(globals()["is_melixir_nap_active"]())
        except Exception:
            pass

        return sleeping or nap_active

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

        raw_hunger = _funny_get_hunger_raw()
        display_pct = int(raw_hunger)

        prev_hunger = _funny_last_hunger_val
        _funny_last_hunger_val = raw_hunger

        if not _funny_is_hunger_sound_enabled() or main_menu:
            _funny_reset_hunger_sound_state(stop_audio=False)
            return

        # Si está por encima de 15%, reseteamos estado
        if display_pct > 15:
            _funny_reset_hunger_sound_state(stop_audio=False)
            return

        hunger_rising = (prev_hunger is not None and raw_hunger > (prev_hunger + 0.0001))

        # Se detiene si sube comida, o si sube sueño por estar durmiendo (UTSB) o en siesta (nap)
        if hunger_rising or _funny_is_sleeping_or_nap_rising():
            _funny_reset_hunger_sound_state(stop_audio=True)
            return

        now = time.time()

        # Recién entró a <= 15% (o acaba de dejar de subir): suena al instante y programa el siguiente al azar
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