#!/usr/bin/env python3
"""Write the one-line 3-ingredient recipe entry to entry.txt.

The bounty gate reads /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
and requires UTF-8 text of 1 to 160 characters on a single line.
"""

import os

ENTRY = (
    "Roast 1 sweet potato whole at 220°C for 1 hour till it weeps caramel; "
    "split, melt in 30g butter mashed with 1 tbsp white miso: "
    "salty-sweet custard, luxury."
)


def main() -> None:
    # Guard the gate locally: one line, 1..160 characters, never blank.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 160, len(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
