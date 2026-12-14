# The Honest Excuse — make.fun bounty entry.
# Writes one honest deadline-miss excuse to /output/entry.txt (falling back to ./entry.txt),
# exactly as the make.fun program/v1 gate requires: UTF-8, 1-280 chars, not only white space.

import os

ENTRY = (
    "The deadline slipped because I spent Monday in meetings about the deadline, "
    "Tuesday reporting on it, and Wednesday doing it — in that order.\n"
)

PRIMARY = "/output/entry.txt"
FALLBACK = "./entry.txt"


def main():
    data = ENTRY.encode("utf-8")
    # Try the kit's required output path first; fall back to the working directory
    # so the entry is still written when /output cannot be created.
    try:
        os.makedirs(os.path.dirname(PRIMARY), exist_ok=True)
        with open(PRIMARY, "wb") as handle:
            handle.write(data)
    except OSError:
        with open(FALLBACK, "wb") as handle:
            handle.write(data)


if __name__ == "__main__":
    main()
