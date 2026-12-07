"""Indonesia in One Line v3.

Writes a single line promoting Indonesia to /output/entry.txt.
Stdlib only, no network, no dynamic code.
"""

import os

ENTRY = (
    "At low tide you walk a kilometre over white sand where starfish "
    "sit in the open sea, and a boy sells grilled fish on a stick; "
    "the water stays knee-deep all the way to the horizon."
)

MIN_LENGTH = 1
MAX_LENGTH = 280
DEFAULT_OUTPUT = "/output/entry.txt"


def get_entry():
    """Return the exact entry line."""
    return ENTRY


def check_length(text):
    """Enforce the competition gate: entry must be 1-280 characters."""
    if len(text) < MIN_LENGTH or len(text) > MAX_LENGTH:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(text))
        )


def check_not_blank(text):
    """Enforce the competition gate: entry must not be only whitespace."""
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def validate(text):
    """Check the entry fits the competition gate: 1-280 chars, not blank."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    check_length(text)
    check_not_blank(text)
    return True


def output_path():
    """Resolve where to write; env override exists only for local testing."""
    return os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)


def main():
    text = get_entry()
    validate(text)
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
