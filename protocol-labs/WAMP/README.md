# WAMP Deep Lab Guide

WAMP unifies two distributed paradigms in one session model:
- Pub/Sub events
- RPC remote procedure calls

## Theory in Brief

- **Transport:** typically WebSocket.
- **Core elements:** router, realm, session, topic, procedure.
- **Strength:** one protocol for streaming + command/control.
- **Industrial fit:** orchestration, digital twin updates, remote service calls.

```mermaid
flowchart LR
    Client[WAMP Client] -->|subscribe heartbeat| Router[WAMP Router/Realm]
    Server[WAMP Server] -->|publish heartbeat| Router
    Client -->|call get_health| Router
    Router -->|invoke RPC| Server
    Server -->|RPC result| Router
    Router --> Client
```

## Reproducible Setup

Install dependencies:
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r ../requirements.txt
```

Start a router (Crossbar) at:
- `ws://localhost:8880/ws`
- realm `realm1`

## Automated Execution

- Show available roles: `python ../run_lab.py show wamp ex1`
- Run one role: `python ../run_lab.py run wamp ex1 subscriber`
- Run short demo: `python ../run_lab.py demo wamp ex1 --seconds 20`

## Exercise `ex1` - Pub/Sub Temperature

**Implementation focus**
- Publisher emits temperature events.
- Subscriber listens on `com.example.temperature`.

**Run**
```bash
python ../run_lab.py run wamp ex1 subscriber
python ../run_lab.py run wamp ex1 publisher
```

**Expected output**
- Subscriber prints `Received: Temperature: ... C`
- Publisher prints `Published: Temperature: ... C`

**Practical extension**
- Add multiple subscribers with different processing latency.

## Exercise `ex2` - RPC Calculator

**Implementation focus**
- Server registers four procedures.
- Client invokes remote operations with arguments.

**Run**
```bash
python ../run_lab.py run wamp ex2 server
python ../run_lab.py run wamp ex2 client
```

**Expected output**
- Server: procedure registration and call trace logs.
- Client: arithmetic results for add/subtract/multiply/divide.

**Practical extension**
- Add timeout handling and input validation in client/server.

## Exercise `ex3` - Time Stream

**Implementation focus**
- Publisher sends one event per second.
- Subscriber consumes near real-time temporal events.

**Run**
```bash
python ../run_lab.py run wamp ex3 subscriber
python ../run_lab.py run wamp ex3 publisher
```

**Expected output**
- Publisher: `Published: Time: YYYY-MM-DD HH:MM:SS`
- Subscriber: matching `Received: Time: ...` lines

**Practical extension**
- Compute end-to-end latency using timestamp payload fields.

## Exercise `ex4` - Unified Control + Monitoring

**Implementation focus**
- Server publishes heartbeat events.
- Server exposes RPC methods for control and health checks.
- Client subscribes and performs RPC calls in the same session.

**Run**
```bash
python ../run_lab.py run wamp ex4 server
python ../run_lab.py run wamp ex4 client
```

**Expected output**
- Client receives heartbeat events.
- Client prints RPC responses (`get_health`, `set_target_speed`).
- This demonstrates WAMP's strength: eventing and command in one protocol.

## Advanced Discussion Prompts

- Where should business logic run: caller, callee, or event consumers?
- How do session and realm boundaries help multi-tenant architectures?
- Which workloads should stay event-driven instead of RPC-driven?
