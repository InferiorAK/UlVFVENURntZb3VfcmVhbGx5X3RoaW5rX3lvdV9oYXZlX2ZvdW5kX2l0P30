#!/usr/bin/env python3
"""Decode the staged puzzle in ../puzzle."""
import base64
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    stage1 = base64.b64decode((ROOT / "puzzle/stage1.txt").read_text().strip())
    print("stage 1:", stage1.decode())
    key = b"changeme"
    blob = (ROOT / "puzzle/stage2.bin").read_bytes()
    stage2 = bytes(b ^ key[i % len(key)] for i, b in enumerate(blob))
    print("stage 2:", stage2.decode())
    print("stage 3: see tag v1.0-final")


if __name__ == "__main__":
    main()
