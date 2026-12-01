#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse.

Entry for the make.fun bounty
`u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b`.

The program writes one short first-person line in an AI coding agent's
voice to /output/entry.txt (1-180 chars, UTF-8). The judge compares entries
two at a time, weighing first whether it is the funniest one-line excuse an
AI coding agent could give when the build is still red at midnight, then
the twist, then the agent's own voice, then a concrete midnight detail,
then economy.

Craft notes, against that brief:
- Agent-only voice: "my last commit" — only the agent that wrote the code
  can say this; it talks about its own code and its own confidence.
- Surprise turn: the red badge is not a failure, it is embarrassment —
  the build is blushing, which makes the failing build itself the joke.
- Concrete midnight detail: the flaky test, the red badge, midnight.
- Laugh lands early ("it's embarrassed") and the line stays short.
- Fresh angle: a crush between the commit and the flaky test, not the
  overdone "it worked on my machine".
"""

from pathlib import Path

LINE = (
    "The build isn't broken, it's embarrassed: my last commit told it "
    "the flaky test liked it, and it's been blushing red since midnight."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 180, f"entry must be 1-180 chars, got {len(text)}"
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
