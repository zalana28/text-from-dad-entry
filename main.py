#!/usr/bin/env python3
"""Write one short reply from Dad to entry.txt.

The whole entry is a single line of plain text. This program stores that
line in a constant, checks it against the bounty rules (one line, between
1 and 160 characters, no padding at either end), and writes it exactly as
authored -- no trailing newline -- into the directory named by the
OUTPUT_DIR environment variable.
"""

import os
import sys
from pathlib import Path

# The reply itself. Dad does not pretend he followed the kid's message,
# says the proud part anyway, then immediately pivots to food, car
# maintenance, and the one phone call that actually matters to him.
DAD_REPLY = (
    "Don't fully get it, but I'm proud of you. Eat a real meal, "
    "check your oil, and call your mother before she calls me. - Dad"
)

MIN_CHARACTERS = 1
MAX_CHARACTERS = 160


def check_reply(reply: str) -> list[str]:
    """Return a list of rule violations; empty means the line is valid.

    Every rule is checked even after one fails, so a single run reports
    all the ways the line is off instead of making the author fix them
    one at a time.
    """
    problems = []
    if len(reply) < MIN_CHARACTERS:
        problems.append(
            f"reply is empty; it needs at least {MIN_CHARACTERS} character"
        )
    if len(reply) > MAX_CHARACTERS:
        problems.append(
            f"reply is {len(reply)} characters, over the {MAX_CHARACTERS} limit"
        )
    if "\n" in reply or "\r" in reply:
        problems.append("reply contains a line break; it must be one line")
    if "\t" in reply:
        problems.append("reply contains a tab; use plain spaces")
    # Control characters other than the line breaks already reported
    # above would render invisibly and corrupt the one-line entry.
    controls = sorted({ch for ch in reply if ord(ch) < 32 and ch not in "\n\r\t"})
    if controls:
        codes = ", ".join(f"U+{ord(ch):04X}" for ch in controls)
        problems.append(f"reply contains control character(s): {codes}")
    if reply != reply.strip():
        problems.append("reply has leading or trailing whitespace")
    return problems


def output_directory() -> Path:
    """Resolve OUTPUT_DIR, treating an empty value as unset."""
    configured = os.environ.get("OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def main() -> int:
    problems = check_reply(DAD_REPLY)
    if problems:
        for problem in problems:
            print(f"self-check failed: {problem}", file=sys.stderr)
        return 1

    destination_dir = output_directory()
    destination = destination_dir / "entry.txt"
    payload = DAD_REPLY.encode("utf-8")

    try:
        destination_dir.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(payload)
        # Read the file back so a silent short write cannot pass unnoticed.
        written = destination.read_bytes()
    except OSError as exc:
        # A clear one-line error beats a traceback when OUTPUT_DIR points
        # somewhere unwritable; the exit code stays nonzero either way.
        print(f"error: cannot write {destination}: {exc}", file=sys.stderr)
        return 1

    if written != payload:
        print(
            f"self-check failed: {destination} holds {len(written)} bytes, "
            f"expected the {len(payload)}-byte reply exactly",
            file=sys.stderr,
        )
        return 1

    print(f"Wrote {destination}")
    print(f"Characters: {len(DAD_REPLY)}")
    print(f"Bytes: {len(payload)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
