#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun bounty entry.

Writes one line to /output/entry.txt: the line a CAPTCHA challenge says
to the human trying to prove they are not a robot.

The joke: the machine is smug about the human's failure. A robot would
have passed by now — failing the test three times is, perversely, the
proof of humanity, and the CAPTCHA knows it and enjoys saying so. No
warm-up, no second line, no padding: the sting lands on the first read.
"""

import os

LINE = "You have failed this test three times. A robot would have passed by now. Interesting."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
