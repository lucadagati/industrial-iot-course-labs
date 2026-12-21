# OT Network on micro-ROS / ROS 2 with Renode

A small Operational Technology (OT) scenario: a **sensor node** publishes temperature and pressure over ROS 2 / DDS, and an **actuator node** subscribes, compares against thresholds and publishes an on/off status. A Docker image bundles ROS 2 Humble, micro-ROS setup tools and Renode, and a Renode script creates two emulated STM32F4 Discovery boards.

> **Read this first (what actually works).** The two C programs in `firmware/` use the plain `rcl` API and build/run as **ROS 2 programs on a Linux host**. They are *not* cross-compiled MCU firmware, so they are **not** loaded into the Renode boards: the Renode script only creates the two boards and opens their UART analyzers. The micro-ROS agent script is provided for the case where real micro-ROS firmware is added later. See [Limitations](#limitations).

## Architecture

```
 sensor_node (ROS 2, host) --/sensor/temperature (Float32, C)--+
                           --/sensor/pressure    (Float32, kPa)-+--> DDS (Fast DDS) --> actuator_node (ROS 2, host)
                                                                                         --/actuator/status (Float32: 1.0 active / 0.0 inactive)

 Renode (scaffold): 2 x STM32F4 Discovery, USART2 analyzers, no firmware loaded
 micro-ROS agent (scripts/start_microros_agent.sh): serial transport on a UART device/pipe -> DDS (for future MCU firmware)
```

Behaviour:

| Node | Behaviour |
|---|---|
| `sensor_node` | 1 Hz; temperature = 25.0 +/- 2.0 C, pressure = 101.3 +/- 5.0 kPa from a deterministic LCG (fixed seed 12345) |
| `actuator_node` | active if temperature > `TEMP_THRESH` (default 26.0) **or** pressure > `PRESS_THRESH` (default 105.0); status is published only on state change |

## Requirements

| Item | Version | Needed for |
|---|---|---|
| Docker (+ compose) | any recent; ~8 GB disk | Docker workflow |
| Ubuntu base image | 22.04 (in `Dockerfile`) | - |
| ROS 2 | Humble | building and running the nodes |
| colcon, rosdep, vcstool | via pip (in `Dockerfile`) | build |
| Renode | `renode-latest` portable tarball (unpinned in `Dockerfile`) | Renode scaffold |
| gcc | any C11 | optional syntax check |

## Installation

```bash
git clone https://github.com/lucadagati/industrial-iot-course-labs.git
cd industrial-iot-course-labs/microros-renode
docker build -t microros-renode .          # 10-15 min, downloads ROS 2 Humble desktop and Renode
docker compose up -d                        # or: docker-compose up -d
docker compose exec microros-renode bash    # shell inside the container, /workspace = repo
```

The compose file uses `network_mode: host` (needed for DDS discovery) and mounts `/tmp` for UART pipes. Without Docker, install ROS 2 Humble and colcon on Ubuntu 22.04 yourself.

## Configuration

| Name | Where | Default | Meaning |
|---|---|---|---|
| `TEMP_THRESH` | env of `actuator_node` | `26.0` | temperature threshold (C) |
| `PRESS_THRESH` | env of `actuator_node` | `105.0` | pressure threshold (kPa) |
| `$1` UART device | `start_microros_agent.sh` | `/tmp/sensor_node_uart` | serial device for the agent |
| `$2` node name | `start_microros_agent.sh` | `sensor` | label only |

The defaults are chosen so that both thresholds are actually crossed by the sensor ranges (max temperature about 27 C, max pressure about 106.3 kPa).

## Usage

Inside the container (or any ROS 2 Humble host):

```bash
cd /workspace
./scripts/build_firmware.sh            # colcon build of sensor_node and actuator_node into firmware_ws/
source firmware_ws/install/setup.bash
ros2 run sensor_node sensor_node &
ros2 run actuator_node actuator_node &
ros2 topic echo /actuator/status
```

Expected output (from the code's printf calls; not executed in this environment):

```
Sensor Node started
Sensor: temp=25.71 C, press=99.84 kPa
Actuator: temp=25.71 C
Actuator: press=99.84 kPa
ACTUATOR ACTIVATED          # when a value exceeds its threshold
```

Renode scaffold:

```bash
./scripts/run_headless_simulation.sh     # renode --console --disable-xwt -e "s @renode/ot_network.robot"
```

micro-ROS agent for a serial device (requires micro-ROS firmware, not included):

```bash
./scripts/start_microros_agent.sh /dev/ttyACM0 sensor
```

## Repository layout

```
Dockerfile, docker-compose.yml     environment (ROS 2 Humble, micro-ROS setup, Renode, tmux)
firmware/{sensor_node,actuator_node}/   ROS 2 (ament_cmake) packages: src/*.c, CMakeLists.txt, package.xml
renode/ot_network.robot            Renode script (two STM32F4 Discovery machines, no firmware)
scripts/                           build_firmware.sh, run_headless_simulation.sh, run_simulation.sh,
                                   setup_microros.sh (placeholder), start_microros_agent.sh
test_internal.sh                   static checks (grep-based, no Docker)
deploy_and_test.sh, test_full_system.sh   Docker-based environment checks
```

## Testing

- `./test_internal.sh`: static structure checks only (verified to run; it does not compile or run anything).
- `./test_full_system.sh` / `./deploy_and_test.sh`: start a container from the built image and check that Renode, ROS 2, micro-ROS and project files exist. Not verified in this environment (need the 8 GB image).
- Syntax check of the C sources against stub headers (`gcc -std=c11 -Wall -Wextra -fsyntax-only`) was done for both nodes; real build against ROS 2 headers is **not verified in this environment**.

## Troubleshooting

| Problem | Fix |
|---|---|
| `docker: permission denied` | add user to the `docker` group and re-login |
| `colcon: command not found` | `source /opt/ros/humble/setup.bash` (inside the image it is in `.bashrc`) |
| No topics visible between containers/hosts | DDS needs host networking; same `ROS_DOMAIN_ID` |
| `micro_ros_agent` not found | `ros2 run micro_ros_setup create_agent_ws.sh && ros2 run micro_ros_setup build_agent.sh` |
| Renode will not start | `renode --version`; headless needs `--console --disable-xwt` |

## Limitations

- Nodes are host ROS 2 programs, not micro-ROS MCU firmware; Renode does not run them. To run real micro-ROS on the emulated boards you need firmware built with the micro-ROS toolchain (e.g. Zephyr) and `sysbus LoadELF` in the Renode script, as in https://github.com/antmicro/renode-microros-demo.
- `setup_microros.sh` is a placeholder. Renode download in the `Dockerfile` is unpinned (`renode-latest`), so builds are not bit-reproducible.
- No DDS security (SROS2) and no authentication: simulation only, do not expose on untrusted networks.

## Extending

Add sensors by publishing new topics in `sensor_node.c`; add logic in `update_status()` of `actuator_node.c`. New packages go under `firmware/` and in `build_firmware.sh` (`--packages-select`).

## License

MIT (see `LICENSE`).
