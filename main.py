"""One-line recipe for the perfect pancakes."""

import os

LINE = (
    "Whisk flour, milk, egg and a pinch of patience; rest ten minutes, "
    "then flip once when bubbles beg for mercy."
)


def main() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if folder:
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # bubbles file their resignation, then you flip


if __name__ == "__main__":
    main()
