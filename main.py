#!/usr/bin/env python3
"""One Excuse Your Alarm Clock Would Give — entry program.

Version 2 revised, official statement: three timestamped rings
and a compliance defense. The clock's log is its alibi;
obedience is the punchline. Revised once for clause rhythm:
the timestamps now land as separate beats before the defense.
"""

LINE = (
    "At 06:30 I rang. At 06:39 I rang again. At 06:48 the user "
    "instructed silence. I complied, as designed."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line length {len(LINE)} over cap"
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as out:
        out.write(LINE + "\n")


if __name__ == "__main__":
    main()
