"""
sensor.py

Čtení dat z BME680 senzoru (Waveshare) přes I2C.
Určeno ke spuštění přímo na Raspberry Pi.
"""

import board
import adafruit_bme680


class BME680Sensor:
    def __init__(self, address=0x77, sea_level_pressure=1013.25):
        """
        address: I2C adresa senzoru (0x77 výchozí, 0x76 když je ADDR na GND)
        sea_level_pressure: tlak na hladině moře v hPa
        """
        i2c = board.I2C()
        self.sensor = adafruit_bme680.Adafruit_BME680_I2C(i2c, address=address)
        self.sensor.sea_level_pressure = sea_level_pressure

    def read(self) -> dict:
        """Vrátí slovník: teplota (°C), vlhkost (%), tlak (hPa), odpor plynu (Ω)."""
        return {
            "temperature": round(self.sensor.temperature, 2),
            "humidity": round(self.sensor.relative_humidity, 2),
            "pressure": round(self.sensor.pressure, 2),
            "gas_resistance": self.sensor.gas,
        }


if __name__ == "__main__":
    # Rychlý test: python3 sensor.py
    import time

    sensor = BME680Sensor()
    while True:
        print(sensor.read())
        time.sleep(2)
