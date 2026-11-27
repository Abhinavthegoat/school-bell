import time

class Scheduler:

    def __init__(self, rtc, relay, storage):
        self.rtc = rtc
        self.relay = relay
        self.storage = storage
        self.last_ring = None

    def check(self):

        # Holiday mode
        if self.storage.holiday_mode():
            return

        now = self.rtc.get_time()

        # DS3231 datetime format:
        # (year, month, day, weekday, hour, minute, second, subseconds)

        weekday = now[3]
        hour = now[4]
        minute = now[5]

        bells = self.storage.get_bells()

        for bell in bells:

            if bell["day"] != weekday:
                continue

            if bell["hour"] == hour and bell["minute"] == minute:

                key = (weekday, hour, minute)

                # Prevent ringing multiple times in the same minute
                if self.last_ring != key:

                    print("Bell Ringing...")

                    self.relay.ring(
                        self.storage.bell_duration()
                    )

                    self.last_ring = key

    def run(self):

        while True:

            self.check()

            time.sleep(1)