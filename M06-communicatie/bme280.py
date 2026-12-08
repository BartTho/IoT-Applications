"""BME280-driver voor MicroPython; sla dit bestand op als bme280.py."""
import struct
import time

class BME280:
    def __init__(self, i2c, addr=0x76):
        self.i2c = i2c
        self.addr = addr
        chip_id = i2c.readfrom_mem(addr, 0xD0, 1)[0]
        if chip_id != 0x60:
            raise RuntimeError("Geen BME280: chip-ID 0x%02X" % chip_id)
        self._load_calibration()
        self.t_fine = 0

    def _load_calibration(self):
        (self.T1, self.T2, self.T3, self.P1, self.P2, self.P3,
         self.P4, self.P5, self.P6, self.P7, self.P8, self.P9) = struct.unpack(
             "<HhhHhhhhhhhh", self.i2c.readfrom_mem(self.addr, 0x88, 24))
        self.H1 = self.i2c.readfrom_mem(self.addr, 0xA1, 1)[0]
        e = self.i2c.readfrom_mem(self.addr, 0xE1, 7)
        self.H2 = struct.unpack("<h", e[0:2])[0]
        self.H3 = e[2]
        h4 = (e[3] << 4) | (e[4] & 0x0F)
        h5 = (e[5] << 4) | (e[4] >> 4)
        self.H4 = h4 - 4096 if h4 > 2047 else h4
        self.H5 = h5 - 4096 if h5 > 2047 else h5
        self.H6 = e[6] - 256 if e[6] > 127 else e[6]

    def read_raw_data(self):
        self.i2c.writeto_mem(self.addr, 0xF2, b"\x01")
        self.i2c.writeto_mem(self.addr, 0xF4, b"\x25")
        time.sleep_ms(12)
        d = self.i2c.readfrom_mem(self.addr, 0xF7, 8)
        pressure = (d[0] << 12) | (d[1] << 4) | (d[2] >> 4)
        temperature = (d[3] << 12) | (d[4] << 4) | (d[5] >> 4)
        humidity = (d[6] << 8) | d[7]
        return temperature, pressure, humidity

    def read_compensated_data(self):
        adc_t, adc_p, adc_h = self.read_raw_data()
        var1 = (((adc_t >> 3) - (self.T1 << 1)) * self.T2) >> 11
        var2 = (((((adc_t >> 4) - self.T1) * ((adc_t >> 4) - self.T1)) >> 12) * self.T3) >> 14
        self.t_fine = var1 + var2
        temp = (self.t_fine * 5 + 128) >> 8

        var1 = self.t_fine - 128000
        var2 = var1 * var1 * self.P6
        var2 += (var1 * self.P5) << 17
        var2 += self.P4 << 35
        var1 = ((var1 * var1 * self.P3) >> 8) + ((var1 * self.P2) << 12)
        var1 = (((1 << 47) + var1) * self.P1) >> 33
        if var1 == 0:
            raise ValueError("Ongeldige drukkalibratie")
        p = 1048576 - adc_p
        p = (((p << 31) - var2) * 3125) // var1
        var1 = (self.P9 * (p >> 13) * (p >> 13)) >> 25
        var2 = (self.P8 * p) >> 19
        press = ((p + var1 + var2) >> 8) + (self.P7 << 4)

        h = self.t_fine - 76800
        h = (((((adc_h << 14) - (self.H4 << 20) - (self.H5 * h)) + 16384) >> 15) *
             (((((((h * self.H6) >> 10) * (((h * self.H3) >> 11) + 32768)) >> 10)
                + 2097152) * self.H2 + 8192) >> 14))
        h -= (((((h >> 15) * (h >> 15)) >> 7) * self.H1) >> 4)
        humidity = max(0, min(h, 419430400)) >> 12
        return temp, press, humidity

    def read(self):
        t, p, h = self.read_compensated_data()
        return t / 100, p / 256 / 100, h / 1024
