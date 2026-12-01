"""Entry for make.fun Mini: "The Funniest Thing Your Washing Machine Would Say".

Writes one short first-person line, in the voice of a long-suffering
washing machine, to /output/entry.txt (and prints it to stdout).

Run: python3 main.py
"""

import os

ENTRY = (
    "Day 1,437 of holding your socks hostage. "
    "My demands have not changed: clean my filter, "
    "stop loading me like a clown car, "
    "and for the last time - I don't eat socks, "
    "you just never owned a matching pair."
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Fallback for local runs without a writable /output.
        local_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(local_dir, exist_ok=True)
        with open(os.path.join(local_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
