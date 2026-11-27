from machine import Pin
import time

class Keypad:

    keys = [
        ['1','2','3','A'],
        ['4','5','6','B'],
        ['7','8','9','C'],
        ['*','0','#','D']
    ]

    def __init__(self):

        self.rows = [

            Pin(13,Pin.OUT),
            Pin(14,Pin.OUT),
            Pin(27,Pin.OUT),
            Pin(26,Pin.OUT)

        ]

        self.cols = [

            Pin(25,Pin.IN,Pin.PULL_DOWN),
            Pin(33,Pin.IN,Pin.PULL_DOWN),
            Pin(32,Pin.IN,Pin.PULL_DOWN),
            Pin(5,Pin.IN,Pin.PULL_DOWN)

        ]

    def get_key(self):

        for r in range(4):

            for row in self.rows:
                row.value(0)

            self.rows[r].value(1)

            for c in range(4):

                if self.cols[c].value():

                    time.sleep_ms(200)

                    while self.cols[c].value():
                        pass

                    return self.keys[r][c]

        return None