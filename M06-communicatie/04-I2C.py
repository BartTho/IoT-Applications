from machine import I2C, Pin

def scan_i2c():
    i2c = I2C(0, scl=Pin(9), sda=Pin(8), freq=100000)
    apparaten = i2c.scan()

    if not apparaten:
        print("Geen apparaten gevonden")
        return

    print("Hexadecimaal | Decimaal | Binair")
    print("-" * 34)
    for adres in apparaten:
        print(f"0x{adres:02X}         | {adres:3d}      | {adres:08b}")

scan_i2c()
