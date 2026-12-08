import network
import time
from secrets import WIFI_SSID, WIFI_PASSWORD

wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(WIFI_SSID, WIFI_PASSWORD)

start = time.ticks_ms()
while not wlan.isconnected() and time.ticks_diff(time.ticks_ms(), start) < 20000:
    print("Verbinden...")
    time.sleep(1)

if wlan.isconnected():
    print("Verbonden:", wlan.ifconfig())
else:
    print("Geen verbinding binnen 20 seconden")
