# CoAP Deep Lab Guide

CoAP brings REST-like semantics to constrained environments with much lower overhead than HTTP.

## Theory in Brief

- **Communication model:** request/response with compact binary headers.
- **Transport:** UDP by default.
- **Methods:** GET, POST, PUT, DELETE.
- **Extensions:** Observe for server push updates.
- **Industrial fit:** battery-powered sensors, constrained field devices, local deterministic links.

```mermaid
sequenceDiagram
    participant C as CoAP Client
    participant S as CoAP Server
    C->>S: GET /line/status
    S-->>C: 2.05 Content status payload
    C->>S: GET /line/temperature + Observe=0
    loop periodic updates
      S-->>C: 2.05 Content temperature payload
    end
```

## Reproducible Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r ../requirements.txt
python ../run_lab.py list
```

Run each server/client pair in separate terminals.

## Automated Execution

- Show available roles: `python ../run_lab.py show coap ex1`
- Run one role: `python ../run_lab.py run coap ex1 server`
- Run short demo: `python ../run_lab.py demo coap ex1 --seconds 20`

## Exercise `ex1` - POST Payload Inspection

**Implementation focus**
- Interactive client posts user input.
- Server logs payload in bytes/string/hex/binary.

**Run**
```bash
python ../run_lab.py run coap ex1 server
python ../run_lab.py run coap ex1 client
```

**Expected output**
- Server prints incoming message and payload representations.
- Client loops and sends each typed value.

**Practical extension**
- Send fixed-length sensor frames and decode by field offsets.

## Exercise `ex2` - GET Resource and Header Analysis

**Implementation focus**
- Resource `/hello`.
- Header introspection via `coap_utils.py`.

**Run**
```bash
python ../run_lab.py run coap ex2 server
python ../run_lab.py run coap ex2 client
```

**Expected output**
- Client prints response code and payload `Hello, CoAP!`
- Header block with type, token length, code, message ID, options.

**Practical extension**
- Add custom resource options and compare request/response metadata.

## Exercise `ex4` - Multi-Resource Plant Endpoint

**Implementation focus**
- `/line/status` for production state.
- `/line/temperature` observable resource with periodic updates.
- Client combines point query and streaming updates.

**Run**
```bash
python ../run_lab.py run coap ex4 server
python ../run_lab.py run coap ex4 client
```

**Expected output**
- Initial line status JSON.
- Periodic temperature updates pushed by Observe.
- This exercise shows how CoAP can mix command/status and real-time monitoring.

## Exercise `ex5` - Observe Temperature Stream

**Implementation focus**
- Observable resource updates every 5 seconds.
- Client subscribes with Observe and receives push notifications.

**Run**
```bash
python ../run_lab.py run coap ex5 server
python ../run_lab.py run coap ex5 client
```

**Expected output**
- Client first prints `Initial temperature: ...`
- Then periodic `Updated temperature: ...`

**Practical extension**
- Replace random temperature with deterministic waveform.
- Compare Observe with periodic polling in traffic volume.

## Advanced Discussion Prompts

- How do CoAP confirmable/non-confirmable semantics affect reliability?
- When does Observe outperform broker-based Pub/Sub?
- What are the security implications of UDP in industrial deployments?
