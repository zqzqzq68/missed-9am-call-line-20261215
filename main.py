"""Write one excuse for missing a 9 AM call to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry I missed the 9 AM call — I was locked out in slippers, "
    "coffee in hand, negotiating with my own front door."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
