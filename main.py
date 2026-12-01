#!/usr/bin/env python3
"""Write one museum wall card to /output/entry.txt.

The whole program is one fixed string written to one file, so repeated
runs agree byte for byte. The placard is 259 characters, inside the
contest's 1-280 gate. It is a single sentence in the flat voice of a
curatorial label, it names a real 2026 object and its daily habits
with concrete numbers, and the last clause quietly flips the meaning
of the ritual it describes.
"""

import os

# A year-3026 wall card for a 2026 rice cooker: one button, an
# 11-hour keep-warm light, twice a day, still called cooking from
# scratch by the people who pressed the button.
PLACARD = (
    "Rice cooker, 2026. A lidded electric pot in which a household "
    "cooked its daily rice by pressing a single button and waiting, "
    "its keep-warm light glowing for 11 hours a day, a ritual its "
    "owners performed twice a day and still described as cooking "
    "from scratch."
)

# Character gate published in the competition rules.
LOWEST, HIGHEST = 1, 280


def main() -> None:
    size = len(PLACARD)
    if not LOWEST <= size <= HIGHEST:
        raise ValueError(f"entry is {size} characters, outside 1-280")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(PLACARD)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != PLACARD:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
