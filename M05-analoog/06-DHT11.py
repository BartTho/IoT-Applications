from machine import Pin
from time import sleep
import dht

sensor = dht.DHT11(Pin(15))

while True:
    sensor.measure()
    print(f"Temperatuur: {sensor.temperature()} °C, "
          f"luchtvochtigheid: {sensor.humidity()} %")
    sleep(2)
