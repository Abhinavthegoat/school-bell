from machine import Pin, I2C
from ds3231 import DS3231
import time

# RTC
i2c = I2C(0, sda=Pin(0), scl=Pin(4), freq=400000)
rtc = DS3231(i2c)

# Buzzer
buzzer = Pin(16, Pin.OUT)   # Change 16 if your buzzer uses another GPIO
buzzer.value(0)