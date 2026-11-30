"""One Funny Line - a single original one-liner.

Prints the line to stdout and also writes it to /output/entry.txt,
the path the make.fun program/v1 harness reads. Fully deterministic:
the same line, byte for byte, on every run.
"""

import os

LINE = "I asked AI to write my dating profile. It called me 'low-maintenance, high-latency' \u2014 the most accurate roast I've ever paid for monthly."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
