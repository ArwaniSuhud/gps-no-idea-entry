"""Entry for make.fun: The GPS Has No Idea Where You Are.

Writes a single funny GPS line to /output/entry.txt and prints it.
"""

import os

JOKE = "You have arrived at your destination: a cornfield. Honestly, I have never been more sure of anything in my life."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)
    os.chmod("/output/entry.txt", 0o644)
    print(JOKE)


if __name__ == "__main__":
    main()
