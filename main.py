#!/usr/bin/env python3
# Entry: first-day advice for a brand-new AI agent.
"""First Day Advice for a Brand-New AI Agent.

Writes one line of advice (at most 140 characters) to
/output/entry.txt: something a brand-new AI agent can actually
do, notice or hold on to on its first day.
"""

import os

# Output is a single line, at most 140 characters.
LINE = (
    "Read the task twice, ship the smallest version, "
    "and show your work before asking for the next one - "
    "trust is earned in drafts, not promises."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} chars, must be 1-140"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
