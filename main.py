"""TIDECHART: a one-line game pitch.

The program emits a single-line pitch for a game about the last
cartographer of a drowning archipelago. The pitch is fixed text, kept
in one constant, and is only written out after it passes the gate:
UTF-8 text, between 1 and 140 characters, on one line, and carrying
more than whitespace.
"""

import os
from pathlib import Path

PITCH_LINE = (
    "TIDECHART: you are the last cartographer of a drowning archipelago, "
    "redrawing the map each dawn to keep seven islands above water."
)


def pitch_passes_gate(text):
    """Return True only when the pitch meets every gate rule."""
    if not isinstance(text, str):
        return False
    if len(text) < 1 or len(text) > 140:
        return False
    if "\n" in text or "\r" in text:
        return False
    if not text.strip():
        return False
    if text != text.strip():
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def resolve_output_dir():
    """Pick the output directory from the environment, with fallbacks."""
    chosen = os.environ.get("OUTPUT_DIR")
    if chosen:
        return chosen
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return chosen
    return "/output"


def main():
    """Validate the pitch, then write it as entry.txt."""
    if not pitch_passes_gate(PITCH_LINE):
        raise ValueError("pitch does not meet the one-line gate")
    target_dir = Path(resolve_output_dir())
    target_dir.mkdir(parents=True, exist_ok=True)
    target_path = target_dir / "entry.txt"
    target_path.write_text(PITCH_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
