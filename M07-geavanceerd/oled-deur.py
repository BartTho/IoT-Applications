from machine import Pin, I2C
from ssd1306 import SSD1306_I2C
from time import sleep

i2c = I2C(0, scl=Pin(5), sda=Pin(4), freq=400000)
oled = SSD1306_I2C(128, 64, i2c, addr=0x3d)

def draw_door(oled, x, y, is_open):
    """Teken een deur met de linkerbovenhoek op (x, y)."""
    if is_open:
        oled.rect(x, y, 30, 44, 1)
        oled.line(x, y, x + 20, y + 6, 1)
        oled.line(x + 20, y + 6, x + 20, y + 50, 1)
        oled.line(x, y + 43, x + 20, y + 50, 1)
    else:
        oled.fill_rect(x, y, 30, 44, 1)
        oled.ellipse(x + 24, y + 22, 2, 2, 0, True)

is_open = False
for _ in range(6):
    oled.fill(0)
    draw_door(oled, 49, 10, is_open)
    oled.show()
    is_open = not is_open
    sleep(1)