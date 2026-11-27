from machine import I2C

class DS3231:

    def __init__(self, i2c):
        self.i2c = i2c
        self.addr = 0x68

    def _bcd2dec(self, b):
        return (b >> 4) * 10 + (b & 0x0F)

    def _dec2bcd(self, d):
        return ((d // 10) << 4) | (d % 10)

    def datetime(self, dt=None):

        if dt is None:

            data = self.i2c.readfrom_mem(self.addr, 0x00, 7)

            second = self._bcd2dec(data[0] & 0x7F)
            minute = self._bcd2dec(data[1])
            hour = self._bcd2dec(data[2] & 0x3F)
            weekday = self._bcd2dec(data[3])
            day = self._bcd2dec(data[4])
            month = self._bcd2dec(data[5] & 0x1F)
            year = 2000 + self._bcd2dec(data[6])

            return (
                year,
                month,
                day,
                weekday,
                hour,
                minute,
                second,
                0
            )

        year, month, day, weekday, hour, minute, second, _ = dt

        data = bytearray(7)

        data[0] = self._dec2bcd(second)
        data[1] = self._dec2bcd(minute)
        data[2] = self._dec2bcd(hour)
        data[3] = self._dec2bcd(weekday)
        data[4] = self._dec2bcd(day)
        data[5] = self._dec2bcd(month)
        data[6] = self._dec2bcd(year - 2000)

        self.i2c.writeto_mem(self.addr, 0x00, data)