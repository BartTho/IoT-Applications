from machine import Pin, SPI
from time import sleep_us

spi = SPI(0, baudrate=1_000_000, polarity=0, phase=0,
          sck=Pin(2), mosi=Pin(3), miso=Pin(4))
cs = Pin(5, Pin.OUT, value=1)

def lees_temperatuur():
    data = bytearray(4)
    cs.value(0)
    try:
        sleep_us(1)
        spi.readinto(data)
    finally:
        cs.value(1)

    raw = int.from_bytes(data, "big")
    if raw & 0x00010000:
        print(f"Thermokoppelfout; foutbits: 0x{raw & 0x07:02X}")
        return None

    waarde = (raw >> 18) & 0x3FFF
    if waarde & 0x2000:
        waarde -= 0x4000  # Zet de 14-bitswaarde met teken om.
    return waarde * 0.25

temperatuur = lees_temperatuur()
if temperatuur is None:
    print("Controleer de sensor en het thermokoppel.")
else:
    print(f"Temperatuur: {temperatuur:.2f} °C")
