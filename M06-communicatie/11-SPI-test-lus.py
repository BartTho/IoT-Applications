from machine import Pin, SPI

spi = SPI(0, baudrate=1_000_000, polarity=0, phase=0,
          sck=Pin(2), mosi=Pin(3), miso=Pin(4))

bericht = b'\x01\x02\x03'
ontvangen = bytearray(len(bericht))
spi.write_readinto(bericht, ontvangen)
print(ontvangen)
