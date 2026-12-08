from machine import Pin
from time import sleep

led = Pin(15, Pin.OUT)                  # GP15 als uitgang
knop = Pin(14, Pin.IN, Pin.PULL_UP)   # GP14 als ingang met pull-up

while True:
    if knop.value() == 0:  # Knop ingedrukt
      led.toggle()   # Wissel naar de andere toestand
      time.sleep(500)
