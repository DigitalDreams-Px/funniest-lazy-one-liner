#!/usr/bin/env python3
"""Write the funniest lazy one-liner to the make.fun output file.

Stdlib only. Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt,
falling back to /output/entry.txt when the env var is unset.
"""

import os

# Final: shorter, punchier - the laziness IS the punchline.
# (Revised from v1: "I'm not lazy, I'm just running on energy-saving
# mode - permanently." - too wordy, joke landed softly.)
ONE_LINER = "My five-year plan is a nap, and I'm ahead of schedule."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ONE_LINER + "\n")


if __name__ == "__main__":
    main()
