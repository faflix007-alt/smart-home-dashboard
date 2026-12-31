"""
database.py

Ukládání a čtení dat senzoru v SQLite databázi.
"""

import os
import sqlite3

# Absolutní cesta: databáze je vždy vedle tohoto souboru, ať už skript
# spouští terminál, cron nebo systemd (relativní cesta by u cronu selhala).
DB_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "smart_home.db")


def create_table():
    """Vytvoří tabulku 'readings', pokud ještě neexistuje."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS readings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            temperature REAL,
            humidity REAL,
            pressure REAL,
            gas_resistance INTEGER
        )
    """)

    conn.commit()
    conn.close()


def insert_reading(data: dict, timestamp: str):
    """Uloží jedno měření (slovník ze sensor.read()) s časovým razítkem."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO readings (timestamp, temperature, humidity, pressure, gas_resistance)
        VALUES (?, ?, ?, ?, ?)
    """, (
        timestamp,
        data["temperature"],
        data["humidity"],
        data["pressure"],
        data["gas_resistance"],
    ))

    conn.commit()
    conn.close()


def get_latest():
    """Poslední záznam jako tuple (id, timestamp, teplota, vlhkost, tlak, plyn) nebo None."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM readings ORDER BY id DESC LIMIT 1")
    row = cursor.fetchone()

    conn.close()
    return row


def get_gas_history(days=7):
    """Seznam odporů plynu (čísla) za posledních 'days' dní."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT gas_resistance FROM readings
        WHERE timestamp > datetime('now', 'localtime', ?)
    """, (f"-{days} days",))
    values = [row[0] for row in cursor.fetchall()]

    conn.close()
    return values


if __name__ == "__main__":
    # Rychlý test: python3 database.py
    create_table()
    print("Tabulka vytvořena (nebo už existovala).")
    print("Poslední záznam:", get_latest())
    print("Počet záznamů za 7 dní:", len(get_gas_history(7)))
