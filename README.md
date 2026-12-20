# Industrial IoT Course Labs

A single, consolidated collection of the hands-on laboratories used in the **Industrial IoT** course (University of Messina). Each laboratory lives in its own subfolder, is independently runnable, and ships with its own detailed README, scripts and (where relevant) a theory handout PDF.

This repository replaces four previously separate repositories, which are now archived and point here:

| Former repository | Now at |
|---|---|
| [`industrial-iot-protocol-labs`](https://github.com/lucadagati/industrial-iot-protocol-labs) | [`protocol-labs/`](protocol-labs/) |
| [`contiki-rpl-lab`](https://github.com/lucadagati/contiki-rpl-lab) | [`rpl-lab/`](rpl-lab/) |
| [`openthread-thread-lab-autorun`](https://github.com/lucadagati/openthread-thread-lab-autorun) | [`thread-lab/`](thread-lab/) |
| [`ot-network-microros-renode`](https://github.com/lucadagati/ot-network-microros-renode) | [`microros-renode/`](microros-renode/) |

They were merged because each one, on its own, was a few hundred kilobytes of course material split across four repositories with no shared entry point — harder to discover, version and present as a single course module than one repository with clearly separated subfolders.

## Labs in this repository

| Folder | Topic | What it covers |
|---|---|---|
| [`protocol-labs/`](protocol-labs/) | Industrial IoT protocols | Runnable client/server exercises for **CAN bus, MQTT, CoAP, WAMP and Web of Things (WoT)**, with a single launcher (`run_lab.py`) and a per-protocol guide (theory, expected output, extension tasks). |
| [`rpl-lab/`](rpl-lab/) | RPL routing | Demonstrates and analyzes the **RPL** routing protocol with **Contiki-NG** under **Renode** emulation: reproducible experiments, automation scripts, log-parsing utilities, and a theory handout. |
| [`thread-lab/`](thread-lab/) | Thread networking | A reproducible **OpenThread** lab with an automated runner (`run_thread_lab.sh` + an Expect script) that forms a Thread network, commissions a device and verifies IPv6 connectivity end to end, plus a theory handout. |
| [`microros-renode/`](microros-renode/) | OT networking over micro-ROS | An Operational-Technology scenario: a sensor node publishes temperature/pressure over ROS 2 / DDS, an actuator node subscribes and raises an on/off status; packaged as a Docker image (ROS 2 Humble + micro-ROS tooling + Renode) that scaffolds two emulated STM32F4 Discovery boards. Its README states plainly what runs for real versus what is scaffolding for future MCU firmware. |

Each subfolder is self-contained: its own README, its own `.gitignore`, its own scripts. Start a lab by `cd`-ing into its folder and following that folder's README — this top-level file only orients you across all four.

## Requirements

Requirements differ per lab (see each subfolder's README for the exact list); across all four you will generally need:

- Docker (used by `microros-renode/`, and by several `protocol-labs/` exercises)
- Python 3.9+ (`protocol-labs/`, `rpl-lab/`)
- [Renode](https://renode.io) (`rpl-lab/`, `microros-renode/`)
- Contiki-NG toolchain (`rpl-lab/`)
- OpenThread build tooling + `expect` (`thread-lab/`)

## Repository layout

```
industrial-iot-course-labs/
├── protocol-labs/        # CAN bus, MQTT, CoAP, WAMP, WoT exercises
├── rpl-lab/               # Contiki-NG RPL routing lab (Renode)
├── thread-lab/            # OpenThread Thread networking lab
└── microros-renode/       # ROS 2 / micro-ROS OT scenario (Renode scaffold)
```

## History and provenance

The four labs were originally developed and pushed as separate GitHub repositories on 2026-11-07. They were consolidated into this repository as a fresh initial commit per subfolder (the original repositories remain available, archived, for anyone who needs their individual commit history) to make the course material easier to find, clone and maintain as a single unit.

## License

See the license terms inside each subfolder (`microros-renode/LICENSE`); where no license file is present, all rights are reserved by the author pending an explicit license choice.
