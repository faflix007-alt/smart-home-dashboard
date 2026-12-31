"""
log_reading.py

Jedno měření: přečte senzor a uloží záznam do databáze.
Spouští ho cron (každou minutu), ručně: python3 log_reading.py
"""

from datetime import datetime

from sensor import BME680Sensor
from database import create_table, insert_reading

create_table()

sensor = BME680Sensor()
data = sensor.read()
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

insert_reading(data, timestamp)
print("Uloženo:", data, "čas:", timestamp)
