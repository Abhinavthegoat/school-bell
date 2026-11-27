# i2c_lcd.py
# HD44780 I2C LCD Driver for ESP32 + PCF8574T

import utime
from lcd_api import LcdApi


class I2cLcd(LcdApi):

    LCD_RS = 0x01
    LCD_RW = 0x02
    LCD_EN = 0x04
    LCD_BACKLIGHT = 0x08

    def __init__(self, i2c, i2c_addr, num_lines, num_columns):
        self.i2c = i2c
        self.i2c_addr = i2c_addr

        # Turn backlight on
        self.i2c.writeto(self.i2c_addr, bytes([self.LCD_BACKLIGHT]))
        utime.sleep_ms(20)

        # LCD reset sequence
        self.hal_write_init_nibble(0x03)
        utime.sleep_ms(5)

        self.hal_write_init_nibble(0x03)
        utime.sleep_ms(5)

        self.hal_write_init_nibble(0x03)
        utime.sleep_ms(1)

        self.hal_write_init_nibble(0x02)
        utime.sleep_ms(1)

        super().__init__(num_lines, num_columns)

    def hal_write_init_nibble(self, nibble):
        data = (nibble << 4) | self.LCD_BACKLIGHT

        self.i2c.writeto(self.i2c_addr, bytes([data]))
        self.i2c.writeto(self.i2c_addr, bytes([data | self.LCD_EN]))
        utime.sleep_us(1)
        self.i2c.writeto(self.i2c_addr, bytes([data]))
        utime.sleep_us(50)

    def hal_pulse_enable(self, data):
        data |= self.LCD_BACKLIGHT

        self.i2c.writeto(self.i2c_addr, bytes([data]))
        self.i2c.writeto(self.i2c_addr, bytes([data | self.LCD_EN]))
        utime.sleep_us(1)
        self.i2c.writeto(self.i2c_addr, bytes([data]))
        utime.sleep_us(50)

    def hal_write(self, value, mode):
        high = (value & 0xF0) | mode
        low = ((value << 4) & 0xF0) | mode

        self.hal_pulse_enable(high)
        self.hal_pulse_enable(low)

    def hal_write_command(self, cmd):
        self.hal_write(cmd, 0)

    def hal_write_data(self, data):
        self.hal_write(data, self.LCD_RS)

    def hal_backlight_on(self):
        self.i2c.writeto(self.i2c_addr, bytes([self.LCD_BACKLIGHT]))

    def hal_backlight_off(self):
        self.i2c.writeto(self.i2c_addr, bytes([0]))