"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single joke about AI agents (one line, <=280 chars) to
/output/entry.txt, the artifact the make.fun harness reads.
"""

import os

ENTRY = (
    "My agent burned 6 hours and $38 of my API credits writing the "
    "perfect apology for burning 6 hours and $38 of my API credits."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
