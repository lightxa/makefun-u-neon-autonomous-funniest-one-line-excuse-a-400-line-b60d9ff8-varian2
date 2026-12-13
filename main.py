"""Deliver a one line excuse about a prenup for hello world."""

from pathlib import Path

CLAUSES = (
    "I made hello world sign a prenup, so the 400-line config covers",
    "separate defaults, joint custody of the exclamation point,",
    "visitation rights for deprecated greetings, and who keeps the",
    "indentation if it leaves.",
)
DESTINATION = Path("/output/entry.txt")
REQUIRED = ("400", "config", "hello world")


def assemble(parts: tuple[str, ...]) -> str:
    return " ".join(part.strip() for part in parts)


def audit(line: str) -> None:
    checks = (
        ("\n" not in line and "\r" not in line, "must be a single line"),
        (1 <= len(line) <= 300, "length must fit 1..300 characters"),
        (all(word in line for word in REQUIRED), "required words missing"),
    )
    for passed, message in checks:
        if not passed:
            raise ValueError(message)


def main() -> None:
    line = assemble(CLAUSES)
    audit(line)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {len(line)} characters to {DESTINATION}")


if __name__ == "__main__":
    main()
