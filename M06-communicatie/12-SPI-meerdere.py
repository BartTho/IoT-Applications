from machine import Pin, SPI

spi = SPI(0, baudrate=1_000_000, polarity=0, phase=0,
          sck=Pin(2), mosi=Pin(3), miso=Pin(4))
cs_sensor = Pin(5, Pin.OUT, value=1)
cs_display = Pin(6, Pin.OUT, value=1)

# Illustratie: de opdracht moet bij het apparaat passen.
cs_sensor.value(0)
try:
    spi.write(b'\x00')
finally:
    cs_sensor.value(1)
