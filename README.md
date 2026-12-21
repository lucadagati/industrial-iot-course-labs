# Industrial IoT Course Labs

Hands-on laboratories of the **Industrial IoT** course (University of Messina), collected in one
repository. The labs go from field-level protocols (CAN bus) to IoT messaging (MQTT, CoAP, WAMP), Web of
Things APIs, low-power mesh networking (RPL on Contiki-NG, Thread on OpenThread) and an Operational
Technology (OT) scenario on ROS 2 / micro-ROS with Renode emulation.

Each lab lives in its own folder, is runnable on its own and ships with a detailed README (theory,
step-by-step instructions, expected output, troubleshooting) and, where available, a theory handout PDF.
This top-level file orients you across the labs.

## Contents

- [Labs at a glance](#labs-at-a-glance)
- [Suggested order](#suggested-order)
- [Getting started](#getting-started)
- [Lab 1 — Industrial IoT protocols (`protocol-labs/`)](#lab-1--industrial-iot-protocols-protocol-labs)
- [Lab 2 — RPL routing with Contiki-NG (`rpl-lab/`)](#lab-2--rpl-routing-with-contiki-ng-rpl-lab)
- [Lab 3 — Thread networking with OpenThread (`thread-lab/`)](#lab-3--thread-networking-with-openthread-thread-lab)
- [Lab 4 — OT network on ROS 2 / micro-ROS with Renode (`microros-renode/`)](#lab-4--ot-network-on-ros-2--micro-ros-with-renode-microros-renode)
- [Archive](#archive)
- [Repository structure](#repository-structure)
- [Student projects](#student-projects)
- [History](#history)
- [Licensing](#licensing)
- [Contact](#contact)

## Labs at a glance

| Folder | Topic | Main tools | Runs on |
|---|---|---|---|
| [`protocol-labs/`](protocol-labs/) | CAN bus, MQTT, CoAP, WAMP, Web of Things | Python, paho-mqtt, aiocoap, autobahn, Flask, python-can; Crossbar (Docker) | any OS with Python; CAN labs need Linux SocketCAN |
| [`rpl-lab/`](rpl-lab/) | RPL routing in low-power and lossy networks | Contiki-NG (vendored), Renode, Python log parsers | Docker (container demo) or local Renode + ARM GCC |
| [`thread-lab/`](thread-lab/) | Thread mesh networking, commissioning, IPv6 | OpenThread simulation in Docker, `expect` | macOS or Linux with Docker |
| [`microros-renode/`](microros-renode/) | OT sensor/actuator scenario over ROS 2 / DDS | ROS 2 Humble, micro-ROS tools, Renode (Docker image) | Docker (≈8 GB image) |

## Suggested order

1. **`protocol-labs/`** — follows the field-to-web sequence **CAN → MQTT → CoAP → WAMP → WoT**.
2. **`rpl-lab/`** — routing in constrained IEEE 802.15.4 networks (DODAG, rank, reliability metrics).
3. **`thread-lab/`** — a complete IPv6 mesh stack with secure commissioning.
4. **`microros-renode/`** — ROS 2 / DDS in an OT scenario and MCU emulation with Renode.

## Getting started

```bash
git clone https://github.com/lucadagati/industrial-iot-course-labs.git
cd industrial-iot-course-labs/<lab-folder>
# then follow <lab-folder>/README.md
```

General prerequisites (details and versions in each lab README): Python 3 (3.8+ for `protocol-labs/`,
3.9+ for `rpl-lab/`), Docker, Git; [Renode](https://renode.io) and an ARM GCC toolchain only for local
RPL experiments; `expect` for the Thread lab.

## Lab 1 — Industrial IoT protocols (`protocol-labs/`)

**Objectives.** Run and inspect small client/server programs for the main industrial IoT protocols, observe
message structure on the wire and extend the exercises.

| Protocol | Exercises | Infrastructure |
|---|---|---|
| CAN bus | ex1 fixed frame loop, ex2 interactive payload, ex3 command + dashboard, ex4 structured frame decoding | SocketCAN `vcan0` (Linux, root) |
| MQTT | ex1 basic telemetry, ex2 message inspection, ex3 JSON and binary payloads, ex4 QoS 1, retained alert, last will | public broker `mqtt.eclipseprojects.io` (or a local broker) |
| CoAP | ex1 POST payload inspection, ex2 GET and header analysis, ex4 multi-resource plant endpoint + Observe, ex5 Observe temperature stream | none (server included) |
| WAMP | ex1 pub/sub, ex2 RPC calculator, ex3 time stream, ex4 heartbeat + control RPC | Crossbar router on `ws://localhost:8880/ws`, realm `realm1` |
| WoT | ex1 smart bulb, ex2 weather, ex3 smart home, ex4 digital twin | none (Flask server included) |

**Prerequisites.** Python 3.8+ and `pip install -r requirements.txt` (`paho-mqtt<2`, `python-can<5`,
`aiocoap`, `autobahn[asyncio]`, `flask`, `flask-restful`, `PyQt5`, `getch`); Docker for the Crossbar
router; Linux with the `vcan` module for CAN.

**How to run.**

```bash
cd protocol-labs
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python run_lab.py list                        # available exercises
python run_lab.py show mqtt ex1               # folder and roles
python run_lab.py run  mqtt ex1 subscriber    # one role per terminal
python run_lab.py run  mqtt ex1 publisher
python run_lab.py demo mqtt ex1 --seconds 25  # all roles for N seconds
```

Per-protocol guides with theory, expected output and discussion prompts: `canbus/`, `mqtt/`, `coap/`,
`WAMP/`, `WoT/` (each with its own `README.md`).

## Lab 2 — RPL routing with Contiki-NG (`rpl-lab/`)

**Objectives.** Explain the problem RPL solves in low-power and lossy networks, describe RPL roles and DODAG
formation, run a multi-node RPL scenario (one root/UDP server, two clients) in Renode, compute reliability
metrics (PDR, miss rate) from logs and reason about the effect of radio range on routing.

**Prerequisites.** Python 3.9+ and Git, plus either Docker (container demo) or a local Renode with GNU make
and `arm-none-eabi-gcc` (experiments on the `cc2538dk` platform). Contiki-NG is vendored in `contiki-ng/`.

**How to run** (from `rpl-lab/`):

```bash
./run_renode_container_demo.sh                       # 30 s Renode demo in Docker, log in demo-runs/
python3 rpl_story_demo.py --log demo-runs/container-demo.log   # protocol narrative from the log

python3 run_rpl_lab_interactive.py --contiki-path "$PWD/contiki-ng" --mode baseline --run-seconds 90
python3 parse_rpl_udp_logs.py --combined "$PWD/rpl_lab_runs/baseline_range11.log"

python3 run_rpl_lab_interactive.py --contiki-path "$PWD/contiki-ng" --mode range --ranges 5,8,11,14 --run-seconds 90
```

Theory handout: `lab - RPL.pdf`.

## Lab 3 — Thread networking with OpenThread (`thread-lab/`)

**Objectives.** Explain Thread and its roles (leader, router, child, Commissioner, Joiner), build a 2-node
Thread network, perform commissioning, manage nodes with `ot-daemon`/`ot-ctl` and verify IPv6 connectivity.

**Exercises.** (1) build and validate a 2-node network; (2) commissioning (Commissioner + Joiner);
(3) `ot-daemon` + `ot-ctl` (RCP-style workflow).

**Prerequisites.** macOS or Linux, Docker running, `expect` (macOS: `brew install expect`).

**How to run** (from `thread-lab/`):

```bash
chmod +x run_thread_lab.sh thread_lab_autorun.exp
./run_thread_lab.sh
# optional: CONTAINER_NAME=my_thread_lab IMAGE_NAME=openthread/environment:latest ./run_thread_lab.sh
```

The runner checks Docker, pulls `openthread/environment:latest`, recreates the lab container and executes
all exercises with checkpoints. Theory handout: `lab - OpenThread.pdf`.

## Lab 4 — OT network on ROS 2 / micro-ROS with Renode (`microros-renode/`)

**Objectives.** Build a small OT scenario: a sensor node publishes temperature and pressure over ROS 2 / DDS
at 1 Hz, an actuator node compares them with thresholds (`TEMP_THRESH`, `PRESS_THRESH`) and publishes an
on/off status; explore Renode emulation of two STM32F4 Discovery boards.

**Prerequisites.** Docker with compose (the image bundles Ubuntu 22.04, ROS 2 Humble, micro-ROS setup tools
and Renode), or a ROS 2 Humble host.

**How to run** (from `microros-renode/`):

```bash
docker build -t microros-renode .
docker compose up -d
docker compose exec microros-renode bash
# inside the container
cd /workspace
./scripts/build_firmware.sh
source firmware_ws/install/setup.bash
ros2 run sensor_node sensor_node &
ros2 run actuator_node actuator_node &
ros2 topic echo /actuator/status
./scripts/run_headless_simulation.sh       # Renode scaffold (two boards, no firmware loaded)
```

Note: the nodes run as ROS 2 programs on the host/container; they are not MCU firmware and are not loaded
into the Renode boards (see the lab README for what is scaffolding).

## Archive

[`archive/onedrive-lab-iot-2023-2026/`](archive/onedrive-lab-iot-2023-2026/) keeps, as-is, earlier and
local-only versions of the protocol exercises from the course's former shared folder: a pygame CAN bus
didactic game, CAN and CoAP exercise variants, the 2023 edition of the MQTT/WAMP/WoT exercises and a CoAP
client test script used with the microcoap server. The maintained versions are in `protocol-labs/`.

## Repository structure

```
industrial-iot-course-labs/
├── protocol-labs/          # Lab 1: CAN bus, MQTT, CoAP, WAMP, WoT
│   ├── run_lab.py          #   launcher: list / show / run / demo
│   ├── requirements.txt
│   ├── canbus/ mqtt/ coap/ WAMP/ WoT/   # exercises + per-protocol guides
│   └── scripts/            #   install-docker.sh (Ubuntu)
├── rpl-lab/                # Lab 2: RPL with Contiki-NG + Renode
│   ├── contiki-ng/         #   vendored Contiki-NG tree
│   ├── run_rpl_lab_interactive.py, parse_rpl_udp_logs.py, rpl_story_demo.py
│   ├── run_renode_container_demo.sh, rpl-container-demo.resc
│   └── lab - RPL.pdf       #   theory handout
├── thread-lab/             # Lab 3: OpenThread
│   ├── run_thread_lab.sh, thread_lab_autorun.exp
│   └── lab - OpenThread.pdf
├── microros-renode/        # Lab 4: ROS 2 / micro-ROS OT scenario + Renode
│   ├── Dockerfile, docker-compose.yml
│   ├── firmware/           #   sensor_node, actuator_node (ROS 2 packages)
│   ├── renode/             #   ot_network.robot
│   └── scripts/, test_*.sh, deploy_and_test.sh
└── archive/                # earlier / local-only versions of the protocol exercises
```

## Student projects

Projects developed by students in connection with the course (external repositories):

| Repository | Description |
|---|---|
| [Immaioz/IIoT](https://github.com/Immaioz/IIoT) | Industrial IoT course project |
| [Frankesko/IoT_project](https://github.com/Frankesko/IoT_project) | IoT course project |
| [Francesco-Mon/industrialIoT](https://github.com/Francesco-Mon/industrialIoT) | Industrial IoT course project |
| [antoniodev0/Device-Enrollment-Operator-for-Kubernetes](https://github.com/antoniodev0/Device-Enrollment-Operator-for-Kubernetes) | Kubernetes operator for device enrollment |

## History

This repository replaces four separate repositories, now archived, which point here:
[`industrial-iot-protocol-labs`](https://github.com/lucadagati/industrial-iot-protocol-labs) →
`protocol-labs/`, [`contiki-rpl-lab`](https://github.com/lucadagati/contiki-rpl-lab) → `rpl-lab/`,
[`openthread-thread-lab-autorun`](https://github.com/lucadagati/openthread-thread-lab-autorun) →
`thread-lab/`, [`ot-network-microros-renode`](https://github.com/lucadagati/ot-network-microros-renode) →
`microros-renode/`. Their individual commit histories remain available there.

## Licensing

There is no repository-wide license file. `microros-renode/` is released under the MIT license
(`microros-renode/LICENSE`); the vendored Contiki-NG tree keeps its own license
(`rpl-lab/contiki-ng/LICENSE.md`). For the other material, where no license file is present, all rights
are reserved by the author.

## Contact

Luca D'Agati — University of Messina
