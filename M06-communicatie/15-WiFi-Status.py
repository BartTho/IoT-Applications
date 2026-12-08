import network
import time
from machine import Pin, I2C
from ssd1306 import SSD1306_I2C
from sam import SAM
from secrets import WIFI_SSID, WIFI_PASSWORD

i2c = I2C(0, scl=Pin(5), sda=Pin(4), freq=400000)
oled = SSD1306_I2C(128, 64, i2c, addr=0x3c)
sam = SAM(pin=0)

def show(line1, line2=""):
    oled.fill(0)
    oled.text("Status Buddy", 16, 0)
    oled.hline(0, 10, 128, 1)
    oled.text(line1, 0, 24)
    oled.text(line2, 0, 40)
    oled.show()

show("Verbinden...")
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(WIFI_SSID, WIFI_PASSWORD)

start = time.ticks_ms()
while not wlan.isconnected() and time.ticks_diff(time.ticks_ms(), start) < 20000:
    time.sleep(1)

if wlan.isconnected():
    ip = wlan.ifconfig()[0]
    show("Wi-Fi verbonden", ip)
    sam.say("Wi-Fi connected")
else:
    show("Geen Wi-Fi", "Controleer")
    sam.say("No Wi-Fi")
