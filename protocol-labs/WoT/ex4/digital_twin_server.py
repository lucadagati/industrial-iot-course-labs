"""WoT ex4: digital-twin style API with state and telemetry history."""

from flask import Flask, jsonify, request

app = Flask(__name__)

thing = {
    "id": "motor-line1",
    "state": {"running": False, "target_speed_rpm": 900},
    "telemetry": [
        {"temperature_c": 30.4, "vibration_rms": 1.1},
        {"temperature_c": 31.0, "vibration_rms": 1.3},
    ],
}


@app.get("/thing")
def get_thing():
    return jsonify(thing)


@app.put("/thing/state")
def update_state():
    payload = request.get_json() or {}
    thing["state"].update(payload)
    return jsonify(thing["state"])


@app.get("/thing/telemetry/latest")
def latest_telemetry():
    return jsonify(thing["telemetry"][-1])


@app.post("/thing/telemetry")
def append_telemetry():
    payload = request.get_json() or {}
    thing["telemetry"].append(payload)
    return jsonify({"accepted": True, "count": len(thing["telemetry"])})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
