import time
import ujson
from machine import Pin

from keypad import Keypad
from lcd import LCD
from rtc import get_time


# =====================================
# HARDWARE
# =====================================

keypad = Keypad()
lcd = LCD()

buzzer = Pin(16, Pin.OUT)
buzzer.off()


# =====================================
# SETTINGS
# =====================================

PROGRAM_CODE = "1357"
EMERGENCY_CODE = "2468"

FILE = "periods.json"

MAX_PERIODS = 15


# =====================================
# LOAD DATA
# =====================================

def load_data():

    try:
        with open(FILE, "r") as f:
            return ujson.load(f)

    except:

        data = {
            "count": 0,
            "periods": []
        }

        save_data(data)

        return data


# =====================================
# SAVE DATA
# =====================================

def save_data(data):

    with open(FILE, "w") as f:
        ujson.dump(data, f)


# =====================================
# ENTER CODE
# =====================================

def enter_code(first_key):

    code = first_key

    lcd.message(
        "ENTER CODE",
        "*" * len(code)
    )

    while True:

        key = keypad.get_key()

        if key is None:
            time.sleep_ms(30)
            continue

        # NUMBER
        if key in "0123456789":

            if len(code) < 4:

                code += key

                lcd.message(
                    "ENTER CODE",
                    "*" * len(code)
                )

        # CONFIRM
        elif key == "#":

            return code

        # BACKSPACE
        elif key == "*":

            if len(code) > 0:

                code = code[:-1]

                lcd.message(
                    "ENTER CODE",
                    "*" * len(code)
                )

        time.sleep_ms(30)


# =====================================
# ENTER NUMBER OF PERIODS
# =====================================

def enter_period_count():

    entered = ""

    lcd.message(
        "NO. OF PERIODS",
        "1-15"
    )

    while True:

        key = keypad.get_key()

        if key is None:
            time.sleep_ms(30)
            continue

        # NUMBER
        if key in "0123456789":

            if len(entered) < 2:

                entered += key

                lcd.message(
                    "NO. OF PERIODS",
                    entered
                )

        # CONFIRM
        elif key == "#":

            if entered != "":

                number = int(entered)

                if 1 <= number <= MAX_PERIODS:

                    return number

            lcd.message(
                "INVALID",
                "ENTER 1-15"
            )

            time.sleep(1.5)

            entered = ""

            lcd.message(
                "NO. OF PERIODS",
                "1-15"
            )

        # BACKSPACE
        elif key == "*":

            if len(entered) > 0:

                entered = entered[:-1]

            lcd.message(
                "NO. OF PERIODS",
                entered if entered else "1-15"
            )

        time.sleep_ms(30)


# =====================================
# ENTER NEW PERIOD TIME
# =====================================

def enter_time(period_number, old_time=None):

    entered = ""

    lcd.message(
        "PERIOD " + str(period_number),
        "HHMM"
    )

    while True:

        key = keypad.get_key()

        if key is None:
            time.sleep_ms(30)
            continue

        # NUMBER
        if key in "0123456789":

            if len(entered) < 4:

                entered += key

                if len(entered) <= 2:

                    display = entered

                else:

                    display = (
                        entered[:2]
                        + ":"
                        + entered[2:]
                    )

                lcd.message(
                    "PERIOD " + str(period_number),
                    display
                )

        # CONFIRM
        elif key == "#":

            if len(entered) == 4:

                hour = int(entered[:2])
                minute = int(entered[2:])

                if hour <= 23 and minute <= 59:

                    return "{:02d}:{:02d}".format(
                        hour,
                        minute
                    )

            lcd.message(
                "INVALID TIME",
                "USE HHMM"
            )

            time.sleep(1.5)

            entered = ""

            lcd.message(
                "PERIOD " + str(period_number),
                "HHMM"
            )

        # BACKSPACE
        elif key == "*":

            if len(entered) > 0:

                entered = entered[:-1]

            if len(entered) == 0:

                display = "HHMM"

            elif len(entered) <= 2:

                display = entered

            else:

                display = (
                    entered[:2]
                    + ":"
                    + entered[2:]
                )

            lcd.message(
                "PERIOD " + str(period_number),
                display
            )

        time.sleep_ms(30)


# =====================================
# PROGRAM BRAND NEW PERIODS
# =====================================

def program_periods():

    count = enter_period_count()

    periods = []

    for number in range(1, count + 1):

        alarm_time = enter_time(number)

        periods.append(alarm_time)

        lcd.message(
            "PERIOD " + str(number),
            "SAVED " + alarm_time
        )

        time.sleep(1)

    data = {
        "count": count,
        "periods": periods
    }

    save_data(data)

    lcd.message(
        "ALL PERIODS",
        "SAVED!"
    )

    time.sleep(2)


# =====================================
# DELETE PERIOD
# =====================================

def delete_period(index):

    data = load_data()

    periods = data.get("periods", [])

    if index >= len(periods):
        return False

    period_number = index + 1
    old_time = periods[index]

    # -------------------------------
    # CONFIRMATION SCREEN
    # -------------------------------

    lcd.message(
        "DELETE P" + str(period_number) + "?",
        old_time
    )

    while True:

        key = keypad.get_key()

        if key is None:
            time.sleep_ms(30)
            continue

        # YES - DELETE
        if key == "#":

            periods.pop(index)

            data["periods"] = periods
            data["count"] = len(periods)

            save_data(data)

            lcd.message(
                "PERIOD DELETED",
                "P" + str(period_number)
            )

            time.sleep(1.5)

            return True

        # NO - CANCEL
        elif key == "*":

            lcd.message(
                "DELETE CANCEL",
                "P" + str(period_number)
            )

            time.sleep(1.2)

            return False

        time.sleep_ms(30)


