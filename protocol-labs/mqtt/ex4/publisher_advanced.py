"""MQTT ex4: advanced telemetry publisher with QoS and retained alerts."""

import json
import random
import time
from paho.mqtt import client as mqtt_client

broker = "mqtt.eclipseprojects.io"
port = 1883
telemetry_topic = "factory/line1/telemetry"
alert_topic = "factory/line1/alert"


def on_connect(client, userdata, flags, rc):
    print("Connected" if rc == 0 else f"Connection failed ({rc})")


def main():
    client = mqtt_client.Client("advanced-publisher")
    client.on_connect = on_connect
    client.will_set(alert_topic, payload="publisher-disconnected", qos=1, retain=True)
    client.connect(broker, port)
    client.loop_start()

    while True:
        temp = round(random.uniform(18.0, 42.0), 2)
        vibration = round(random.uniform(0.1, 4.0), 2)
        payload = json.dumps(
            {
                "device_id": "line1-sensor-a",
                "temperature_c": temp,
                "vibration_rms": vibration,
                "ts": time.time(),
            }
        )
        client.publish(telemetry_topic, payload=payload, qos=1)

        if temp > 35:
            client.publish(alert_topic, payload=f"high_temperature:{temp}", qos=1, retain=True)

        print(f"Published telemetry temp={temp} vibration={vibration}")
        time.sleep(2)


if __name__ == "__main__":
    main()
