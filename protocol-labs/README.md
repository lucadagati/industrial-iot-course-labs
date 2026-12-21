# Industrial IoT Protocol Labs for Students

Hands-on laboratory exercises for the main protocols used in industrial IoT: **CAN bus, MQTT, CoAP, WAMP and Web of Things (WoT)**. Each protocol has four or five small, runnable client/server exercises, a single launcher (`run_lab.py`) and a per-protocol guide with theory, expected output and extension tasks.

## Table of contents

1. [What it is and why it exists](#1-what-it-is-and-why-it-exists)
2. [Architecture](#2-architecture)
3. [Requirements](#3-requirements)
4. [Installation](#4-installation)
5. [Configuration](#5-configuration)
6. [Usage and expected output](#6-usage-and-expected-output)
7. [Repository layout](#7-repository-layout)
8. [Testing and verification](#8-testing-and-verification)
9. [Troubleshooting](#9-troubleshooting)
10. [Known limitations and security notes](#10-known-limitations-and-security-notes)
11. [Extending the labs](#11-extending-the-labs)
12. [Learning outcomes and student checklist](#12-learning-outcomes-and-student-checklist)

## 1. What it is and why it exists

The labs are distributed to students and designed to be practical, reproducible, automated and explainable from theory to implementation. The suggested course sequence moves from the field level up to the web level:

```mermaid
flowchart LR
    A[CAN Bus - Field Frames] --> B[MQTT - Telemetry Distribution]
    B --> C[CoAP - Constrained REST]
    C --> D[WAMP - Events and RPC]
    D --> E[WoT - Digital Twin APIs]
```

## 2. Architecture

Every exercise is a pair (or a single) of Python scripts that talk through some infrastructure. `run_lab.py` only knows a table `LABS[protocol][exercise]` with the working directory, the script of each role and the roles to start for a demo; it launches scripts with `python -u` in their folder.

| Protocol | Infrastructure needed | Endpoint used by the code |
|---|---|---|
| MQTT | an MQTT broker | `mqtt.eclipseprojects.io:1883` (public broker, hard-coded in each script) |
| CoAP | none (the server is part of the exercise) | `coap://127.0.0.1:5683` (ex1 client uses `coap://localhost`) |
| WAMP | a WAMP router (Crossbar) | `ws://localhost:8880/ws`, realm `realm1` |
| WoT | none (Flask server is part of the exercise) | `http://127.0.0.1:5000` |
| CAN | a SocketCAN interface | `vcan0` (virtual CAN) |

## 3. Requirements

| Item | Version / note |
|---|---|
| Python | 3.8+ (3.10 used for verification) |
| `paho-mqtt` | **below 2.0** (1.6.1 verified). The scripts use the 1.x client API; with 2.x `Client("name")` raises `TypeError: Unsupported callback API version` |
| `python-can` | **below 5.0** (4.6.1 verified): the scripts pass `bustype=`, removed in 5.0 (deprecated warning in 4.x) |
| `aiocoap` | 0.4.17 verified |
| `autobahn[asyncio]` | 24.4.2 verified |
| `flask`, `flask-restful` | Flask 3.1.3, Flask-RESTful 0.3.10 verified |
| `PyQt5`, `getch` | only for CAN ex3 (dashboard and key input); PyQt5 needs a display |
| Docker | only to run the Crossbar router for the WAMP labs |
| Linux with SocketCAN (`vcan` kernel module, `iproute2`) | only for the CAN labs; needs root to create `vcan0` |
| Internet access | MQTT labs use a public broker |

## 4. Installation

```bash
git clone https://github.com/lucadagati/industrial-iot-course-labs.git
cd industrial-iot-course-labs/protocol-labs
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python run_lab.py list
```

`run_lab.py list` prints the available exercises:

```
mqtt
  - ex1
  - ex2
  - ex3
  - ex4
coap
  - ex1
  - ex2
  - ex4
  - ex5
wamp
  - ex1
  - ex2
  - ex3
  - ex4
wot
  - ex1
  ...
canbus
  - ex1
  ...
```

Protocol-specific infrastructure:

**WAMP router (Crossbar)**. The labs expect a router on port 8880 with realm `realm1` and an anonymous role that may publish, subscribe, call and register (this is `WAMP/ex1/crossbar/confs/config.json`). Using Docker:

```bash
docker run -d --name crossbar -p 8880:8880 \
  -v "$PWD/WAMP/ex1/crossbar/confs/config.json:/node/.crossbar/config.json:ro" \
  crossbario/crossbar:cpy3-20.2.1
```

(`WAMP/ex1/crossbar/{Dockerfile,build.sh,run.sh}` build and start an equivalent container; note that `run.sh` creates it with `--network=host`, a volume for certificates under `/etc/ssl/iotronic/client_iotronic/` and port 8181, which is the Stack4Things setup rather than a minimal lab setup.) `scripts/install-docker.sh` installs Docker on Ubuntu (run as root; it uses the deprecated `apt-key` mechanism).

**Virtual CAN interface** (Linux, root):

```bash
sudo modprobe vcan
sudo ip link add dev vcan0 type vcan
sudo ip link set up vcan0
```

**Local MQTT broker (optional)**: to work offline, run a broker such as Mosquitto and replace the `broker = "mqtt.eclipseprojects.io"` line in the scripts of `mqtt/ex*` (see section 5).

## 5. Configuration

There are no configuration files. Parameters are constants at the top of each script:

| Setting | Where | Default | Change it to |
|---|---|---|---|
| MQTT broker host and port | `broker`, `port` in `mqtt/ex*/*.py` | `mqtt.eclipseprojects.io`, `1883` | your broker (all ten MQTT scripts) |
| MQTT topics | `topic` (ex1-3), `telemetry_topic`/`alert_topic` (ex4) | `demo/temperature`; `factory/line1/telemetry`, `factory/line1/alert` | any topic; keep publisher and subscriber in sync |
| MQTT publish interval | `time.sleep(...)` in publishers | 5 s (ex1-3), 2 s (ex4) | |
| MQTT ex4 alert threshold | `if temp > 35` | 35 | |
| CoAP address | `bind=("127.0.0.1", 5683)` and client URIs | loopback, 5683 | e.g. `0.0.0.0` to serve other hosts |
| WAMP router URL and realm | `ApplicationRunner(url=..., realm=...)` | `ws://localhost:8880/ws`, `realm1` | your router |
| WoT port | `app.run(...)` in `WoT/ex*/` | 5000 (ex2, ex3, ex4 bind `0.0.0.0`; ex1 binds loopback) | another port if 5000 is taken |
| CAN channel | `channel="vcan0"` | `vcan0` (ex2 sender asks for it interactively) | a real interface such as `can0` |
| CAN arbitration IDs | ex1-3 `0x123`, ex4 `0x321` | | |

Launcher options: `python run_lab.py demo <protocol> <exercise> --seconds N` (default 20 s).

## 6. Usage and expected output

```bash
python run_lab.py show mqtt ex1              # folder and roles
python run_lab.py run  mqtt ex1 subscriber   # one role in this terminal
python run_lab.py run  mqtt ex1 publisher    # second terminal
python run_lab.py demo mqtt ex1 --seconds 25 # all roles of the demo for N seconds
```

`show` output:

```
Protocol: mqtt
Exercise: ex1
Folder: /path/to/industrial-iot-protocol-labs/mqtt/ex1
Roles:
  - publisher: python publisher.py
  - subscriber: python subscriber.py
```

Unknown labs or roles stop with an error message such as `Unknown lab: protocol=..., exercise=...`.

Exercises and observed output (captured while running the labs, against a local broker and router):

| Lab | What it shows | Observed output (excerpt) |
|---|---|---|
| `mqtt ex1` | basic telemetry | `Connected to MQTT broker`, `Published: 20.23 C`, `Received: Temperature: 20.23 C` |
| `mqtt ex2` | message structure | blocks `MQTT Message: Topic: demo/temperature, QoS: 0, Payload: Temperature: 20.65 C` |
| `mqtt ex3` | JSON and binary payload | payload `{"temperature": 21.68, "timestamp": ...}` plus a bit-level dump |
| `mqtt ex4` | QoS 1, retained alert, last will | `Telemetry \| device=line1-sensor-a temp=21.31 vib=0.14`; `ALERT \| publisher-disconnected (retained=1)` after a publisher is killed |
| `coap ex1` | POST payload inspection (interactive client) | server logs bytes, string, hex and binary of each message; digits are sent as one byte (`42` becomes `b'*'`) |
| `coap ex2` | GET and header analysis | `CoAP Header: Version: 1, Type: CON, ... Code: GET`; `Response code: 2.05 Content`, `Payload: Hello, CoAP!` |
| `coap ex4` | status + Observe | `Line status: {"line":"line1","status":"running"}`, then `Temperature update: {"temperature_c":25.13}` about every 2 s |
| `coap ex5` | Observe stream | `Initial temperature: Temperature: 20.26 C`, then `Updated temperature: ...` |
| `wamp ex1` | pub/sub | `Published: Temperature: 23.85 C` / `Received: Temperature: 23.85 C` |
| `wamp ex2` | RPC | `Adding: 10 + 5 = 15` ... `Dividing: 10 / 5 = 2.0` |
| `wamp ex3` | time stream | `Published: Time: 2026-11-07 13:47:07` / `Received: Time: ...` each second |
| `wamp ex4` | events + RPC | `Health: {'status': 'ok', 'temperature_c': 31.2}`, `Control result: {'accepted': True, 'target_speed': 130}`, `Heartbeat: {'status': 'ok', 'target_speed': 120}` |
| `wot ex1`..`ex4` | REST APIs | see the curl examples below |
| `canbus ex1`..`ex4` | CAN frames | see the guide; **not verified here** |

WoT examples (default port 5000, responses as observed):

```bash
python run_lab.py run wot ex1 server
curl http://127.0.0.1:5000/bulb                      # {"brightness":100,"status":"off"}
curl -X PUT http://127.0.0.1:5000/bulb -H "Content-Type: application/json" \
     -d '{"status":"on","brightness":65}'            # {"brightness":65,"status":"on"}

python run_lab.py run wot ex2 server
curl http://127.0.0.1:5000/weather                   # {"humidity":40.0,"temperature":23.5}

python run_lab.py run wot ex3 server
curl http://127.0.0.1:5000/devices/thermostat        # {"temperature": 22, "mode": "cool"}
curl http://127.0.0.1:5000/devices/foo               # {"error": "Device not found"}  (HTTP 404)

python run_lab.py run wot ex4 server
curl http://127.0.0.1:5000/thing
# {"id":"motor-line1","state":{"running":false,"target_speed_rpm":900},"telemetry":[...]}
curl -X PUT http://127.0.0.1:5000/thing/state -H "Content-Type: application/json" \
     -d '{"running":true,"target_speed_rpm":1200}'
curl http://127.0.0.1:5000/thing/telemetry/latest    # {"temperature_c":31.0,"vibration_rms":1.3}
```

CAN structured example (`canbus ex4`): the sender emits frame ID `0x321` with data `[speed_kmh, temp_c]` every 0.5 s (`Sent frame speed=.. temp=..`); the receiver prints `Decoded speed=.. km/h temp=.. C`. `ex1` sends ID `0x123` with eight fixed bytes; `ex2` sends your text as UTF-8 and truncates to 8 bytes; `ex3` uses a PyQt5 dashboard.

Per-protocol guides with theory, diagrams and extension ideas: `mqtt/README.md`, `coap/README.md`, `WAMP/README.md`, `WoT/README.md`, `canbus/README.md`.

## 7. Repository layout

```text
industrial-iot-protocol-labs/
|- README.md                 this guide
|- requirements.txt          Python dependencies (paho-mqtt<2, python-can<5, ...)
|- run_lab.py                launcher: list / show / run / demo
|- scripts/install-docker.sh Docker installer for Ubuntu (root)
|- mqtt/   ex1 basic, ex2 message inspection (mqtt_utils.py), ex3 JSON+binary (json_utils.py, binary_utils.py),
|          ex4 advanced (QoS 1, retained alert, last will)
|- coap/   ex1 POST inspection, ex2 GET + header analysis (coap_utils.py), ex4 multi-resource + Observe,
|          ex5 Observe temperature (there is no ex3)
|- WAMP/   ex1 pub/sub (+ crossbar/ Dockerfile, build.sh, run.sh, confs/config.json), ex2 RPC calculator,
|          ex3 time stream, ex4 heartbeat + RPC
|- WoT/    ex1 smart bulb, ex2 weather, ex3 smart home, ex4 digital twin (ex1 and ex3 have script.sh curl demos)
`- canbus/ ex1 fixed frame, ex2 interactive payload, ex3 command + PyQt dashboard, ex4 structured frame
```

## 8. Testing and verification

There is no automated test suite; the "test" is running each exercise and comparing with the expected output in the guides. Verified in this environment, in a virtual environment outside the repository (Python 3.10):

- `python3 -I -m py_compile` on every Python file passes; `python run_lab.py list` and `show` print as above.
- MQTT ex1-ex4: run through `run_lab.py demo` against a local Mosquitto container (the public broker address in the scripts was swapped for the container address in a scratch copy).
- CoAP ex1 (fed with piped input), ex2, ex4, ex5: run on loopback.
- WAMP ex1-ex4: run against a Crossbar container started with the repository's `config.json`.
- WoT ex1-ex4: run and queried with curl (port 5000 was busy on the host, so a scratch copy used another port).

**Not verified in this environment:** all CAN labs (no `vcan` interface can be created here; the code was only checked to import and to accept `bustype` with python-can 4.6.1), the PyQt5 dashboard, the public MQTT broker, `scripts/install-docker.sh`, `WAMP/ex1/crossbar/{build.sh,run.sh}`, and the `smartmeio/s4t_iotronic_crossbar` image build.

Bugs found and fixed while verifying:

- `requirements.txt` did not pin `paho-mqtt`; with paho-mqtt 2.x every MQTT script fails at `Client("...")`. It now says `paho-mqtt<2` (and `python-can<5` for the removed `bustype` argument).
- `run_lab.py demo` lost the output of child processes when it was not attached to a terminal (block-buffered stdout killed on exit); children are now started with `python -u`.

## 9. Troubleshooting

| Symptom | Cause / fix |
|---|---|
| `TypeError: Unsupported callback API version` | paho-mqtt 2.x installed: `pip install "paho-mqtt<2"`. |
| MQTT scripts hang or fail to connect | No internet or the public broker is down: use a local broker and edit `broker`. |
| MQTT subscriber shows an old `ALERT` on start | Retained message from a previous run (ex4); this is the intended retained/last-will behaviour. Clear it by publishing an empty retained payload to `factory/line1/alert`. |
| WAMP clients: `ConnectionRefusedError` or endless retries | Router not running on 8880, or the realm is not `realm1`. |
| `OSError: [Errno 19] No such device` or `Cannot find device "vcan0"` | The `vcan` module or interface is missing: see section 4. |
| `Address already in use` for WoT | Something else uses port 5000 (e.g. AirPlay on macOS): change the port in the script. |
| CoAP `OSError: [Errno 98] Address already in use` | Another CoAP server (a previous exercise) still runs on UDP 5683. |
| `ModuleNotFoundError: No module named 'getch'` / `PyQt5` | `pip install -r requirements.txt`; PyQt5 also needs a display (`xcb`). |
| Demo shows no output | Start roles manually with `run`; each role in its own terminal. |
| `Unknown lab: protocol=coap, exercise=ex3` | CoAP has no ex3; see `run_lab.py list`. |

## 10. Known limitations and security notes

- The labs are teaching examples: no authentication, no TLS, no input validation, endless loops terminated with Ctrl+C.
- The public MQTT broker is open to everyone: do not publish anything sensitive and expect other people's messages if topics collide.
- The Crossbar configuration grants every anonymous client full publish/subscribe/call/register rights on every URI; use it only on a closed lab network.
- WoT ex2-ex4 listen on `0.0.0.0` with Flask's development server and no authentication; run them on trusted networks only. State is kept in memory and lost at exit.
- `coap ex1` client reads from stdin and cannot be used non-interactively without piping input.
- MQTT scripts connect with fixed client ids (`publisher`, `subscriber`, ...): two instances with the same id on the same broker disconnect each other.
- The CAN labs need SocketCAN and root rights to create `vcan0`; macOS and Windows are not supported without changes.
- `run_lab.py demo` starts roles one second apart and stops them after the time budget; it does not check that a router or broker is available.

## 11. Extending the labs

1. Add the scripts in a new `<protocol>/exN/` folder.
2. Register them in `LABS` in `run_lab.py`: `{"cwd": ROOT / "proto" / "exN", "roles": {"server": "server.py", "client": "client.py"}, "demo_roles": ["server", "client"]}` (start servers and subscribers first in `demo_roles`).
3. Document the exercise in the protocol guide with "Run", "Expected output" and "Practical extension" sections.
4. To support another protocol, add a top-level key in `LABS` and a guide folder.
5. To make the broker configurable, replace the hard-coded `broker` string with `os.environ.get("MQTT_BROKER", "mqtt.eclipseprojects.io")` in the MQTT scripts.

## 12. Learning outcomes and student checklist

After completing the labs a student should be able to justify protocol selection for an industrial use case; run and verify publisher/subscriber and client/server flows; inspect payloads and protocol metadata; and explain trade-offs in reliability, latency, overhead and complexity.

For each exercise record: exact commands, startup order, expected versus observed output, one controlled variation (payload, timing, topic), and one failure case with recovery.

- [ ] Environment prepared (`venv`, dependencies)
- [ ] Exercise launched with `run_lab.py`
- [ ] Expected output observed
- [ ] At least one practical modification tested
- [ ] One protocol-specific trade-off explained
- [ ] Notes reproducible by another student in under 10 minutes
