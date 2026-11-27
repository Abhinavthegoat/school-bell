import time
import ujson

FILE = "periods.json"

PERIOD_NAMES = [
    "A",
    "B",
    "C",
    "D",
    "A1",
    "B1",
    "C1",
    "D1",
    "A2"
]


def load_periods():
    try:
        with open(FILE, "r") as f:
            return ujson.load(f)

    except:
        periods = {}

        for name in PERIOD_NAMES:
            periods[name] = ""

        save_periods(periods)
        return periods


def save_periods(periods):
    with open(FILE, "w") as f:
        ujson.dump(periods, f)


def get_key(keypad):
    while True:
        key = keypad.get_key()

        if key is not None:
            return key

        time.sleep_ms(30)


def enter_time(keypad, lcd, name):

    entered = ""

    lcd.message(
        name + " TIME",
        "----"
    )

    while True:

        key = get_key(keypad)

        # Number keys
        if key >= "0" and key <= "9":

            if len(entered) < 4:
                entered += key

                # Display HH:MM
                if len(entered) <= 2:
                    display = entered
                else:
                    display = entered[:2] + ":" + entered[2:]

                lcd.message(
                    name + " TIME",
                    display
                )

        # Clear
        elif key == "*":

            entered = ""

            lcd.message(
                name + " TIME",
                "----"
            )

        # Confirm
        elif key == "#":

            if len(entered) != 4:

                lcd.message(
                    "INVALID TIME",
                    "USE HHMM"
                )

                time.sleep(2)

                lcd.message(
                    name + " TIME",
                    "----"
                )

                entered = ""

            else:

                hour = int(entered[:2])
                minute = int(entered[2:])

                if hour > 23 or minute > 59:

                    lcd.message(
                        "INVALID TIME",
                        "TRY AGAIN"
                    )

                    time.sleep(2)

                    lcd.message(
                        name + " TIME",
                        "----"
                    )

                    entered = ""

                else:

                    return "{:02d}:{:02d}".format(
                        hour,
                        minute
                    )


def program_periods(keypad, lcd):

    periods = load_periods()

    for name in PERIOD_NAMES:

        value = enter_time(
            keypad,
            lcd,
            name
        )

        periods[name] = value

        save_periods(periods)

        lcd.message(
            name + " SAVED",
            value
        )

        time.sleep(1.5)

    lcd.message(
        "ALL PERIODS",
        "SAVED!"
    )

    time.sleep(2)


def show_periods(keypad, lcd):

    periods = load_periods()

    for name in PERIOD_NAMES:

        value = periods.get(name, "")

        if value == "":
            value = "NOT SET"

        lcd.message(
            name,
            value
        )

        time.sleep(2)
        