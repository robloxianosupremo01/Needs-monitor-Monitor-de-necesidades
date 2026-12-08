init -1 python:
    import store

    # Lista de los accesorios de comida de More Meals
    MORE_MEALS_ACS = [
        "mas_acs_salad",
        "mas_acs_pancake",
        "mas_acs_soup"
    ]

    def check_more_meals_on_desk():
        """
        Verifica estrictamente si Monika está usando (tiene en la mesa) 
        un accesorio de comida de More Meals. Excluye el estado de preparación.
        """
        try:
            # Revisamos si el accesorio está puesto activamente en la mesa/despertador
            for acs_id in MORE_MEALS_ACS:
                acs_obj = getattr(store, acs_id, None)
                if acs_obj and store.monika_chr.is_wearing_acs(acs_obj):
                    return True
        except Exception:
            pass
        return False

    def actualizar_comida_more_meals_fluida():
        """
        Sube la barra de comida de forma fluida cada segundo (100% en 30 minutos)
        SOLO cuando el platillo ya se encuentra físicamente en la mesa.
        """
        if check_more_meals_on_desk():
            # 100% en 30 minutos (1800 segundos) = ~0.0555 puntos por segundo
            incremento_por_segundo = 100.0 / 1800.0
            
            if hasattr(store, "persistent") and hasattr(store.persistent, "stat_comida"):
                persistent.stat_comida = min(100.0, persistent.stat_comida + incremento_por_segundo)
                renpy.restart_interaction()

# Screen invisible dedicado que ejecuta la comprobación cada 1 segundo
screen more_meals_food_ticker():
    zorder 60
    timer 1.0 action Function(actualizar_comida_more_meals_fluida) repeat True

init 5 python:
    if "more_meals_food_ticker" not in config.overlay_screens:
        config.overlay_screens.append("more_meals_food_ticker")