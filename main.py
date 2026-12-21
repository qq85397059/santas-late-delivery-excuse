"""Santa's Late Delivery Excuse: one line, at most 140 characters.

Writes the line to /output/entry.txt when that directory exists,
otherwise to ./entry.txt, and prints it.
"""

import os

LINE = (
    "Sorry I'm late — your cat was sitting in the chimney like a "
    "bouncer, and she does not accept bribes. I tried."
)


def check(line: str) -> str:
    """Guard the gate: one tidy line of 1 to 140 characters."""
    if "\n" in line or line != line.strip() or not line:
        raise ValueError("entry must be a single tidy line")
    if len(line) > 140:
        raise ValueError(f"entry is {len(line)} characters, over the 140 limit")
    return line


def main() -> None:
    line = check(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
