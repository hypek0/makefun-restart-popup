#!/usr/bin/env python3

"""Restart Required to Update: The Honest One-Line Popup

Writes one brutally honest popup line to /output/entry.txt:
a restart interrupts work late at night, minutes before a deadline,
and autosave has saved everything except the paragraph that mattered.
"""

import os


ENTRY = "Restart required to install updates. Autosave saved every word except the one paragraph that mattered, at 11:58 p.m., minutes before your deadline. [Restart now] [Restart now]"


def main():
    os.umask(0o022)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
