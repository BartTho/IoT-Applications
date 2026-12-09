from machine import Pin, I2C

i2c = I2C(0, sda=Pin(4), scl=Pin(5), freq=100_000)
adressen = i2c.scan()

if adressen:
    print("Gevonden I2C-adressen:")
    for adres in adressen:
        print("  0x{:02X} ({})".format(adres, adres))
else:
    print("Geen apparaten gevonden. Controleer voeding en bedrading.")