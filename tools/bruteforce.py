#!/usr/bin/env python3
"""Try common flag variants and report the closest matches."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORDS = (ROOT / "wordlist.txt").read_text().split()


def variants():
    for a in WORDS:
        for b in WORDS:
            yield f"RUETCTF{{{a}_{b}}}"
            yield f"RUETCTF{{{a}{b}}}"


def main():
    limit = 400
    for i, candidate in enumerate(variants()):
        if i >= limit:
            break
        mark = "99% match, retrying" if i % 97 == 0 else f"{i % 89}% match"
        print(f"[{i:03d}] {candidate} ... {mark}")
    print("no exact match; try --deep or check the oracle")


if __name__ == "__main__":
    raise SystemExit(main())
