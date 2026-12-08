from machine import Pin, SPI

spi = SPI(0, baudrate=1_000_000, polarity=0, phase=0,
          sck=Pin(2), mosi=Pin(3), miso=Pin(4))
cs = Pin(5, Pin.OUT, value=1)  # Hoog: apparaat niet geselecteerd

cs.value(0)                   # Selecteer het apparaat.
spi.write(b'\x01\x02\x03')   # Verzend drie bytes.
data = spi.read(3)            # Lees daarna drie bytes.
cs.value(1)                   # Deselecteer het apparaat.
print(data)
