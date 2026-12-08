from machine import Pin, ADC, PWM
from time import sleep_ms, ticks_ms, ticks_diff

ldr = ADC(26)
led = PWM(Pin(15))
led.freq(1000)
button = Pin(14, Pin.IN, Pin.PULL_UP)

TURN_ON_BELOW = 0.90
TURN_OFF_ABOVE = 1.40
FADE_STEP = 1500
FULL_BRIGHTNESS = 65535
SAMPLES = 16

light_wanted = False
override = False
duty = 0
stable_button = button.value()
last_reading = stable_button
last_change = ticks_ms()

def read_volts():
    total = 0
    for _ in range(SAMPLES):
        total += ldr.read_u16()
    return total / SAMPLES / 65535 * 3.3

try:
    while True:
        volts = read_volts()
        if not light_wanted and volts < TURN_ON_BELOW:
            light_wanted = True
        elif light_wanted and volts > TURN_OFF_ABOVE:
            light_wanted = False

        reading = button.value()
        now = ticks_ms()
        if reading != last_reading:
            last_reading = reading
            last_change = now
        if reading != stable_button and ticks_diff(now, last_change) >= 50:
            stable_button = reading
            if stable_button == 0:
                override = not override
                print("Handmatig aan" if override else "Automatisch")

        target = FULL_BRIGHTNESS if light_wanted or override else 0
        if duty < target:
            duty = min(duty + FADE_STEP, target)
        elif duty > target:
            duty = max(duty - FADE_STEP, target)
        led.duty_u16(duty)
        sleep_ms(20)
finally:
    led.duty_u16(0)
    led.deinit()
