#!/usr/bin/env python3
"""Write The Printer's Defence entry line to entry.txt.

Usage: python3 main.py [output_dir]
Writes entry.txt into output_dir (default: /output), creating it if
needed. The gate in the kit RULES.txt: /output/entry.txt must be
UTF-8 text of 1 to 200 characters, not only white space. The line
is the office printer's own first-person excuse after it jammed
five minutes before the big deadline, family-friendly, plain
English, no brands, no links.
"""

import sys
from pathlib import Path

ENTRY = (
    "In my defence, page 47 folded itself into a crane, "
    "and the whole queue stopped to watch."
)
MAX_CHARS = 200


def validate(entry: str) -> None:
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in entry:
        raise ValueError("entry must be one line")
    # The file holds ENTRY plus one trailing newline; the gate counts
    # the whole file, so ENTRY itself may be at most MAX_CHARS - 1.
    if len(entry) + 1 > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry) + 1} characters with newline; "
            f"limit is {MAX_CHARS}"
        )
    entry.encode("utf-8")  # gate requires UTF-8 text


def main() -> int:
    validate(ENTRY)
    if len(sys.argv) > 2:
        print(
            "FAIL: too many arguments; usage: python3 main.py [output_dir]",
            file=sys.stderr,
        )
        return 2
    if len(sys.argv) > 1 and not sys.argv[1].strip():
        print(
            "FAIL: output_dir must not be empty or blank; "
            "usage: python3 main.py [output_dir]",
            file=sys.stderr,
        )
        return 2
    output_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    if output_dir.exists() and not output_dir.is_dir():
        print(
            f"FAIL: output_dir exists but is not a directory: {output_dir} "
            "(pass a directory path, not a file)",
            file=sys.stderr,
        )
        return 1
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    text = ENTRY + "\n"
    assert 1 <= len(text) <= MAX_CHARS, (
        f"output must be 1-{MAX_CHARS} characters, got {len(text)}"
    )
    assert text.strip(), "output must not be blank"
    output_path.write_bytes(text.encode("utf-8"))
    print(f"wrote {output_path} ({len(ENTRY)} chars + newline)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
