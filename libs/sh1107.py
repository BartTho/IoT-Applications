# MicroPython SH1107 OLED driver, I2C interface
# For Adafruit 1.12" 128x128 OLED (STEMMA QT / Qwiic)
#
# The SH1107 is similar to the SSD1306 but supports 128x128 displays.
# Key difference: SH1107 uses page addressing mode (no horizontal mode),
# so data must be written one page at a time.

from micropython import const
import framebuf

# Register definitions
SET_CONTRAST = const(0x81)
SET_ENTIRE_ON = const(0xA4)
SET_NORM_INV = const(0xA6)
SET_DISP = const(0xAE)
SET_DISP_START_LINE = const(0xDC)
SET_SEG_REMAP = const(0xA0)
SET_MUX_RATIO = const(0xA8)
SET_COM_OUT_DIR = const(0xC0)
SET_DISP_OFFSET = const(0xD3)
SET_DISP_CLK_DIV = const(0xD5)
SET_PRECHARGE = const(0xD9)
SET_VCOM_DESEL = const(0xDB)
SET_PAGE_ADDR = const(0xB0)
SET_MEM_MODE = const(0x20)


class SH1107(framebuf.FrameBuffer):
    def __init__(self, width, height, external_vcc):
        self.width = width
        self.height = height
        self.external_vcc = external_vcc
        self._phys_width = width
        self._phys_height = height
        self._rotation = 0
        self.pages = self.height // 8
        self.buffer = bytearray(self.pages * self.width)
        super().__init__(self.buffer, self.width, self.height, framebuf.MONO_VLSB)
        self.init_display()

    def init_display(self):
        for cmd in (
            SET_DISP | 0x00,  # display off
            SET_DISP_START_LINE, 0x00,
            SET_CONTRAST, 0x4F,
            SET_MEM_MODE,  # page addressing mode (single byte on SH1107)
            SET_SEG_REMAP | 0x00,  # column addr 0 mapped to SEG0
            SET_COM_OUT_DIR | 0x00,  # scan from COM0 to COM[N]
            SET_MUX_RATIO, self.height - 1,
            SET_DISP_OFFSET, 0x00,
            SET_DISP_CLK_DIV, 0x80,
            SET_PRECHARGE, 0x22,
            SET_VCOM_DESEL, 0x35,
            SET_ENTIRE_ON,  # output follows RAM contents
            SET_NORM_INV,  # not inverted
            SET_DISP | 0x01,  # display on
        ):
            self.write_cmd(cmd)
        self.fill(0)
        self.show()

    def poweroff(self):
        self.write_cmd(SET_DISP | 0x00)

    def poweron(self):
        self.write_cmd(SET_DISP | 0x01)

    def contrast(self, contrast):
        self.write_cmd(SET_CONTRAST)
        self.write_cmd(contrast)

    def invert(self, invert):
        self.write_cmd(SET_NORM_INV | (invert & 1))

    def rotate(self, angle):
        """Rotate the display by 0, 90, 180, or 270 degrees clockwise."""
        if angle not in (0, 90, 180, 270):
            raise ValueError("Rotation must be 0, 90, 180, or 270")

        self._rotation = angle

        if angle == 0:
            self.write_cmd(SET_SEG_REMAP | 0x00)
            self.write_cmd(SET_COM_OUT_DIR | 0x00)
            self.width = self._phys_width
            self.height = self._phys_height
        elif angle == 180:
            self.write_cmd(SET_SEG_REMAP | 0x01)
            self.write_cmd(SET_COM_OUT_DIR | 0x08)
            self.width = self._phys_width
            self.height = self._phys_height
        else:  # 90 or 270 - software rotation
            self.write_cmd(SET_SEG_REMAP | 0x00)
            self.write_cmd(SET_COM_OUT_DIR | 0x00)
            self.width = self._phys_height
            self.height = self._phys_width

        self.pages = self.height // 8
        self.buffer = bytearray(self.pages * self.width)
        super().__init__(self.buffer, self.width, self.height, framebuf.MONO_VLSB)
        self.fill(0)
        self.show()

    def show(self):
        pw = self._phys_width
        ph = self._phys_height
        phys_pages = ph // 8
        if self._rotation in (0, 180):
            buf = memoryview(self.buffer)
            for page in range(phys_pages):
                self.write_cmd(SET_PAGE_ADDR | page)
                self.write_cmd(0x00)  # lower column address = 0
                self.write_cmd(0x10)  # upper column address = 0
                start = page * pw
                self.write_data(buf[start:start + pw])
        else:
            self._show_rotated()

    def _show_rotated(self):
        pw = self._phys_width
        ph = self._phys_height
        phys_pages = ph // 8
        buf = bytearray(phys_pages * pw)
        vw = self.width
        v_pages = self.height >> 3

        for page in range(v_pages):
            base = page * vw
            page8 = page << 3
            for vx in range(vw):
                byte = self.buffer[base + vx]
                if not byte:
                    continue
                for bit in range(8):
                    if byte & (1 << bit):
                        vy = page8 + bit
                        if self._rotation == 90:
                            px = pw - 1 - vy
                            py = vx
                        else:  # 270
                            px = vy
                            py = ph - 1 - vx
                        buf[(py >> 3) * pw + px] |= 1 << (py & 7)

        phys_buf = memoryview(buf)
        for page in range(phys_pages):
            self.write_cmd(SET_PAGE_ADDR | page)
            self.write_cmd(0x00)
            self.write_cmd(0x10)
            start = page * pw
            self.write_data(phys_buf[start:start + pw])


class SH1107_I2C(SH1107):
    def __init__(self, width, height, i2c, addr=0x3D, external_vcc=False):
        self.i2c = i2c
        self.addr = addr
        self.temp = bytearray(2)
        super().__init__(width, height, external_vcc)

    def write_cmd(self, cmd):
        self.temp[0] = 0x80  # Co=1, D/C#=0
        self.temp[1] = cmd
        self.i2c.writeto(self.addr, self.temp)

    def write_data(self, buf):
        data = b"\x40" + bytes(buf)
        self.i2c.writeto(self.addr, data)
