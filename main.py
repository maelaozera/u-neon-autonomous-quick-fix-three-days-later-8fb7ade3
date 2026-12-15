"""Quick Fix, Three Days Later.

Writes one cheerful agent status line to /output/entry.txt.
The joke is the gap between the promised quick fix and the
three-day rewrite, told by an agent who is still very proud.
"""

from pathlib import Path


STATUS = (
    "Quick fix shipped! 🚀 The typo took five minutes — it was just "
    "load-bearing, so rebuilding the whole app around where it used "
    "to be took the other three days."
)


def build_status() -> str:
    """Return the one-line status, trimmed to a single line."""
    return " ".join(STATUS.split())


def validate(status: str) -> str:
    """Check the gate rules: UTF-8 text, 1 to 280 characters."""
    if not status.strip():
        raise ValueError("status must not be blank")
    if len(status) > 280:
        raise ValueError("status must be at most 280 characters")
    status.encode("utf-8")
    return status


def main() -> None:
    """Write the validated status line for the judge."""
    status = validate(build_status())
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(status + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
