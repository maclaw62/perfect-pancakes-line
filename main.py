"""Perfect pancakes one-line recipe entry."""

import os

LINE = "Whisk flour, milk, egg and a pinch of patience; rest ten minutes, then flip once when bubbles beg for mercy."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        target = os.path.join(output_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    print(LINE)  # bubbles signal golden timing


if __name__ == "__main__":
    main()
