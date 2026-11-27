from machine import Pin, I2C
from ds3231 import DS3231

i2c = I2C(
    0,
    sda=Pin(0),
    scl=Pin(4),
    freq=100000
)

rtc = DS3231(i2c)


def get_time():
    return rtc.datetime()