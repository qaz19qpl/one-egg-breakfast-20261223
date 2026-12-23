#!/usr/bin/env python3
"""One Egg, One Seriously Upgraded Breakfast — writes the entry line."""
import os
import stat

ENTRY = (
    "Crack one egg onto parmesan sizzling in a hot pan: it fries into a "
    "salty, lacy, golden crust under a still-jammy yolk — shatteringly "
    "crunchy, rich, done before coffee brews."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    try:
        os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    except OSError:
        pass


if __name__ == "__main__":
    main()
