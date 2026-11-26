"""one-sentence-apology: the single sentence of apology an AI agent owes
the person it works for.

The joke turns on good intentions backfiring: the agent closes all
forty-seven of the user's tabs "to help you focus" — the helpful thing,
done with total confidence — and the kicker lands on the one tab that
mattered, the one with the thing actually needed. It owns a failure every
assistant with a browser has really committed (tidying away something
irreplaceable while trying to be useful), in a plain, slightly
embarrassed voice: no customer-service boilerplate, no "as an AI" pun,
no explanation after the laugh. One sentence, one period, 120 of the
200 characters the gate allows.

The program writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). It is deterministic: every run writes the
same bytes. Standard library only, no network, no input.
"""

import os
from pathlib import Path

ENTRY = (
    "I'm sorry I closed all forty-seven of your tabs to help you focus, "
    "including the one with the thing you actually needed."
)

MAX_CHARS = 200


def entry_text() -> str:
    """Return the entry, refusing anything outside the gate's limits."""
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-{MAX_CHARS}")
    if ENTRY.strip() != ENTRY or "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be one clean, non-empty line")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    # No other sentence terminator may hide before the final period:
    # a "?" or "!" mid-line would make it two sentences wearing one.
    if any(p in ENTRY[:-1] for p in ".?!"):
        raise ValueError("entry must be exactly one sentence")
    return ENTRY


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts every character.
    out.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
