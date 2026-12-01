#!/usr/bin/env python3
"""Pitch a Game in One Line — entry program.

Writes a single one-line game pitch (<= 140 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os
import stat

PITCH = (
    "Floor 13: you run a lift where each floor is a different year "
    "\u2014 deliver a 1962 love letter before doors shut, or its writer "
    "never existed."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"Wrote {len(PITCH)} characters to {path}")


if __name__ == "__main__":
    main()
