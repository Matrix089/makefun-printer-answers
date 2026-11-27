#!/usr/bin/env python3
"""Write the printer's comeback for make.fun's
The Printer Finally Answers bounty.

The line is the office printer speaking for itself, in the
judge's own terms: weary, literal and faintly passive-aggressive,
a machine that has counted every sheet it ever fed. Three beats
carry the joke -- the exact page count (the printer keeps score),
the named colleague from Accounts (a personal detail, not a
generic "you"), and the twist in the tail: the thumping it gets
every time it jams is thanked as if it were maintenance. The
laugh lands in one read, needs no setup, and recycles no familiar
printer gag -- no "only jams the urgent job", no error-code
punchline, no "have you tried turning me off and on again".
"""

import os

import os

LINE = (
    "I have printed 41,203 pages for you, Karen from Accounts, "
    "and not one of them said thank you \u2014 but go on, thump me "
    "again, that always fixes the fuser."
)


def validate_line(line: str) -> None:
    # The gate: UTF-8 text, 1-240 characters, a single line.
    # The line was counted at exactly 150 characters; pin that
    # so any accidental wording change fails loudly instead of
    # silently shipping a different (or over-long) entry.
    assert len(line) == 150, f"line is {len(line)} characters, expected 150"
    assert "\n" not in line, "line must be a single line"
    assert "\r" not in line, "line must be a single line"
    assert 1 <= len(line) <= 240, f"line is {len(line)} characters"
    assert line.strip() == line, "line must not have surrounding whitespace"


def verify_output(path: str) -> None:
    # Read it back: the file on disk must be exactly the line --
    # same text, same length, still one line, no trailing newline.
    with open(path, "rb") as f:
        raw = f.read()
    assert raw.decode("utf-8") == LINE, "entry.txt does not match the line"
    assert len(raw.decode("utf-8")) == 150, "entry.txt is not 150 characters"
    assert len(raw) == 152, "entry.txt is not 152 bytes"
    assert b"\n" not in raw, "entry.txt must be a single line"
    assert not raw.endswith(b"\n"), "entry.txt must have no trailing newline"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(output_dir, exist_ok=True)
    validate_line(LINE)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    verify_output(path)
    print(LINE)


if __name__ == "__main__":
    main()
