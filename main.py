"""Write the one-line commit message entry to /output/entry.txt."""

import os

ENTRY = "refactor: no behavior change, just 214 files in new outfits; LGTM?"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
