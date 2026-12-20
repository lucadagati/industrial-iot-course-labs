"""CAN ex4: send structured telemetry (speed + temperature)."""

import can
import random
import time

bus = can.interface.Bus(channel="vcan0", bustype="socketcan")


def main():
    while True:
        speed_kmh = random.randint(0, 170)
        temp_c = random.randint(20, 120)
        frame = can.Message(arbitration_id=0x321, data=[speed_kmh, temp_c], is_extended_id=False)
        bus.send(frame)
        print(f"Sent frame speed={speed_kmh} temp={temp_c}")
        time.sleep(0.5)


if __name__ == "__main__":
    main()
