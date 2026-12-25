"""One Percent, One Last Line.

Writes the dying smartphone's final line to /output/entry.txt and
prints it. The gate wants UTF-8 text of 1 to 159 characters.
"""

import os

LINE = (
    "At 1%, stop shaking me like a Magic 8 Ball. "
    "Outlook: not good. The answer was always 'charger.'"
)


def main():
    # Keep the entry inside the 1-159 character gate before writing.
    assert 1 <= len(LINE) <= 159, len(LINE)
    assert LINE.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
