# Solution

1. `git log --all --oneline` shows an orphan branch called `legacy`.
2. `git log -p legacy -- vault/flag.txt` shows the flag that was added and
   later deleted in `chore: remove flag from repo`.
3. The flag is `RUETCTF{ch3ck_th3_0ld3r_br4nch}`.

Note: `tools/verify_flag.py` on `main` still checks the placeholder flag that
lives in `flag.txt`, so update `EXPECTED` after recovering the real one.
