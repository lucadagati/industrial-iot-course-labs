# MQTT Deep Lab Guide

MQTT is ideal for telemetry pipelines where many producers and consumers must be decoupled.
This module is designed to be both conceptually complete and directly reproducible in class.

## Theory in Brief

- **Communication model:** publish/subscribe through a broker.
- **Transport:** TCP (reliable stream), optionally with TLS.
- **Core entities:** client, broker, topic, retained message, last will.
- **QoS levels:** `0` (at most once), `1` (at least once), `2` (exactly once).
- **Industrial fit:** low-overhead telemetry, gateway aggregation, asynchronous alerting.

```mermaid
sequenceDiagram
    participant Pub as Publisher
    participant Br as MQTT Broker
    participant Sub as Subscriber
    Pub->>Br: PUBLISH factory/line1/telemetry (QoS 1)
    Br-->>Pub: PUBACK
    Br->>Sub: Forward telemetry
    Pub->>Br: PUBLISH factory/line1/alert (retained)
    Br->>Sub: ALERT (retained if new subscriber joins)
```

## Reproducible Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r ../requirements.txt
python ../run_lab.py list
```

## Automated Execution

- Show available roles: `python ../run_lab.py show mqtt ex1`
- Run one role: `python ../run_lab.py run mqtt ex1 subscriber`
- Run short demo: `python ../run_lab.py demo mqtt ex1 --seconds 20`

## Exercise `ex1` - Basic Telemetry

**Implementation focus**
- Minimal publisher/subscriber.
- Human-readable payload.

**Run**
```bash
python ../run_lab.py run mqtt ex1 subscriber
python ../run_lab.py run mqtt ex1 publisher
```

**Expected output**
- Subscriber: `Connected to MQTT broker` then periodic `Received: Temperature: ... C`
- Publisher: periodic `Published: ... C`

**Practical extension**
- Change topic to `factory/line1/temperature`.
- Add second subscriber to simulate SCADA + historian.

## Exercise `ex2` - Message Structure Inspection

**Implementation focus**
- Same flow as `ex1` plus protocol-level introspection via `mqtt_utils.py`.

**Run**
```bash
python ../run_lab.py run mqtt ex2 subscriber
python ../run_lab.py run mqtt ex2 publisher
```

**Expected output**
- Printed topic, QoS, payload for each message.
- Students can verify the relationship between app payload and protocol metadata.

**Practical extension**
- Publish with multiple QoS values and discuss delivery semantics.

## Exercise `ex3` - JSON and Binary Introspection

**Implementation focus**
- JSON encoding/decoding (`json_utils.py`).
- Binary representation (`binary_utils.py`) to connect wire-level bytes to structured data.

**Run**
```bash
python ../run_lab.py run mqtt ex3 subscriber
python ../run_lab.py run mqtt ex3 publisher
```

**Expected output**
- Subscriber shows:
  - parsed JSON dictionary (`temperature`, `timestamp`)
  - binary payload string
- Publisher shows encoded payload and binary dump.

**Practical extension**
- Add device id, unit, and quality flags to the JSON schema.
- Validate schema compatibility across two independent subscribers.

## Exercise `ex4` - Advanced Reliability and Alerts

**Implementation focus**
- QoS 1 telemetry stream with JSON payload.
- Retained alert topic for high temperature.
- Last Will to signal unexpected publisher disconnect.

**Run**
```bash
python ../run_lab.py run mqtt ex4 subscriber
python ../run_lab.py run mqtt ex4 publisher
```

**Expected output**
- Subscriber continuously prints telemetry fields.
- On threshold events, subscriber receives `ALERT` messages (possibly retained).
- This exercise demonstrates reliability and operational observability patterns.

## Advanced Discussion Prompts

- When should topic taxonomy carry semantics versus payload fields?
- What changes in architecture when broker is local edge versus cloud?
- Which QoS level is appropriate for alarms vs high-rate telemetry?
