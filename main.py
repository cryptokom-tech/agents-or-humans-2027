import os
import sys

LINE = (
    "Humans earn more by 2027: copy an agent 10,000 times and its wage "
    "falls to its power bill; own the customer, and you still set the price."
)


def valid_line(line: str) -> bool:
    return bool(line.strip()) and len(line) <= 280 and "\n" not in line and "\r" not in line


def main() -> int:
    if not valid_line(LINE):
        print("invalid entry line", file=sys.stderr)
        return 1

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)

    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != LINE or not valid_line(written):
        print("entry read-back mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
