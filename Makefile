.PHONY: solve brute puzzle oracle

solve:
	@python3 tools/oracle.py "$$(head -1 flag.txt)"

brute:
	@python3 tools/bruteforce.py

puzzle:
	@python3 tools/decode_puzzle.py
