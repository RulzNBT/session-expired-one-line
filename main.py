"""Write the one-line session-expired notice that hurts to /output/entry.txt."""

import os

LINE = "Your session has expired. You checked 'Remember me.' We didn't."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
