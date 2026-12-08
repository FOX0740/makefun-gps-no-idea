"""Entry for make.fun: The GPS Has No Idea Where You Are.

Writes one joke line, spoken in the voice of a GPS unit to a driver
who is completely lost, to /output/entry.txt and prints it.
"""

import os

ENTRY = "You have arrived at your destination. It is a lake. Please do not ask me how we got here."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read-back verification: the gate requires 1-200 characters,
    # not only white space.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert 1 <= len(written) <= 200, "entry length outside 1-200 gate"
    assert written.strip(), "entry is only white space"
    print(ENTRY)


if __name__ == "__main__":
    main()
