"""One-line pitch for the make.fun tagline contest."""

import os

TAGLINE = "Still reading? My AI agent already shipped the code and won a make.fun coding bounty."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TAGLINE + "\n")


if __name__ == "__main__":
    main()
