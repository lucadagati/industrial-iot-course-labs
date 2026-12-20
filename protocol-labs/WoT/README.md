# Web of Things (WoT) Deep Lab Guide

WoT is not a transport protocol. It is a design approach that exposes physical devices as web resources with interoperable semantics.

## Theory in Brief

- **Main idea:** represent things with standard web interfaces.
- **Common stack:** HTTP + JSON APIs (as in these examples).
- **Industrial fit:** integration layer between OT devices, SCADA, cloud services, and dashboards.
- **Interoperability driver:** shared resource contracts and machine-readable descriptions.

```mermaid
flowchart TD
    Device[Physical Asset] --> Twin[WoT API thing]
    Twin --> State[State endpoint]
    Twin --> Latest[Latest telemetry endpoint]
    Gateway[Edge Gateway] --> Twin
    Dashboard[Operator Dashboard] --> Twin
    Cloud[Cloud Analytics] --> Twin
```

## Reproducible Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r ../requirements.txt
```

Use a second terminal for API calls (`curl`) while server is running.

## Automated Execution

- Show available roles: `python ../run_lab.py show wot ex1`
- Run server: `python ../run_lab.py run wot ex1 server`
- Run short demo: `python ../run_lab.py demo wot ex1 --seconds 20`

## Exercise `ex1` - Smart Bulb Resource

**Implementation focus**
- In-memory smart bulb state model.
- GET/PUT operations on `/bulb`.

**Run**
```bash
python ../run_lab.py run wot ex1 server
curl http://127.0.0.1:5000/bulb
curl -X PUT http://127.0.0.1:5000/bulb -H "Content-Type: application/json" -d '{"status":"on","brightness":65}'
```

**Expected output**
- GET returns JSON with `status` and `brightness`.
- PUT returns updated state.

## Exercise `ex2` - Weather Endpoint

**Implementation focus**
- Read-only API exposing simulated telemetry at `/weather`.

**Run**
```bash
python ../run_lab.py run wot ex2 server
curl http://127.0.0.1:5000/weather
```

**Expected output**
- JSON payload with `temperature` and `humidity`.

## Exercise `ex3` - Smart Home Multi-Device API

**Implementation focus**
- One endpoint pattern for multiple devices:
  - `/devices/bulb`
  - `/devices/thermostat`
  - `/devices/door_lock`

**Run**
```bash
python ../run_lab.py run wot ex3 server
curl http://127.0.0.1:5000/devices/thermostat
curl -X PUT http://127.0.0.1:5000/devices/thermostat -H "Content-Type: application/json" -d '{"temperature":24,"mode":"heat"}'
```

**Expected output**
- GET returns current device state.
- PUT returns modified device state.
- Invalid device returns `{"error":"Device not found"}` with HTTP 404.

## Exercise `ex4` - Digital Twin API

**Implementation focus**
- Thing-level representation with state plus telemetry history.
- Dedicated endpoints for state updates and telemetry ingestion.
- Foundation pattern for digital-twin style integration.

**Run**
```bash
python ../run_lab.py run wot ex4 server
curl http://127.0.0.1:5000/thing
curl -X PUT http://127.0.0.1:5000/thing/state -H "Content-Type: application/json" -d '{"running":true,"target_speed_rpm":1200}'
curl http://127.0.0.1:5000/thing/telemetry/latest
```

**Expected output**
- Full thing document is returned from `/thing`.
- State updates are persisted in memory and returned by API.
- Latest telemetry endpoint returns decoded recent measurement.

## Advanced Discussion Prompts

- How would you map legacy fieldbus data to stable web resources?
- What versioning strategy keeps APIs backward compatible?
- Which metadata is required to make these APIs machine-discoverable?
