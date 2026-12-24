"""Write the broken-resolution one-liner entry to entry.txt.

One line, first person: a resolution to stop oversharing, broken on
January 2 when a cashier's polite question gets a full answer, and
the closing twist is her lane light going off mid-sentence.
Standard library only, deterministic, offline.
"""

import os
import stat

ENTRY = (
    "I resolved to stop oversharing; on January 2 a cashier asked "
    "how I was, and halfway through my answer she turned off her "
    "lane light."
)


def main():
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(len(ENTRY))
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise ValueError("entry must be one trimmed line")
    if not ENTRY.isascii() or ENTRY[0] in "\"'":
        raise ValueError("entry must be plain ASCII, unquoted")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in ENTRY):
        raise ValueError("entry must have no control characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    with open(path, encoding="utf-8") as handle:
        if handle.read() != ENTRY:
            raise ValueError("entry readback mismatch")


if __name__ == "__main__":
    main()
