from machine import I2C, Pin
import bme280

i2c = I2C(0, scl=Pin(9), sda=Pin(8), freq=100000)
adres = 0x76  # Wijzig naar 0x77 indien nodig.

if adres not in i2c.scan():
    print(f"Geen antwoord op adres 0x{adres:02X}")
else:
    sensor = bme280.BME280(i2c, addr=adres)
    temperatuur, druk, vochtigheid = sensor.read()
    print(f"Temperatuur: {temperatuur:.2f} °C")
    print(f"Luchtdruk: {druk:.2f} hPa")
    print(f"Relatieve luchtvochtigheid: {vochtigheid:.2f} %")
