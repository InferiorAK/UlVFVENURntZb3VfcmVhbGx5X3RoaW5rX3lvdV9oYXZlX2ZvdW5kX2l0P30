#!/usr/bin/env python3
"""Verify a candidate flag against the challenge checksum."""
import hashlib
import sys

# sha256 of the canonical flag, no trailing newline
EXPECTED = "b8ab41e84a12a7990762bc82b01040d210682668efb42548d350b468b727e4a7"
FLAG = "RUETCTF{g1t_h1st0ry_1s_4_l13}"


def main() -> int:
    if len(sys.argv) != 2:
        print(f"usage: {sys.argv[0]} <flag>")
        return 2
    candidate = sys.argv[1]
    digest = hashlib.sha256(candidate.encode()).hexdigest()
    if digest == EXPECTED:
        print(f"correct: {FLAG}")
        return 0
    print("incorrect")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
