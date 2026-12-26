"""A tiny emitter for a dying phone battery's last excuse.

The contest wants a single short line, spoken by the battery itself,
explaining why twelve percent was apparently the end of the road.
This script stores that line, sanity-checks its size, drops it into
the output folder the grader reads, and echoes it for a human.
"""

from pathlib import Path

# The battery is not dramatic; the owner simply made terrible choices.
EXCUSE = (
    "That 12% was my emergency fund. "
    "You blew it filming a concert through a stranger's armpit in 4K."
)

MAX_CHARS = 140
DESTINATION = Path("/output/entry.txt")


def check_line(line: str) -> str:
    """Return the line unchanged, or complain loudly if it breaks rules.

    Beyond the size cap, the excuse has to actually mention the fateful
    twelve percent -- a generic low-battery grumble would miss the brief.
    """
    assert line.strip(), "excuse must not be blank"
    assert "\n" not in line, "excuse must stay on one line"
    assert "12%" in line, "excuse must name the twelve percent it died at"
    assert len(line) <= MAX_CHARS, f"excuse is {len(line)} chars, cap is {MAX_CHARS}"
    return line


def deliver(line: str) -> None:
    """Write the checked line plus a trailing newline to the output file."""
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(line + "\n", encoding="utf-8")


def main() -> None:
    excuse = check_line(EXCUSE)
    deliver(excuse)
    print(excuse)


if __name__ == "__main__":
    main()
