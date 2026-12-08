# ============================================================
# Integración Independiente de "Una siesta con Monika"
# Monitor de Necesidades - Creado por jin_zo_songs
# ============================================================

init -991 python:
    import datetime

    if not hasattr(persistent, "_monitor_nap_start_time"):
        persistent._monitor_nap_start_time = None

    # Detector específico para las imágenes del submod de siesta de Melixir_
    def is_melixir_nap_active():
        return any(renpy.showing("nm{}".format(i)) for i in range(1, 10))

    # Función en vivo que corre cada minuto durante la siesta
    def monitor_melixir_nap_update():
        if is_melixir_nap_active():
            now = datetime.datetime.now()
            
            # Si acaba de empezar la siesta, guardamos la hora exacta
            if persistent._monitor_nap_start_time is None:
                persistent._monitor_nap_start_time = now
            else:
                # Calculamos cuántos minutos han pasado desde que empezó la siesta
                elapsed_minutes = (now - persistent._monitor_nap_start_time).total_seconds() / 60.0

                # 1. Primeros 30 minutos: sube 40% en total (80% por hora -> 40.0 / 30.0 por minuto)
                if elapsed_minutes <= 30.0:
                    gain_per_minute = 40.0 / 30.0  # ~1.3333% por minuto
                # 2. Después de 30 minutos: un poco más lento que UTSB (10% por hora -> 10.0 / 60.0 por minuto)
                else:
                    gain_per_minute = 10.0 / 60.0  # ~0.1667% por minuto

                # Sumamos la ganancia del minuto + compensamos el descuento base del archivo principal (100/960)
                base_drain_compensation = 100.0 / 960.0
                persistent.stat_sueno = min(100.0, persistent.stat_sueno + gain_per_minute + base_drain_compensation)
        else:
            # Si ya despertó, limpiamos el registro
            if persistent._monitor_nap_start_time is not None:
                persistent._monitor_nap_start_time = None
                renpy.save_persistent()

        renpy.restart_interaction()

# Pantalla fantasma invisible que se encarga de inyectar la actualización de la siesta en segundo plano
screen monitor_melixir_nap_tracker():
    zorder 99
    
    # Se ejecuta cada 60 segundos mientras el juego está corriendo
    timer 60.0 action Function(monitor_melixir_nap_update) repeat True

# Registramos la pantalla fantasma en los overlays principales de Ren'Py de forma automática
init 5 python:
    if "monitor_melixir_nap_tracker" not in config.overlay_screens:
        config.overlay_screens.append("monitor_melixir_nap_tracker")