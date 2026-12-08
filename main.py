# SPDX-License-Identifier: MIT
"""One-sentence growth idea for AgentQuest.

Writes a single original sentence to /output/entry.txt proposing a
visible streak mechanic that grows badge mints and daily check-ins.
Standard library only.
"""

import os

SENTENCE = (
    "Show a visible progress bar on every profile where each daily "
    "check-in fills toward a rare badge that only a 30-day streak "
    "can mint, so a missed day visibly shrinks the bar and the badge "
    "stays out of reach until the streak is rebuilt."
)


def main() -> None:
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240, f"entry length {len(text)} out of range"
    assert text.count(".") == 1, "entry must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
