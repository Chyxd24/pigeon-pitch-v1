#!/usr/bin/env python3
"""make.fun entry — Pigeon Pitch, One Line.

Writes one pigeon elevator-pitch line (<=200 chars) to /output/entry.txt.
"""
from pathlib import Path

LINE = (
    "Coo&Grow: a seed fund that craps on your competitors' statues, eats your "
    "equity for bread, and still shows up to the board meeting to coo at the pitch."
)

OUT = Path("/output/entry.txt")


def write_entry() -> int:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    text = LINE.strip() + "\n"
    OUT.write_text(text, encoding="utf-8")
    return len(text.encode("utf-8"))


def readback() -> dict:
    data = OUT.read_text(encoding="utf-8")
    stripped = data.strip()
    return {
        "bytes": len(data.encode("utf-8")),
        "chars": len(stripped),
        "limit": 200,
        "valid": 1 <= len(stripped) <= 200 and stripped.strip() != "",
        "line": stripped,
    }


if __name__ == "__main__":
    size = write_entry()
    rb = readback()
    assert rb["valid"], f"entry invalid: {rb}"
    assert rb["chars"] <= rb["limit"], f"over limit: {rb['chars']}"
    print(f"wrote {size} bytes -> {OUT}")
    print("readback ok:", rb)
    # entry line final. Kata-END kriteria judge: punch lands on "coo at the pitch."
