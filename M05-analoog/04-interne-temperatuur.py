from machine import ADC
from time import sleep

sensor = ADC(4)

while True:
    voltage = sensor.read_u16() * 3.3 / 65535
    temperature = 27 - (voltage - 0.706) / 0.001721
    print(f"{temperature:.1f} °C")
    sleep(1)
