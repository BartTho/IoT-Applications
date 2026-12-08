from machine import I2C, Pin

# I2C0: SDA op GP8, SCL op GP9, gewenste frequentie 400 kHz.
i2c = I2C(0, scl=Pin(9), sda=Pin(8), freq=400000)

print("I2C is geconfigureerd")
print(i2c)

adressen = i2c.scan()
print([hex(adres) for adres in adressen])
