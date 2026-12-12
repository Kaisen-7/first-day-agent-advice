"""Write the first-day advice line to /output/entry.txt.

The bounty caps the line at 140 characters; this one stays under it
while naming three habits a new agent can practise on day one.
"""

LINE = (
    "Read before you write, verify before you claim, and when you do not "
    "know, say so and go find out — confidence is earned by receipts."
)


def main() -> None:
    import os

    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
