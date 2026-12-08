from machine import I2C, Pin

i2c = I2C(0, scl=Pin(9), sda=Pin(8), freq=100000)
print("I2C-verbinding controleren...")

apparaten = i2c.scan()

if apparaten:
    print(f"{len(apparaten)} appara(a)t(en) gevonden:")
    for adres in apparaten:
        print(f"  - Adres: 0x{adres:02X}")
else:
    print("Geen apparaten gevonden; controleer de bedrading.")