# =====================================
# EDIT SAVED PERIODS
# =====================================

def edit_periods():

    data = load_data()

    periods = data.get("periods", [])

    if len(periods) == 0:

        lcd.message(
            "NO PERIODS",
            "SAVED"
        )

        time.sleep(2)

        return

    selected = 0

    while True:

        # -----------------------------
        # SHOW SELECTED PERIOD
        # -----------------------------

        lcd.message(
            "P" + str(selected + 1),
            periods[selected]
        )

        key = keypad.get_key()

        if key is None:

            time.sleep_ms(50)
            continue

        # -----------------------------
        # UP
        # -----------------------------

        if key == "A":

            selected -= 1

            if selected < 0:

                selected = len(periods) - 1

        # -----------------------------
        # DOWN
        # -----------------------------

        elif key == "B":

            selected += 1

            if selected >= len(periods):

                selected = 0

        # -----------------------------
        # EDIT
        # -----------------------------

        elif key == "#":

            old_time = periods[selected]

            new_time = enter_time(
                selected + 1,
                old_time
            )

            periods[selected] = new_time

            data["periods"] = periods
            data["count"] = len(periods)

            save_data(data)

            lcd.message(
                "P" + str(selected + 1) + " SAVED",
                new_time
            )

            time.sleep(1.5)

        # -----------------------------
        # DELETE
        # -----------------------------

        elif key == "*":

            deleted = delete_period(selected)

            if deleted:

                # Reload after deletion
                data = load_data()

                periods = data.get(
                    "periods",
                    []
                )

                # No periods left
                if len(periods) == 0:

                    lcd.message(
                        "NO PERIODS",
                        "LEFT"
                    )

                    time.sleep(1.5)

                    return

                # Keep index valid
                if selected >= len(periods):

                    selected = len(periods) - 1

        time.sleep_ms(50)


# =====================================
# PROGRAM MENU
# =====================================

def program_menu():

    while True:

        lcd.message(
            "A=NEW B=EDIT",
            "*=EXIT"
        )

        key = keypad.get_key()

        if key is None:

            time.sleep_ms(50)
            continue

        # -----------------------------
        # NEW PROGRAM
        # -----------------------------

        if key == "A":

            program_periods()

        # -----------------------------
        # EDIT SAVED
        # -----------------------------

        elif key == "B":

            edit_periods()

        # -----------------------------
        # EXIT
        # -----------------------------

        elif key == "*":

            return

        time.sleep_ms(50)


# =====================================
# RING BUZZER
# =====================================

def ring_alarm(name):

    print("ALARM:", name)

    lcd.message(
        "!!! ALARM !!!",
        name
    )

    buzzer.on()

    # 10 seconds
    time.sleep(5)

    buzzer.off()

    lcd.message(
        "ALARM DONE",
        name
    )

    time.sleep(1)


# =====================================
# CHECK SCHEDULE
# =====================================

def check_alarms():

    data = load_data()

    count = data.get(
        "count",
        0
    )

    periods = data.get(
        "periods",
        []
    )

    if count == 0:

        return False

    dt = get_time()

    hour = dt[4]
    minute = dt[5]

    current_time = "{:02d}:{:02d}".format(
        hour,
        minute
    )

    for index in range(count):

        if index >= len(periods):

            continue

        if periods[index] == current_time:

            return index + 1

    return False


# =====================================
# START
# =====================================

print("==============================")
print(" SMART SCHOOL BELL SYSTEM")
print("==============================")

lcd.message(
    "16 + SCHOOL",
    "BELL SYSTEM"
)

time.sleep(2)


last_alarm_minute = -1
last_alarm_period = -1


# =====================================
# MAIN LOOP
# =====================================

while True:

    # ---------------------------------
    # CHECK RTC ALARMS
    # ---------------------------------

    dt = get_time()

    hour = dt[4]
    minute = dt[5]
    second = dt[6]

    current_time = "{:02d}:{:02d}".format(
        hour,
        minute
    )

    alarm_period = check_alarms()

    if alarm_period:

        if (
            alarm_period != last_alarm_period
            or minute != last_alarm_minute
        ):

            last_alarm_period = alarm_period
            last_alarm_minute = minute

            ring_alarm(
                "PERIOD " + str(alarm_period)
            )


    # ---------------------------------
    # KEYPAD
    # ---------------------------------

    key = keypad.get_key()

    if key is not None:

        # Start code entry
        if key in "0123456789":

            code = enter_code(key)

            # -------------------------
            # PROGRAM MODE
            # -------------------------

            if code == PROGRAM_CODE:

                program_menu()

            # -------------------------
            # EMERGENCY
            # -------------------------

            elif code == EMERGENCY_CODE:

                if not buzzer.value():

                    ring_alarm(
                        "EMERGENCY"
                    )

        time.sleep_ms(100)


    # ---------------------------------
    # NORMAL DISPLAY
    # -- -------------------------------

    if not buzzer.value():

        lcd.message(
            "TIME " + current_time,
            "SCHOOL BELL"
        )

    time.sleep_ms(100)