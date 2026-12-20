import json
import time


def encode_json_message(temperature):
    """Encode a telemetry sample as JSON bytes."""
    message = {
        "temperature": temperature,
        "timestamp": time.time(),
    }
    return json.dumps(message).encode("utf-8")


def decode_json_message(encoded_message):
    """Decode JSON bytes into a Python dictionary."""
    return json.loads(encoded_message.decode("utf-8"))
