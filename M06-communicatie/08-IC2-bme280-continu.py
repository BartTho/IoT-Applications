from machine import I2C, Pin
import bme280
from time import sleep

i2c = I2C(0, scl=Pin(9), sda=Pin(8), freq=100000)
sensor = bme280.BME280(i2c, addr=0x76)  # Pas het adres aan indien nodig.

try:
    while True:
        temperatuur, druk, vochtigheid = sensor.read()
        print(f"{temperatuur:.2f} °C | {druk:.2f} hPa | {vochtigheid:.2f} %")
        sleep(2)
except KeyboardInterrupt:
    print("Metingen gestopt")
