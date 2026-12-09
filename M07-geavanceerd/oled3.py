"""OLED-test voor Pico 2 W en een 128x64 I2C-display.

Zet de driver van jouw controller als sh1106.py of ssd1306.py op de Pico.
Pas CONTROLLER en ADRES aan na controle van het onderdeel en de I2C-scan.
"""
from machine import Pin, I2C
from time import sleep

CONTROLLER = "SSD1306"  # Adafruit 1,3-inch product 938; controleer je model.
ADRES = 0x3D          # Gebruik het adres uit scan_i2c.py.
BREEDTE = 128
HOOGTE = 64

# Een volledig 128x64-beeld duurt bij 100 kHz al ruim 90 ms.
i2c = I2C(0, sda=Pin(4), scl=Pin(5), freq=100_000, timeout=200_000)
adressen = i2c.scan()
print("I2C-adressen:", ["0x{:02X}".format(a) for a in adressen])
if ADRES not in adressen:
    raise RuntimeError("OLED-adres niet gevonden; controleer scan en bedrading")

if CONTROLLER == "SH1106":
    import sh1106
    oled = sh1106.SH1106_I2C(BREEDTE, HOOGTE, i2c, addr=ADRES)
    oled.sleep(False)
elif CONTROLLER == "SSD1306":
    import ssd1306
    oled = ssd1306.SSD1306_I2C(BREEDTE, HOOGTE, i2c, addr=ADRES)
else:
    raise ValueError("Kies SH1106 of SSD1306")

# Scherm 1: tekst en kader.
oled.fill(0)
oled.rect(0, 0, 128, 64, 1)
oled.text("Hallo wereld!", 8, 8, 1)
oled.text("Pico 2 W", 8, 24, 1)
oled.text("OLED test OK", 8, 40, 1)
oled.show()
sleep(4)

# Scherm 2: zelfgetekend IoT-logo.
oled.fill(0)
oled.rect(2, 2, 124, 60, 1)
oled.text("IoT", 52, 12, 1)
oled.line(64, 27, 64, 43, 1)
oled.line(64, 35, 38, 35, 1)
oled.line(64, 35, 90, 35, 1)
oled.fill_rect(34, 31, 8, 8, 1)
oled.fill_rect(86, 31, 8, 8, 1)
oled.fill_rect(60, 42, 8, 8, 1)
oled.text("Pico 2 W", 32, 54, 1)
oled.show()
print("Klaar: tekst en daarna logo getoond.")
