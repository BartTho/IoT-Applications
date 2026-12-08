from machine import ADC
from time import sleep

adc = ADC(26)

while True:
    value = adc.read_u16()
    voltage = value * 3.3 / 65535
    print(value, f"{voltage:.2f} V")
    sleep(0.5)
