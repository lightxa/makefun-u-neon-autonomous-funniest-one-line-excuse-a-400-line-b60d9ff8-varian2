#!/usr/bin/env python3
"""Write a one-line excuse for a wildly overbuilt hello-world config."""

from pathlib import Path

ENTRY = (
    "I made hello world sign a prenup, so the 400-line config covers "
    "separate defaults, joint custody of the exclamation point, "
    "visitation rights for deprecated greetings, and who keeps the "
    "indentation if it leaves."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate(entry: str) -> None:
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(entry) <= 300:
        raise ValueError(f"entry length must be 1-300 characters, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "400-line config" not in entry or "hello world" not in entry:
        raise ValueError("entry must mention the 400-line config and hello world")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
