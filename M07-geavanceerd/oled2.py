from machine import Pin, I2C
import ssd1306

# De timeout is uitgedrukt in microseconden:
# 200_000 µs = 200 ms.
i2c = I2C(
    0,
    sda=Pin(4),
    scl=Pin(5),
    freq=100_000,
    timeout=200_000
)

print("I2C-instellingen:", i2c)
print("Gevonden adressen:", [hex(a) for a in i2c.scan()])

oled = ssd1306.SSD1306_I2C(128, 64, i2c, addr=0x3D)

oled.fill(0)
oled.text("Hallo Bart!", 8, 8)
oled.text("Pico 2 W", 8, 24)
oled.text("OLED werkt!", 8, 40)
oled.show()

print("Tekst is naar het display gestuurd.")