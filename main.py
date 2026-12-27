#!/usr/bin/env python3
"""Wi-Fi Drops at 99 Percent: the router's one-line excuse.

Writes a single line (<=180 chars) to entry.txt in MAKEFUN_OUTPUT_DIR.
"""

import os

# The joke: the router treats the missing percent as a colleague who
# has wandered into a meeting, then demands paperwork to get it back.
LINE = (
    "The last 1% is in a meeting about why the first 99% was so needy. "
    "Please resubmit your download as a calendar invite."
)


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 180:
        raise ValueError(f"entry must be 1-180 chars, got {len(line)}")
    if "http" in line.lower() or "@" in line:
        raise ValueError("entry must not contain links or @ mentions")


def write_entry(line: str) -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    os.chmod(path, 0o644)
    return path


def main() -> None:
    validate(LINE)
    path = write_entry(LINE)
    print(f"wrote {path} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
