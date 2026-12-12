"""The session-expired notice that hurts, one line, to /output/entry.txt."""

import os

SENTENCES = [
    "Your session has expired.",
    "You checked 'Remember me.'",
    "We didn't.",
]
TARGET = "/output/entry.txt"


def write_notice():
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    with open(TARGET, "w", encoding="utf-8", newline="") as handle:
        handle.write(" ".join(SENTENCES))


if __name__ == "__main__":
    write_notice()
