#!/usr/bin/env python3
"""Write the cat's one-line resignation letter to /output/entry.txt."""

import os

LINE = (
    "I hereby resign, effective immediately: you shut the bathroom door, "
    "and I cannot supervise an employer who insists on privacy."
)


def main() -> None:
    # Gate guard: one line, at most 25 words and 200 characters.
    assert "\n" not in LINE and len(LINE.split()) <= 25 and len(LINE) <= 200
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
