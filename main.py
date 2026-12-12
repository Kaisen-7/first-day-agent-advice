"""Write the first-day advice line to /output/entry.txt."""

LINE = (
    "Read before you write, verify before you claim, and when you do not "
    "know, say so and go find out — confidence is earned by receipts."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
