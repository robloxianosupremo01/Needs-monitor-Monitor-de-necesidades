init -1 python:
    import datetime
    import store

    if persistent.lpah_last_b_date is None:
        persistent.lpah_last_b_date = None
    if persistent.lpah_last_l_date is None:
        persistent.lpah_last_l_date = None
    if persistent.lpah_last_d_date is None:
        persistent.lpah_last_d_date = None
    if persistent.lpah_last_bath_date is None:
        persistent.lpah_last_bath_date = None

    def lpah_check_and_refill_needs():
        """
        Detecta cuando se completa el desayuno, almuerzo, cena o el baño en Lets Play House
        y rellena las barras correspondientes al 100% una sola vez por día.
        """
        today = datetime.datetime.now().date().isoformat()

        b_date = getattr(persistent, "mistress_angel_666_breakfast_date", None)
        l_date = getattr(persistent, "mistress_angel_666_lunch_date", None)
        d_date = getattr(persistent, "mistress_angel_666_dinner_date", None)
        
        # Corregido: Lets Play House guarda la fecha del baño en 'mistress_angel_666_bath_done'
        bath_date = getattr(persistent, "mistress_angel_666_bath_done", None)

        refill_food = False
        refill_bath = False

        if b_date == today and persistent.lpah_last_b_date != today:
            persistent.lpah_last_b_date = today
            refill_food = True

        if l_date == today and persistent.lpah_last_l_date != today:
            persistent.lpah_last_l_date = today
            refill_food = True

        if d_date == today and persistent.lpah_last_d_date != today:
            persistent.lpah_last_d_date = today
            refill_food = True

        if bath_date == today and persistent.lpah_last_bath_date != today:
            persistent.lpah_last_bath_date = today
            refill_bath = True

        if refill_food:
            persistent.stat_comida = 100.0
            renpy.restart_interaction()

        if refill_bath:
            persistent.stat_bano = 100.0
            persistent.hygiene_is_showering = False
            renpy.restart_interaction()

    def lpah_ticker_func():
        try:
            lpah_check_and_refill_needs()
        except Exception:
            pass

screen lpah_food_ticker():
    zorder 60
    timer 2.0 action Function(lpah_ticker_func) repeat True

init 5 python:
    if "lpah_food_ticker" not in config.overlay_screens:
        config.overlay_screens.append("lpah_food_ticker")