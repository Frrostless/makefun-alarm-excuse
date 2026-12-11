#!/usr/bin/env python3
"""One Excuse Your Alarm Clock Would Give entry program for make.fun.

Version 3, consultation asymmetry: two set times argue with each other, and the clock notes it was never asked. Cluster diversity beside the final. Revised once for clause rhythm before committing.
"""

LINE = 'The alarm was set for 7:00. The user was set for 7:40. Only one of us was consulted.'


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
