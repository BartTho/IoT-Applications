from machine import Pin, I2C
from ssd1306 import SSD1306_I2C
import time

DEBOUNCE_MS = 50
reed = Pin(15, Pin.IN, Pin.PULL_UP)
i2c = I2C(0, scl=Pin(5), sda=Pin(4), freq=400000)
oled = SSD1306_I2C(128, 64, i2c, addr=0x3d)

door_open = reed.value() == 1
last_reading = door_open
last_change = time.ticks_ms()
changed_at = last_change
last_draw = last_change
open_count = 0

def draw_door(x, y, is_open):
    # Compact icoon dat binnen het scherm blijft.
    if is_open:
        oled.rect(x, y, 28, 36, 1)
        oled.line(x, y, x + 17, y + 5, 1)
        oled.line(x + 17, y + 5, x + 17, y + 39, 1)
        oled.line(x, y + 35, x + 17, y + 39, 1)
    else:
        oled.fill_rect(x, y, 28, 36, 1)
        oled.fill_rect(x + 22, y + 17, 3, 3, 0)

def draw_screen(now):
    seconds = time.ticks_diff(now, changed_at) // 1000
    oled.fill(0)
    oled.text("Status Buddy", 16, 0)
    oled.hline(0, 10, 128, 1)
    draw_door(4, 16, door_open)
    oled.text("DEUR", 56, 20)
    oled.text("OPEN" if door_open else "DICHT", 56, 32)
    oled.text("{} s".format(seconds), 56, 44)
    oled.text("Open: {}".format(open_count), 0, 56)
    oled.show()

draw_screen(last_draw)

while True:
    now = time.ticks_ms()
    reading = reed.value() == 1

    if reading != last_reading:
        last_reading = reading
        last_change = now

    if reading != door_open and time.ticks_diff(now, last_change) >= DEBOUNCE_MS:
        door_open = reading
        changed_at = now
        if door_open:
            open_count += 1
        draw_screen(now)
        last_draw = now

    if time.ticks_diff(now, last_draw) >= 1000:
        draw_screen(now)
        last_draw = now

    time.sleep_ms(10)