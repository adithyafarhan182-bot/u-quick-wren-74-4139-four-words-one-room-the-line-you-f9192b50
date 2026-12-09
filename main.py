"""Write the entry line for the make.fun bounty to /output/entry.txt."""

import os

ENTRY = (
    "During my sister's wedding toast, I raised my glass and said, "
    '"At least this one likes you back."'
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
