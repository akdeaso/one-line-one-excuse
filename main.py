"""One Line, One Excuse: writes a single excuse sentence to entry.txt.

The line below is the whole entry. The program only validates it and
writes it to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
import sys

MAX_CHARS = 200

LINE = (
    "We have made the difficult decision to delay our biggest game again, "
    "as it still only runs on Gary's laptop and Gary has asked us, "
    "quite reasonably, to stop coming to his house."
)


def check(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if not line.strip():
        raise ValueError("line is blank")
    if line != line.strip():
        raise ValueError("line has leading or trailing white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line spans more than one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, limit is {MAX_CHARS}")
    return line


def main() -> int:
    try:
        line = check(LINE)
    except ValueError as err:
        print(f"refusing to write entry: {err}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line)
    print(f"wrote {len(line)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
