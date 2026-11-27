from machine import Pin
import time

class Relay:

    def __init__(self, pin=4):
        self.relay = Pin(pin, Pin.OUT)
        self.off()

    def on(self):
        self.relay.value(1)

    def off(self):
        self.relay.value(0)

    def ring(self, seconds=5):
        print("Bell ON")
        self.on()
        time.sleep(seconds)
        self.off()
        print("Bell OFF") 	