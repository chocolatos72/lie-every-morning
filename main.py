#!/usr/bin/env python3
"""One Sentence: The Lie You Tell Yourself Every Morning.

Writes the morning lie to entry.txt inside
$MAKEFUN_OUTPUT_DIR, or /output when that is not set.
"""

import os

# Morning-me promises an early night; night-me breaks it
# for both of them, every single night. The betrayal is
# the joke: one person, two accomplices. 87 characters,
# inside the 1-240 character gate.
LINE = "Every morning I tell myself I'll sleep early tonight, and every night I betray us both."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
