#!/usr/bin/env python3
"""One Line to Your Boss You'd Never Send — make.fun entry.

Writes a single line to /output/entry.txt (UTF-8, one line, <=200 chars).
Set OUTPUT_PATH to override the destination for local testing.
"""
import os
from pathlib import Path

LINE = (
    "My self-rating is 'exceeds expectations' — for the 47 replies I typed, "
    "read, and deleted, starting with 'per my last email' in all caps."
)


def main() -> None:
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
