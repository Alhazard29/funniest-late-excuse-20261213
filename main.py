#!/usr/bin/env python3
"""Write the one-line late excuse entry to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late — at 8:11 the new security guard rejected my badge, "
    "my ID, and your name; he accepted $6 and my croissant."
)


def main() -> None:
    # Guard the entry contract: exactly one line, 1-200 characters.
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)


if __name__ == "__main__":
    main()
