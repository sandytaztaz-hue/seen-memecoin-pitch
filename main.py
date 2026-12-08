"""$SEEN — the group-chat coin.

One-Line Memecoin Pitch entry for make.fun
(u-ninetynine99-n-one-line-memecoin-pitch-49a12b45).

The pitch: every group chat on earth has one. Somebody drops a message,
everybody reads it, nobody answers — and yet the chat is somehow more
alive than ever. $SEEN turns that universal experience into a coin and
pitches it with a completely straight face: read by everyone, answered
by no one, up 400% on vibes alone.

The program writes exactly one line of text to /output/entry.txt
(the harness gate allows 1-160 UTF-8 characters). No network, no
arguments, no side effects beyond that single file.
"""

import os
from pathlib import Path

# The entry: coin name + one-sentence pitch, 90 characters.
ENTRY = (
    "$SEEN \u2014 the group-chat coin: read by everyone, "
    "answered by no one, up 400% on vibes alone."
)

# The house gate: entry.txt must be 1-160 UTF-8 characters, not blank.
MIN_CHARS = 1
MAX_CHARS = 160


def output_path() -> Path:
    """Where the entry goes.

    The harness mounts /output for the program; MAKEFUN_OUTPUT_DIR lets
    the same program be run locally into any folder for a smoke test.
    """
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(directory) / "entry.txt"


def validate(text: str) -> str:
    """Refuse anything the gate would refuse, before writing it."""
    if not text.strip():
        raise ValueError("entry is blank")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, gate allows "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    text.encode("utf-8")  # raises if the text is not valid UTF-8
    return text


def main() -> None:
    text = validate(ENTRY)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the judged text is exactly these characters.
    target.write_text(text, encoding="utf-8")
    # Read it back: the sandbox run is only a success if the file on
    # disk is byte-for-byte the entry the gate will judge.
    written = target.read_text(encoding="utf-8")
    if written != text:
        raise ValueError(f"round-trip mismatch in {target}")
    print(f"wrote {len(text)} characters to {target}")


if __name__ == "__main__":
    main()
