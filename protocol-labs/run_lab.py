"""Student launcher for Industrial IoT protocol labs.

Usage examples:
  python run_lab.py list
  python run_lab.py show mqtt ex1
  python run_lab.py run mqtt ex1 subscriber
  python run_lab.py demo mqtt ex1 --seconds 30
"""

from __future__ import annotations

import argparse
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent

LABS = {
    "mqtt": {
        "ex1": {
            "cwd": ROOT / "mqtt" / "ex1",
            "roles": {"publisher": "publisher.py", "subscriber": "subscriber.py"},
            "demo_roles": ["subscriber", "publisher"],
        },
        "ex2": {
            "cwd": ROOT / "mqtt" / "ex2",
            "roles": {"publisher": "publisher.py", "subscriber": "subscriber.py"},
            "demo_roles": ["subscriber", "publisher"],
        },
        "ex3": {
            "cwd": ROOT / "mqtt" / "ex3",
            "roles": {"publisher": "publisher.py", "subscriber": "subscriber.py"},
            "demo_roles": ["subscriber", "publisher"],
        },
        "ex4": {
            "cwd": ROOT / "mqtt" / "ex4",
            "roles": {"publisher": "publisher_advanced.py", "subscriber": "subscriber_advanced.py"},
            "demo_roles": ["subscriber", "publisher"],
        },
    },
    "coap": {
        "ex1": {
            "cwd": ROOT / "coap" / "ex1",
            "roles": {"server": "server.py", "client": "client.py"},
            "demo_roles": ["server", "client"],
        },
        "ex2": {
            "cwd": ROOT / "coap" / "ex2",
            "roles": {"server": "server.py", "client": "client.py"},
            "demo_roles": ["server", "client"],
        },
        "ex4": {
            "cwd": ROOT / "coap" / "ex4",
            "roles": {"server": "server.py", "client": "client.py"},
            "demo_roles": ["server", "client"],
        },
        "ex5": {
            "cwd": ROOT / "coap" / "ex5",
            "roles": {
                "server": "temperature_server.py",
                "client": "temperature_client.py",
            },
            "demo_roles": ["server", "client"],
        },
    },
    "wamp": {
        "ex1": {
            "cwd": ROOT / "WAMP" / "ex1",
            "roles": {"publisher": "wamp_publisher.py", "subscriber": "wamp_subscriber.py"},
            "demo_roles": ["subscriber", "publisher"],
        },
        "ex2": {
            "cwd": ROOT / "WAMP" / "ex2",
            "roles": {"server": "calc_server.py", "client": "calc_client.py"},
            "demo_roles": ["server", "client"],
        },
        "ex3": {
            "cwd": ROOT / "WAMP" / "ex3",
            "roles": {"publisher": "time_publisher.py", "subscriber": "time_subscriber.py"},
            "demo_roles": ["subscriber", "publisher"],
        },
        "ex4": {
            "cwd": ROOT / "WAMP" / "ex4",
            "roles": {"server": "server.py", "client": "client.py"},
            "demo_roles": ["server", "client"],
        },
    },
    "wot": {
        "ex1": {
            "cwd": ROOT / "WoT" / "ex1",
            "roles": {"server": "wot_server.py"},
            "demo_roles": ["server"],
        },
        "ex2": {
            "cwd": ROOT / "WoT" / "ex2",
            "roles": {"server": "weather_server.py"},
            "demo_roles": ["server"],
        },
        "ex3": {
            "cwd": ROOT / "WoT" / "ex3",
            "roles": {"server": "smart_home.py"},
            "demo_roles": ["server"],
        },
        "ex4": {
            "cwd": ROOT / "WoT" / "ex4",
            "roles": {"server": "digital_twin_server.py"},
            "demo_roles": ["server"],
        },
    },
    "canbus": {
        "ex1": {
            "cwd": ROOT / "canbus" / "ex1",
            "roles": {"sender": "sender.py", "receiver": "receiver.py"},
            "demo_roles": ["receiver", "sender"],
        },
        "ex2": {
            "cwd": ROOT / "canbus" / "ex2",
            "roles": {"sender": "custom_sender.py", "receiver": "receiver.py"},
            "demo_roles": ["receiver", "sender"],
        },
        "ex3": {
            "cwd": ROOT / "canbus" / "ex3",
            "roles": {"sender": "speed_commands.py", "receiver": "speed_dashboard.py"},
            "demo_roles": ["receiver", "sender"],
        },
        "ex4": {
            "cwd": ROOT / "canbus" / "ex4",
            "roles": {"sender": "structured_sender.py", "receiver": "structured_receiver.py"},
            "demo_roles": ["receiver", "sender"],
        },
    },
}


def require_lab(protocol: str, exercise: str):
    p = protocol.lower()
    e = exercise.lower()
    if p not in LABS or e not in LABS[p]:
        raise SystemExit(f"Unknown lab: protocol={protocol}, exercise={exercise}")
    return LABS[p][e]


def cmd_list():
    for protocol, exercises in LABS.items():
        print(protocol)
        for exercise in exercises:
            print(f"  - {exercise}")


def cmd_show(protocol: str, exercise: str):
    lab = require_lab(protocol, exercise)
    print(f"Protocol: {protocol.lower()}")
    print(f"Exercise: {exercise.lower()}")
    print(f"Folder: {lab['cwd']}")
    print("Roles:")
    for role, script in lab["roles"].items():
        print(f"  - {role}: python {script}")


def start_process(cwd: Path, script: str) -> subprocess.Popen:
    return subprocess.Popen([sys.executable, "-u", script], cwd=str(cwd))


def cmd_run(protocol: str, exercise: str, role: str):
    lab = require_lab(protocol, exercise)
    if role not in lab["roles"]:
        raise SystemExit(f"Unknown role '{role}'. Available: {', '.join(lab['roles'])}")
    script = lab["roles"][role]
    process = start_process(lab["cwd"], script)
    process.wait()


def cmd_demo(protocol: str, exercise: str, seconds: int):
    lab = require_lab(protocol, exercise)
    processes = []
    try:
        for role in lab["demo_roles"]:
            script = lab["roles"][role]
            processes.append(start_process(lab["cwd"], script))
            time.sleep(1)

        print(f"Demo running for {seconds} seconds...")
        time.sleep(seconds)
    finally:
        for proc in processes:
            if proc.poll() is None:
                proc.terminate()
        for proc in processes:
            if proc.poll() is None:
                proc.kill()


def main():
    parser = argparse.ArgumentParser(description="Industrial IoT lab launcher")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("list", help="List protocols and exercises")

    show = sub.add_parser("show", help="Show commands for one exercise")
    show.add_argument("protocol")
    show.add_argument("exercise")

    run = sub.add_parser("run", help="Run one role for an exercise")
    run.add_argument("protocol")
    run.add_argument("exercise")
    run.add_argument("role")

    demo = sub.add_parser("demo", help="Run a short multi-role demo")
    demo.add_argument("protocol")
    demo.add_argument("exercise")
    demo.add_argument("--seconds", type=int, default=20)

    args = parser.parse_args()
    if args.command == "list":
        cmd_list()
    elif args.command == "show":
        cmd_show(args.protocol, args.exercise)
    elif args.command == "run":
        cmd_run(args.protocol, args.exercise, args.role)
    elif args.command == "demo":
        cmd_demo(args.protocol, args.exercise, args.seconds)


if __name__ == "__main__":
    main()
