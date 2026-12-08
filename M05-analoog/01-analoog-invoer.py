from machine import ADC
from time import sleep
adc = ADC(26)  # GP26, ADC0

while True:
  value = adc.read_u16()
  print(value)
  voltage = value * 3.3 / 65535
  print(f"{voltage:.2f} V")
  time.sleep(1000)
