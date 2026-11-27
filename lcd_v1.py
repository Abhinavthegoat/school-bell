from machine import I2C, Pin
from i2c_lcd import I2cLcd


class LCD:

    def __init__(self):

        # Create I2C bus
        self.i2c = I2C(
            0,
            sda=Pin(21),
            scl=Pin(22),
            freq=400000
        )

        # Scan for I2C devices
        devices = self.i2c.scan()
        print("I2C devices:", devices)

        if not devices:
            raise Exception("LCD not found")

        # Use the first detected I2C device
        self.address = devices[0]
        print("Using LCD address:", hex(self.address))

        # Initialize LCD
        self.lcd = I2cLcd(
            self.i2c,
            self.address,
            2,
            16
        )

        self.clear()

    def clear(self):
        self.lcd.clear()

    def write(self, row, col, text):
        self.lcd.move_to(col, row)
        self.lcd.putstr(str(text))

    def message(self, line1, line2=""):
        self.clear()
        self.write(0, 0, line1)
        self.write(1, 0, line2)

    def home(self):
        self.message(
            "SMART SCHOOL",
            "BELL SYSTEM"
        )

    def show_time(self, current_time, next_bell):
        self.clear()
        self.write(0, 0, current_time)
        self.write(1, 0, "Next:" + str(next_bell))
        