from machine import I2C, Pin
from i2c_lcd import I2cLcd


class LCD:
 
    def __init__(self):

        # Your confirmed working I2C pins
        self.i2c = I2C(
            0,
            sda=Pin(0),
            scl=Pin(4),
            freq=100000
        )

        # Scan I2C devices
        devices = self.i2c.scan()
        print("I2C devices:", devices)

        if not devices:
            raise Exception("LCD not found")

        # LCD address = 0x27
        if 39 in devices:
            self.address = 39
        else:
            self.address = devices[0]

        print("Using LCD address:", hex(self.address))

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
        self.write(0, 0, line1[:16])
        self.write(1, 0, line2[:16])

    def home(self):
        self.message(
            "SMART SCHOOL",
            "BELL SYSTEM"
        )

    def show_time(self, current_time, next_bell):
        self.clear()
        self.write(0, 0, current_time)
        self.write(1, 0, "Alarm:" + str(next_bell))
        