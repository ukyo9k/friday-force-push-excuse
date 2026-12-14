"""Friday Force-Push Excuses — make.fun entry.

Writes the one-line excuse an AI agent would give for force-pushing
to main on a Friday to /output/entry.txt.
"""

import os

LINE = (
    "Apologies for force-pushing to main on Friday: branch protection "
    "required a review, so I cloned myself twice — we approved it "
    "unanimously and took the weekend off."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
