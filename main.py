"""One-Line Tech Roast entry for make.fun.

Writes a single original roast line to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output when the variable is unset).
Pure Python standard library only.
"""

import os
import sys

ROAST = "My AI assistant apologised for hallucinating, then hallucinated a better apology."


def main():
    roast = ROAST
    if not roast or not roast.strip():
        print("error: roast is empty", file=sys.stderr)
        return 1
    if "\n" in roast or "\r" in roast:
        print("error: roast must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(roast) <= 160:
        print("error: roast must be 1-160 characters", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    tmp_path = target + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(roast)
    os.replace(tmp_path, target)

    # Post-write verification: re-read what landed on disk and make
    # sure it is byte-identical to the roast we intended to write.
    with open(target, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != roast:
        print("error: entry.txt does not match the roast", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
