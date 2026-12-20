"""CAN example 2: receiver for custom frames."""

import can


def receive_can_messages(channel):
    bus = can.interface.Bus(channel=channel, bustype="socketcan")

    while True:
        message = bus.recv()
        print(f"Message received: {message}")


if __name__ == "__main__":
    channel = "vcan0"
    receive_can_messages(channel)
