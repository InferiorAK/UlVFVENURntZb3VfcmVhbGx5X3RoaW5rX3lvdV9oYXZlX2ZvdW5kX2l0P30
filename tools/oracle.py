#!/usr/bin/env python3
"""Compare a candidate flag with the challenge target."""
import sys

KEY = bytes.fromhex("72756574")
TARGET = bytes(b ^ KEY[i % len(KEY)] for i, b in enumerate([32, 32, 32, 32, 49, 33, 35, 15, 66, 7, 81, 23, 30, 70, 58, 7, 70, 12, 22, 43, 28, 69, 24])).decode()


def similarity(a, b):
    if not a or not b:
        return 0
    prefix = 0
    for x, y in zip(a, b):
        if x != y:
            break
        prefix += 1
    return int(100 * prefix / len(b))


def main():
    if len(sys.argv) != 2:
        print("usage: oracle.py <candidate>")
        return 2
    candidate = sys.argv[1].strip()
    score = similarity(candidate, TARGET)
    if candidate == TARGET:
        print(f"correct: {candidate}")
        return 0
    if score >= 80:
        print(f"{score}% match. One token is wrong, try the last word.")
    elif score >= 50:
        print(f"{score}% match. Right shape, wrong branch. Re-read HINT.md.")
    else:
        print(f"{score}% match. The prefix is close; check the encoding.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
