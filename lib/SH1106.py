"""
MicroPython ovladač pro I2C OLED displeje s řadičem SH1106 (128x64).
"""

from micropython import const
import framebuf

SET_CONTRAST = const(0x81)
SET_ENTIRE_ON = const(0xA4)
SET_NORM_INV = const(0xA6)
SET_DISP = const(0xAE)
SET_DISP_START_LINE = const(0x40)
SET_SEG_REMAP = const(0xA0)
SET_MUX_RATIO = const(0xA8)
SET_PUMP_CTRL = const(0xAD)
SET_COM_OUT_DIR = const(0xC0)
SET_DISP_OFFSET = const(0xD3)
SET_COM_PIN_CFG = const(0xDA)
SET_DISP_CLK_DIV = const(0xD5)
SET_PRECHARGE = const(0xD9)
SET_VCOM_DESEL = const(0xDB)
SET_PAGE_ADDR = const(0xB0)
LOW_COL_ADDR = const(0x00)
HIGH_COL_ADDR = const(0x10)


class SSD1306(framebuf.FrameBuffer):
    """Základní třída pro OLED 128x64 se stránkovým adresováním (SH1106 I2C)."""

    def __init__(self, width, height, col_offset=2):
        self.width = width
        self.height = height
        self.col_offset = col_offset
        self.pages = self.height // 8
        self.buffer = bytearray(self.pages * self.width)
        super().__init__(self.buffer, self.width, self.height, framebuf.MONO_VLSB)
        self.init_display()

    def init_display(self):
        for cmd in (
            SET_DISP,                    # Displej vypnout
            SET_DISP_CLK_DIV, 0x80,
            SET_MUX_RATIO, self.height - 1,
            SET_DISP_OFFSET, 0x00,
            SET_DISP_START_LINE | 0x00,
            SET_PUMP_CTRL, 0x8B,         # Interní DC-DC měnič ZAP (SH1106)
            SET_SEG_REMAP | 0x01,
            SET_COM_OUT_DIR | 0x08,
            SET_COM_PIN_CFG, 0x12,
            SET_CONTRAST, 0xFF,
            SET_PRECHARGE, 0x1F,
            SET_VCOM_DESEL, 0x40,
            SET_ENTIRE_ON,
            SET_NORM_INV,
        ):
            self.write_cmd(cmd)
        self.fill(0)
        self.show()
        self.write_cmd(SET_DISP | 0x01)  # Displej zapnout až po vymazání

    def rotate(self, flip: bool):
        """Otočí obraz o 180° (True = otočeno, False = výchozí)."""
        if flip:
            self.write_cmd(SET_SEG_REMAP | 0x00)
            self.write_cmd(SET_COM_OUT_DIR | 0x00)
        else:
            self.write_cmd(SET_SEG_REMAP | 0x01)
            self.write_cmd(SET_COM_OUT_DIR | 0x08)

    def poweroff(self):
        self.write_cmd(SET_DISP)

    def poweron(self):
        self.write_cmd(SET_DISP | 0x01)

    def contrast(self, contrast: int):
        self.write_cmd(SET_CONTRAST)
        self.write_cmd(contrast & 0xFF)

    def invert(self, invert: bool):
        self.write_cmd(SET_NORM_INV | (1 if invert else 0))

    def show(self):
        """Odešle framebuffer po stránkách (8 řádků) – nutné pro SH1106."""
        low_col = LOW_COL_ADDR | (self.col_offset & 0x0F)
        high_col = HIGH_COL_ADDR | (self.col_offset >> 4)
        for page in range(self.pages):
            self.write_cmd(SET_PAGE_ADDR | page)
            self.write_cmd(low_col)
            self.write_cmd(high_col)
            start = page * self.width
            self.write_data(self.buffer[start : start + self.width])

    def write_cmd(self, cmd):
        raise NotImplementedError

    def write_data(self, buf):
        raise NotImplementedError


class SSD1306_I2C(SSD1306):
    """I2C rozhraní pro SH1106 (kompatibilní s main.py)."""

    def __init__(self, width, height, i2c, addr=0x3C, external_vcc=False, rotate=False):
        self.i2c = i2c
        self.addr = addr
        self.temp = bytearray(2)
        super().__init__(width, height, col_offset=2)
        if rotate:
            self.rotate(True)

    def write_cmd(self, cmd):
        self.temp[0] = 0x80
        self.temp[1] = cmd
        self.i2c.writeto(self.addr, self.temp)

    def write_data(self, buf):
        self.i2c.writeto(self.addr, b"\x40" + buf)
