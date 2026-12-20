"""CAN ex4: decode structured telemetry frames."""

import can

bus = can.interface.Bus(channel="vcan0", bustype="socketcan")


def main():
    while True:
        msg = bus.recv()
        if msg.arbitration_id == 0x321 and len(msg.data) >= 2:
            speed_kmh = msg.data[0]
            temp_c = msg.data[1]
            print(f"Decoded speed={speed_kmh} km/h temp={temp_c} C")


if __name__ == "__main__":
    main()
