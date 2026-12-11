#!/usr/bin/env python3
"""One Excuse Your Alarm Clock Would Give entry program for make.fun.

Final version, priced waiting: forty seconds of full-volume ringing against a fifty-minute snooze the user called five. The two numbers convict the user; the clock stays formal and unrepentant. Revised once for clause rhythm before committing.
"""

LINE = 'I sounded for forty seconds at full volume. The user called this "five more minutes." It was fifty.'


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
