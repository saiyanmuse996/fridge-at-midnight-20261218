"""The fridge at midnight: one entry, written verbatim for the blind judge."""

import os

ENTRY = 'At midnight the fridge and I have an understanding: it pretends the cake is for tomorrow, and I pretend I only came for the water beside it.'

assert 1 <= len(ENTRY) <= 280, len(ENTRY)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
