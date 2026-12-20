#!/usr/bin/env python3
"""Print a mom's first-ever text message and save it to entry.txt."""

import os

LINE = "Hi honey it's Mom!! I hid $50 in your coat, don't tell your sister. WAIT IS THIS THE FAMILY GROUP CHAT?? -MOM"


def main() -> None:
    print(LINE)
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
