# CAN Bus Deep Lab Guide

CAN is a field-level protocol optimized for short deterministic frames and robust multi-node arbitration.

## Theory in Brief

- **Communication model:** broadcast bus with ID-based arbitration.
- **Classic CAN payload:** up to 8 bytes.
- **Strengths:** deterministic behavior, electrical robustness, low overhead.
- **Industrial fit:** control loops, drivetrain/actuator coordination, edge field networks.

```mermaid
flowchart LR
    Sender[CAN Sender ECU] -->|ID 0x321 speed,temp| Bus[(CAN Bus)]
    Bus --> Receiver[CAN Receiver/Decoder]
    Receiver --> HMI[Dashboard / Control Logic]
```

## Reproducible Setup (Linux SocketCAN)

```bash
sudo modprobe vcan
sudo ip link add dev vcan0 type vcan
sudo ip link set up vcan0
python -m venv .venv
source .venv/bin/activate
pip install -r ../requirements.txt
```

## Automated Execution

- Show available roles: `python ../run_lab.py show canbus ex1`
- Run one role: `python ../run_lab.py run canbus ex1 receiver`
- Run short demo: `python ../run_lab.py demo canbus ex1 --seconds 20`

## Exercise `ex1` - Fixed Frame Loop

**Implementation focus**
- Sender transmits constant frame every second.
- Receiver continuously prints frames.

**Run**
```bash
python ../run_lab.py run canbus ex1 receiver
python ../run_lab.py run canbus ex1 sender
```

**Expected output**
- Receiver logs periodic messages with arbitration ID `0x123` and fixed payload bytes.

## Exercise `ex2` - Interactive Payload

**Implementation focus**
- Sender accepts user text and sends UTF-8 bytes.
- Demonstrates classic CAN size limit and truncation.

**Run**
```bash
python ../run_lab.py run canbus ex2 receiver
python ../run_lab.py run canbus ex2 sender
```

**Expected output**
- If payload > 8 bytes, warning is shown and data is truncated.
- Receiver prints transmitted frame with resulting byte payload.

## Exercise `ex3` - Command + Dashboard

**Implementation focus**
- `speed_commands.py` generates speed commands on key input or random jitter.
- `speed_dashboard.py` visualizes received speed with a progress bar.

**Run**
```bash
python ../run_lab.py run canbus ex3 receiver
python ../run_lab.py run canbus ex3 sender
```

**Expected output**
- Dashboard speed value follows frames with arbitration ID `0x123`.
- Rapid updates approximate a real control-telemetry feedback loop.

## Exercise `ex4` - Structured Frame Decoding

**Implementation focus**
- Sender encodes two semantic fields in one frame (`speed`, `temperature`).
- Receiver decodes fields and prints structured telemetry.
- Introduces application-layer semantics on top of raw CAN frames.

**Run**
```bash
python ../run_lab.py run canbus ex4 receiver
python ../run_lab.py run canbus ex4 sender
```

**Expected output**
- Receiver prints lines such as `Decoded speed=... temp=...`.
- Demonstrates transition from raw bytes to meaningful industrial signals.

## Advanced Discussion Prompts

- How would you map this example to ECU, ABS, or motor controller use cases?
- What would change if migrating to CAN FD?
- Which timing and bus-load measurements are required for validation?
