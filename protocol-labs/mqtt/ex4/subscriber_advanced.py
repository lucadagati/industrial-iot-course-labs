"""MQTT ex4: advanced subscriber for telemetry and alert channels."""

import json
from paho.mqtt import client as mqtt_client

broker = "mqtt.eclipseprojects.io"
port = 1883
topics = [("factory/line1/telemetry", 1), ("factory/line1/alert", 1)]


def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Connected")
        client.subscribe(topics)
    else:
        print(f"Connection failed ({rc})")


def on_message(client, userdata, msg):
    if msg.topic.endswith("/telemetry"):
        data = json.loads(msg.payload.decode())
        print(f"Telemetry | device={data['device_id']} temp={data['temperature_c']} vib={data['vibration_rms']}")
    else:
        print(f"ALERT | {msg.payload.decode()} (retained={msg.retain})")


def main():
    client = mqtt_client.Client("advanced-subscriber")
    client.on_connect = on_connect
    client.on_message = on_message
    client.connect(broker, port)
    client.loop_forever()


if __name__ == "__main__":
    main()
