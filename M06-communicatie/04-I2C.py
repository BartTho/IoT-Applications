from machine import I2C, Pin

i2c = I2C(0, scl=Pin(9), sda=Pin(8), freq=100000)
apparaten = i2c.scan()

if apparaten:
    print(f"Aantal gevonden adressen: {len(apparaten)}")
    for adres in apparaten:
        print(f"Decimaal: {adres}, hexadecimaal: 0x{adres:02X}")
else:
    print("Geen I2C-apparaten gevonden")
