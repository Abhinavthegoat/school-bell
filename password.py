import time
from keypad import Keypad

kp = Keypad()

PASSWORD = "1426"

def check_password(lcd):

    entered = ""

    lcd.clear()
    lcd.putstr("ALARM!")
    lcd.move_to(0,1)
    lcd.putstr("Pass: ")

    while True:

        key = kp.get_key()

        if key.isdigit():

            entered += key

            lcd.move_to(6 + len(entered)-1,1)
            lcd.putstr("*")

        if len(entered) == 4:

            if entered == PASSWORD:
                return True

            entered = ""

            lcd.clear()
            lcd.putstr("Wrong Pass")
            time.sleep(2)

            lcd.clear()
            lcd.putstr("ALARM!")
            lcd.move_to(0,1)
            lcd.putstr("Pass: ")