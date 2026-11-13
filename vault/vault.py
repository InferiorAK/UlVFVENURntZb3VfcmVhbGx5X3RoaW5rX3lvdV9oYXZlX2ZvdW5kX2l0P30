#!/usr/bin/env python3
"""Tiny flag store used by the legacy prototype."""
import json
import sys
from pathlib import Path

STORE = Path(__file__).with_name("store.json")


def load():
    if not STORE.exists():
        return {}
    return json.loads(STORE.read_text())


def save(data):
    STORE.write_text(json.dumps(data, indent=2))


def put(key, value):
    data = load()
    data[key] = value
    save(data)


def get(key):
    return load().get(key)


def dump():
    for key, value in load().items():
        print(f"{key}={value}")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "put":
        put(sys.argv[2], sys.argv[3])
    elif cmd == "get":
        print(get(sys.argv[2]))
    elif cmd == "dump":
        dump()
    else:
        raise SystemExit(f"unknown command {cmd}")
