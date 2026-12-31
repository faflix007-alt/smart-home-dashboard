"""
app.py

Flask server: webová stránka (/) a JSON API (/api/current).
"""

from flask import Flask, render_template, jsonify

from database import get_latest, get_gas_history
from air_quality import calculate_air_quality

app = Flask(__name__)


def get_current():
    """Poslední měření + kvalita vzduchu jako slovník (společné pro / i API)."""
    row = get_latest()

    if row is None:  # databáze je zatím prázdná
        return {
            "temperature": None,
            "humidity": None,
            "gas_resistance": None,
            "quality": {"score": None, "label": "Žádná data"},
        }

    # řádek z DB: (id, timestamp, temperature, humidity, pressure, gas_resistance)
    quality = calculate_air_quality(row[5], row[3], get_gas_history())

    return {
        "temperature": row[2],
        "humidity": row[3],
        "gas_resistance": row[5],
        "quality": quality,
    }


@app.route("/")
def home():
    d = get_current()
    return render_template(
        "index.html",
        temperature=d["temperature"],
        humidity=d["humidity"],
        gas_resistance=d["gas_resistance"],
        quality=d["quality"],
    )


@app.route("/api/current")
def api_current():
    return jsonify(get_current())


if __name__ == "__main__":
    # Vývojový režim (rychlé testování). Pro trvalý provoz viz systemd + gunicorn.
    app.run(host="0.0.0.0", port=5000, debug=False)
