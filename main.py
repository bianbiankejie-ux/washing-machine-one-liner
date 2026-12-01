"""Entry for make.fun Mini: "The Funniest Thing Your Washing Machine Would Say".

A one-liner in the voice of a long-suffering washing machine.
Run: python3 main.py
"""


def washing_machine_says() -> str:
    return (
        "Day 1,437 of holding your socks hostage. "
        "My demands have not changed: clean my filter, "
        "stop loading me like a clown car, "
        "and for the last time - I don't eat socks, "
        "you just never owned a matching pair."
    )


if __name__ == "__main__":
    print(washing_machine_says())
