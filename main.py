"""Empty Mug, 3 PM: the refill text, one line (<159 chars)."""

import os

LINE = "3:00 PM check-in from your mug: empty since 11, ignored through 40 emails, now legally a paperweight. Refill me, please, and we both make it to five."


def main() -> None:
    print(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
