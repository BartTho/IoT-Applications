from machine import I2C, Pin

MOGELIJKE_APPARATEN = {
    0x3C: "OLED-display of ander apparaat",
    0x68: "MPU6050, DS3231 of ander apparaat",
    0x76: "BME280, BMP280 of ander apparaat",
    0x77: "BME280, BMP280 of ander apparaat",
}

i2c = I2C(0, scl=Pin(9), sda=Pin(8), freq=100000)
for adres in i2c.scan():
    naam = MOGELIJKE_APPARATEN.get(adres, "Onbekend apparaat")
    print(f"0x{adres:02X}: mogelijk {naam}")
