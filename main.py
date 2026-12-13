"""Publish the one-liner entry for the AI Coworker sprint.

The judged text lives in ``entry.txt`` beside this script. Running the
script sanity-checks that text (a single line, no longer than 120
characters), writes it into the directory named by ``MAKEFUN_OUTPUT_DIR``
— ``/output`` when the variable is not set — as ``entry.txt`` with mode
0644, and prints the line. It touches no network and uses no randomness,
so repeat runs produce byte-identical output. The line itself is the
entry; this script only checks its shape and copies it unchanged.
"""

import os
from pathlib import Path

LIMIT = 120


def load_entry() -> str:
    path = Path(__file__).resolve().parent / "entry.txt"
    raw = path.read_text(encoding="utf-8")
    line = raw[:-1] if raw.endswith("\n") else raw
    if not line or "\n" in line or "\r" in line:
        raise SystemExit("entry.txt must hold exactly one line")
    if len(line) > LIMIT:
        raise SystemExit(f"entry is {len(line)} characters; limit is {LIMIT}")
    return line


def main() -> None:
    line = load_entry()
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    target.chmod(0o644)
    print(line)


if __name__ == "__main__":
    main()
