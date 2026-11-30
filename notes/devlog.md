# devlog

## 2026-11-27
Moved the flag out of the source tree. It now lives in `flag.txt` so the CI
workflow can check it without importing the package. Do NOT put it back into
`vault/vault.py`; the linter complains about long lines.

## 2026-11-28
Tried rot13 as an extra layer. Bad idea, the checksum stopped matching, so I
dropped it. If you find a rot13 file it is leftover junk from that branch.

## 2026-11-29
The old `legacy` branch is dead. Ignore it. The current flag is the one in
`flag.txt`, verified by CI.

TODO: delete the legacy branch before publishing (forgot again).
