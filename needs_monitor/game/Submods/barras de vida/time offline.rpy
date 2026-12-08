# ============================================================
# Drenaje Offline para Monitor de Necesidades (MAS)
# Archivo independiente - solo gestiona el tiempo con el juego cerrado
# ============================================================

init -980 python:
    import datetime
    import random

    # Mismas tasas por minuto que el drenado normal del mod
    OFFLINE_RATE_COMIDA_PER_MIN = 100.0 / 240.0
    OFFLINE_RATE_BANO_PER_MIN = 90.0 / 1440.0
    OFFLINE_RATE_SUENO_PER_MIN = 100.0 / 960.0
    OFFLINE_THRESHOLD_HOURS = 5.0
    OFFLINE_DATE_FORMAT = "%Y-%m-%d %H:%M:%S"

    def _offline_ensure_stats():
        if getattr(persistent, "stat_comida", None) is None:
            persistent.stat_comida = 100.0
        if getattr(persistent, "stat_bano", None) is None:
            persistent.stat_bano = 100.0
        if getattr(persistent, "stat_sueno", None) is None:
            persistent.stat_sueno = 100.0

    def _offline_stamp_now():
        persistent.monitor_offline_last_time = datetime.datetime.now().strftime(OFFLINE_DATE_FORMAT)

    def _offline_random_above_30():
        return round(random.uniform(30.1, 100.0), 1)

    def _offline_is_sleeping():
        try:
            return bool(is_really_sleeping())
        except Exception:
            return False

    def _offline_is_cuddling():
        try:
            return bool(is_cuddling_utcb())
        except Exception:
            return False

    def procesar_drenaje_offline():
        _offline_ensure_stats()
        now = datetime.datetime.now()
        last_str = getattr(persistent, "monitor_offline_last_time", None)

        if not last_str:
            _offline_stamp_now()
            return

        try:
            last_dt = datetime.datetime.strptime(last_str, OFFLINE_DATE_FORMAT)
        except Exception:
            _offline_stamp_now()
            return

        elapsed_seconds = (now - last_dt).total_seconds()
        if elapsed_seconds <= 0:
            _offline_stamp_now()
            return

        elapsed_hours = elapsed_seconds / 3600.0

        # Más de 5 horas cerrada -> cada barra se llena aleatoria y siempre > 30%
        if elapsed_hours > OFFLINE_THRESHOLD_HOURS:
            persistent.stat_comida = _offline_random_above_30()
            persistent.stat_bano = _offline_random_above_30()
            persistent.stat_sueno = _offline_random_above_30()
        else:
            # Menos de 5 horas -> drenaje normal según minutos transcurridos
            elapsed_minutes = elapsed_seconds / 60.0

            persistent.stat_comida = max(
                0.0,
                persistent.stat_comida - (OFFLINE_RATE_COMIDA_PER_MIN * elapsed_minutes)
            )

            if not getattr(persistent, "hygiene_is_showering", False):
                persistent.stat_bano = max(
                    0.0,
                    persistent.stat_bano - (OFFLINE_RATE_BANO_PER_MIN * elapsed_minutes)
                )

            if not _offline_is_sleeping() and not _offline_is_cuddling():
                persistent.stat_sueno = max(
                    0.0,
                    persistent.stat_sueno - (OFFLINE_RATE_SUENO_PER_MIN * elapsed_minutes)
                )

        _offline_stamp_now()
        renpy.save_persistent()

init 10 python:
    if not getattr(store, "_offline_drain_executed", False):
        store._offline_drain_executed = True
        procesar_drenaje_offline()