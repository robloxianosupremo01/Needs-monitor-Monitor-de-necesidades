init -1 python:
    import store

    # Lista completa de accesorios de comida, postre y bebida de Extra+ (Café y Restaurante)
    EXTRA_PLUS_FOOD_ACS = [
        # Café
        "EP_acs_fruitcake", "EP_acs_chocolatecake", "EP_acs_coffeecup",
        # Restaurante
        "EP_acs_pasta", "EP_acs_pancakes", "EP_acs_waffles", 
        "EP_acs_icecream", "EP_acs_pudding"
    ]

    def check_extraplus_eating():
        """
        Verifica si Monika lleva puesto un accesorio de comida de Extra+.
        """
        try:
            for acs_id in EXTRA_PLUS_FOOD_ACS:
                acs_obj = getattr(store, acs_id, None)
                if acs_obj and store.monika_chr.is_wearing_acs(acs_obj):
                    return True
        except Exception:
            pass
        return False

    # Variable para llevar el control del tiempo en segundos para la subida fluida
    _ep_food_timer = 0.0

    def actualizar_comida_extraplus_fluida():
        """
        Sube la comida de forma fluida cada segundo para que los números 
        suban suavemente y no de golpe.
        """
        if check_extraplus_eating():
            # Queremos llegar a 100 en 30 minutos (1800 segundos).
            # 100 / 1800 = ~0.0555 puntos por cada segundo.
            incremento_por_segundo = 100.0 / 1800.0
            
            if hasattr(store, "persistent") and hasattr(store.persistent, "stat_comida"):
                persistent.stat_comida = min(100.0, persistent.stat_comida + incremento_por_segundo)
                renpy.restart_interaction()

# Creamos un screen invisible o un timer dedicado exclusivo para Extra+ que corra cada 1.0 segundo
screen extraplus_food_ticker():
    zorder 60
    # Se ejecuta cada 1 segundo exacto, logrando que los números avancen fluido
    timer 1.0 action Function(actualizar_comida_extraplus_fluida) repeat True

# Añadimos este screen al sistema de overlays de Ren'Py para que actúe en segundo plano durante el juego
init 5 python:
    if "extraplus_food_ticker" not in config.overlay_screens:
        config.overlay_screens.append("extraplus_food_ticker")