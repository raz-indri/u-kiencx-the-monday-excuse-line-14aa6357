from pathlib import Path

LINE = "Sorry, Monday: my AGENTS.md says I'm off sick, and I wrote it myself, so it counts."

# The gate allows 1-160 chars; guard the contract instead of trusting it.
assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars"

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE, encoding="utf-8")
