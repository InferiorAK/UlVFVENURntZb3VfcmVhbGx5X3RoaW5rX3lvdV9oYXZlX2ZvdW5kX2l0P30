# Puzzle (optional)

This is the intended side path, not the main flag.

1. base64-decode `stage1.txt`
2. XOR `stage2.bin` with `VAULT_KEY` from `.env.example`
3. check the annotated tag `v1.0-final`

If the result looks like a flag, it is a checkpoint, not the final answer.
