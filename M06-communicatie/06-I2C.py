from machine import I2C, Pin

# Database of common I2C devices
BEKENDE_APPARATEN = {
    0x3C: "SSD1306 OLED Display",
    0x3D: "SSD1306 OLED Display (alternatief adres)",
    0x68: "MPU6050 IMU / DS3231 RTC",
    0x69: "MPU6050 IMU (alternatief adres)",
    0x76: "BME280 / BMP280 Sensor (controleer het chip ID)",
    0x77: "BME280 / BMP280 Sensor (alternatief adres)",
    0x48: "ADS1115 ADC",
    0x20: "PCF8574 Port Uitbreiding",
}

def smart_scan():
    """Scan and identificeer apparaten"""
    i2c = I2C(0, scl=Pin(9), sda=Pin(8), freq=400000)

    print("\nSlim I2C scannen")
    print("=" * 50)

    apparaten = i2c.scan()

    if not apparaten:
        print("[Fout] Geen apparaat gevonden")
        print("\nTroubleshooting tips:")
        print("  - Controleer SDA en SCL connecties")
        print("  - Verifieer de voeding (VCC en GND)")
        print("  - Zorg ervoor dat een pull-up weerstand aanwezig is")
        return

    print(f"[OK] Gevonden {len(apparaten)} device(s):\n")

    for apparaat in apparaten:
        hex_addr = f"0x{apparaat:02X}"
        apparaat_naam = BEKENDE_APPARATEN.get(apparaat, "Onbekend apparaat")

        print(f"Adres: {hex_addr} ({apparaat})")
        print(f"   Waarschijnlijk: {apparaat_naam}")
        print()

    print("=" * 50)

# Run the smart scanner
smart_scan()
