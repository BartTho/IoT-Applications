from machine import Pin
from time import sleep
              # GP15 als uitgang
button = Pin(14, Pin.IN, Pin.PULL_UP)   # GP14 als ingang met pull-up

while True:
    if button.value() == 0:  # Knop ingedrukt
        print("Knop ingedrukt")
    sleep(0.01)