"""
air_quality.py

Odhad kvality vzduchu z odporu plynu a vlhkosti.

Princip: aktuální odpor se porovnává s "baseline" = 90. percentil odporů
za poslední týden (představa, jak vypadá čistý vzduch pro TENTO senzor).
Vlhkost 40-60 % je ideální. Není to kalibrovaný IAQ index (ten počítá
uzavřená knihovna BSEC od Boschu), ale relativní odhad.
"""

MIN_RECORDS = 100  # méně záznamů = senzor ještě "nezná" čistý vzduch


def calculate_air_quality(gas, humidity, gas_history):
    # 1. Málo dat: raději poctivě říct "Kalibrace"
    if len(gas_history) < MIN_RECORDS:
        return {"score": None, "label": "Kalibrace"}

    # 2. Baseline: hodnota, pod kterou leží 90 % naměřených odporů
    sorted_values = sorted(gas_history)
    baseline = sorted_values[int(len(sorted_values) * 0.9)]

    # 3. Skóre plynu (max 75 bodů)
    gas_score = min(gas / baseline, 1) * 75

    # 4. Skóre vlhkosti (max 25 bodů)
    if 40 <= humidity <= 60:
        hum_score = 25
    else:
        distance = min(abs(humidity - 40), abs(humidity - 60))
        hum_score = 25 * max(0, 1 - distance / 40)

    # 5. Celkové skóre a slovní popis (prahy si můžeš doladit)
    score = round(gas_score + hum_score)

    if score >= 80:
        label = "Výborná"
    elif score >= 60:
        label = "Dobrá"
    elif score >= 40:
        label = "Průměrná"
    else:
        label = "Špatná"

    return {"score": score, "label": label}
