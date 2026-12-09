# BME280 Sensor Display
# Reads temperature, pressure, and humidity from a BME280 sensor
# and displays on an Adafruit 1.12" 128x128 OLED (SH1107)

from machine import Pin, SoftI2C
from sh1107 import SH1107_I2C
import bme280_float as bme280
import time

# I2C setup - both devices share the same bus
# BME280 address: 0x76, OLED address: 0x3D
# Pimoroni Tiny 2350: Qw/ST connector on GP12 (SDA) and GP13 (SCL)
# Using SoftI2C - hardware I2C on RP2350 has issues with this display
SDA_PIN = 12
SCL_PIN = 13

i2c = SoftI2C(sda=Pin(SDA_PIN), scl=Pin(SCL_PIN), freq=400_000)

# Initialize display (128x128)
oled = SH1107_I2C(128, 128, i2c)
oled.rotate(90)

# Initialize BME280 sensor
sensor = bme280.BME280(i2c=i2c)


def draw_hline(y):
    """Draw a horizontal line across the display."""
    oled.hline(0, y, 128, 1)


def draw_degree(x, y):
    """Draw a small degree symbol (3x3 circle) at pixel position."""
    oled.pixel(x + 1, y, 1)
    oled.pixel(x, y + 1, 1)
    oled.pixel(x + 2, y + 1, 1)
    oled.pixel(x + 1, y + 2, 1)


def display_readings():
    """Read sensor data and update the OLED display."""
    t, p, h = sensor.read_compensated_data()

    oled.fill(0)

    # Header
    oled.text("Weather", 32, 4)
    oled.text("Station", 32, 16)
    draw_hline(28)

    # Temperature
    oled.text("Temp:", 4, 36)
    temp_str = "{:.1f}".format(t)
    oled.text(temp_str, 52, 36)
    # Degree symbol + C after the number
    x_after = 52 + len(temp_str) * 8
    draw_degree(x_after + 2, 36)
    oled.text("C", x_after + 8, 36)

    # Pressure (convert Pa to hPa)
    oled.text("Pres:", 4, 56)
    oled.text("{:.1f}".format(p / 100), 52, 56)
    oled.text("hPa", 4, 68)

    # Humidity
    oled.text("Humi:", 4, 88)
    #oled.text("{:.1f} %".format(h), 52, 88)
    hum_num = float(h)
    bar_width = int((hum_num / 100) * 60)

    oled.rect(4, 100, 62, 6, 1) # Border
    oled.fill_rect(5, 101, bar_width, 4, 1) # Bar

    draw_hline(110)

    oled.show()


# Main loop - read and display every 2 seconds
while True:
    display_readings()
    time.sleep(2)
