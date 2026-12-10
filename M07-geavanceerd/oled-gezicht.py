from machine import Pin, I2C
from ssd1306 import SSD1306_I2C

i2c = I2C(0, scl=Pin(5), sda=Pin(4), freq=400000)
oled = SSD1306_I2C(128, 64, i2c, addr=0x3d)

oled.fill(0)
oled.ellipse(64, 32, 30, 30, 1)      # Omtrek van het gezicht
oled.ellipse(54, 25, 3, 3, 1, True)   # Linkeroog
oled.ellipse(74, 25, 3, 3, 1, True)   # Rechteroog
oled.line(50, 42, 64, 50, 1)
oled.line(64, 50, 78, 42, 1)
oled.show()