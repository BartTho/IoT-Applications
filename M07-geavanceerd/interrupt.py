from machine import Pin, disable_irq, enable_irq
from time import sleep, ticks_ms, ticks_diff

button = Pin(14, Pin.IN, Pin.PULL_UP)
led = Pin(15, Pin.OUT)

pressed = False
last_press = ticks_ms()

def on_press(pin):
    global pressed, last_press
    now = ticks_ms()
    if ticks_diff(now, last_press) >= 200:
        last_press = now
        pressed = True

button.irq(trigger=Pin.IRQ_FALLING, handler=on_press)

presses = 0
while True:
    # Neem de vlag atomair over en wis ze.
    state = disable_irq()
    event = pressed
    pressed = False
    enable_irq(state)

    if event:
        presses += 1
        led.toggle()
        print("Aantal drukken:", presses)
    sleep(0.05)