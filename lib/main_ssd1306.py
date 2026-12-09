# BME280 Sensor Display (SSD1306 version)
# Reads temperature, pressure, and humidity from a BME280 sensor
# and displays on a 128x64 SSD1306 OLED

from machine import Pin, I2C, SoftI2C
from ssd1306 import SSD1306_I2C
import bme280_float as bme280
import time

# Separate I2C buses for each device
# BME280 needs hardware I2C, OLED needs SoftI2C (RP2350 quirk)

# OLED (SSD1306) on SoftI2C - GP0 (SDA), GP1 (SCL)
i2c_oled = SoftI2C(sda=Pin(0), scl=Pin(1), freq=100_000)

# BME280 on hardware I2C1 - GP2 (SDA), GP3 (SCL)
i2c_sensor = I2C(1, sda=Pin(2), scl=Pin(3), freq=400_000)

# Initialize display (128x64)
oled = SSD1306_I2C(128, 64, i2c_oled)

# Initialize BME280 sensor
sensor = bme280.BME280(i2c=i2c_sensor)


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

    # Temperature
    oled.text("Temp:", 0, 0)
    temp_str = "{:.1f}".format(t)
    oled.text(temp_str, 48, 0)
    x_after = 48 + len(temp_str) * 8
    draw_degree(x_after + 2, 0)
    oled.text("C", x_after + 8, 0)

    # Divider
    oled.hline(0, 12, 128, 1)

    # Pressure (convert Pa to hPa)
    oled.text("Pres:", 0, 20)
    oled.text("{:.1f}".format(p / 100), 48, 20)
    oled.text("hPa", 48, 32)

    # Divider
    oled.hline(0, 42, 128, 1)

    # Humidity
    oled.text("Humi:", 0, 50)
    oled.text("{:.1f} %".format(h), 48, 50)

    oled.show()


# Main loop - read and display every 2 seconds
while True:
    display_readings()
    time.sleep(2)
