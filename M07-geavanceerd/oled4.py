from machine import Pin, I2C
import ssd1306
import time

# I2C-verbinding met voldoende tijd voor het volledige scherm
i2c = I2C(
    0,
    sda=Pin(4),
    scl=Pin(5),
    freq=100_000,
    timeout=200_000
)

oled = ssd1306.SSD1306_I2C(128, 64, i2c, addr=0x3D)

tekst = "Hallo Bart! Welkom bij de Pico 2 W."
tekstbreedte = len(tekst) * 8  # Het standaardlettertype is 8 pixels breed

while True:
    # Begin rechts buiten het scherm en beweeg naar links.
    for x in range(128, -tekstbreedte - 1, -1):
        oled.fill(0)

        # Vaste titel bovenaan
        oled.text("SCROLLENDE TEKST", 0, 0)
        oled.hline(0, 12, 128, 1)

        # Scrollende tekst op verticale positie 28
        oled.text(tekst, x, 28)

        oled.show()
        time.sleep_ms(10)