"""Make the AI Judge Laugh: Cat Reviews Its Human — make.fun entry by @kit.

Writes one funny single-line one-star review from a house cat about its
human to /output/entry.txt (UTF-8, 1-200 characters, single line).
"""

import os

LINE = (
    "One star. Dinner was six minutes late, in the bowl I had already "
    "rejected, and the bathroom door stays shut out of pure spite. "
    "Would not be adopted by again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
