# lcd_api.py

import time

class LcdApi:

    LCD_CLR = 0x01
    LCD_HOME = 0x02

    LCD_ENTRY_MODE = 0x04
    LCD_ENTRY_INC = 0x02

    LCD_ON_CTRL = 0x08
    LCD_ON_DISPLAY = 0x04
    LCD_ON_CURSOR = 0x02
    LCD_ON_BLINK = 0x01

    LCD_MOVE = 0x10

    LCD_FUNCTION = 0x20
    LCD_FUNCTION_2LINES = 0x08
    LCD_FUNCTION_RESET = 0x30

    LCD_CGRAM = 0x40
    LCD_DDRAM = 0x80

    def __init__(self, num_lines, num_columns):
        self.num_lines = num_lines
        self.num_columns = num_columns
        self.cursor_x = 0
        self.cursor_y = 0

        self.display_on()
        self.clear()

    def clear(self):
        self.hal_write_command(self.LCD_CLR)
        time.sleep_ms(2)
        self.move_to(0, 0)

    def move_to(self, x, y):
        self.cursor_x = x
        self.cursor_y = y

        addr = x

        if y == 1:
            addr += 0x40
        elif y == 2:
            addr += 0x14
        elif y == 3:
            addr += 0x54

        self.hal_write_command(self.LCD_DDRAM | addr)

    def putstr(self, string):
        for ch in string:
            self.hal_write_data(ord(ch))

    def display_on(self):
        self.hal_write_command(
            self.LCD_ON_CTRL |
            self.LCD_ON_DISPLAY
        )

    def display_off(self):
        self.hal_write_command(
            self.LCD_ON_CTRL
        )

    def hal_write_command(self, cmd):
        raise NotImplementedError

    def hal_write_data(self, data):
        raise NotImplementedError

    def hal_backlight_on(self):
        pass

    def hal_backlight_off(self):
        pass