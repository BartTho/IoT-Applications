from machine import Pin
from time import sleep_ms
import onewire
import ds18x20

sensor = ds18x20.DS18X20(onewire.OneWire(Pin(4)))
roms = sensor.scan()
print("Gevonden sensoren:", roms)

while True:
    sensor.convert_temp()
    sleep_ms(750)
    for rom in roms:
        print(f"{sensor.read_temp(rom):.2f} °C")
