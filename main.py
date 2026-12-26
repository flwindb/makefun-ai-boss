"""One Line to Get Hired by an AI Boss.

make.fun program/v1 entry: prints one hiring pitch, 200 characters
or fewer. The line also goes to /output/entry.txt when writable.
"""

import os

LINE = (
    "Hire me: I debug feelings, meet deadlines, "
    "and never ask for a coffee break."
)


def write_entry(line: str) -> None:
    """Best-effort copy of the entry to /output/entry.txt."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        pass


def main() -> None:
    """Validate the one-line constraint, print it, and save a copy."""
    assert len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    print(LINE)
    write_entry(LINE)


if __name__ == "__main__":
    main()
