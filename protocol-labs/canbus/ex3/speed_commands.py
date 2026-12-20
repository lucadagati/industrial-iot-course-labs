"""CAN example 3: speed command generator."""

import can
import time
import random
import getch

bus = can.interface.Bus(channel="vcan0", bustype="socketcan")

speed = 0
while True:
    char = getch.getch()
    if char == "a":
        speed += 1
    elif char == "z":
        speed -= 1
    elif char not in ["a", "z"]:
        speed += random.randint(-5, 5)

    if speed > 170:
        speed = 170
    elif speed < 0:
        speed = 0
    message = can.Message(arbitration_id=0x123, data=[speed])
    bus.send(message)
    time.sleep(0.01)
