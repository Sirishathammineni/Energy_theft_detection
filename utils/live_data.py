import random

# =========================
# GENERATE LIVE SMART DATA
# =========================

def generate_live_data():

    usage = round(
        random.uniform(10, 150),
        2
    )

    voltage = round(
        random.uniform(210, 250),
        2
    )

    current = round(
        random.uniform(5, 50),
        2
    )

    power = round(
        random.uniform(2, 25),
        2
    )

    return {

        "usage": usage,
        "voltage": voltage,
        "current": current,
        "power": power

    }