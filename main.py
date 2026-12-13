"""AI Coworker One-Liner Sprint entry.

Writes a single funny line about working with an AI coworker
to /output/entry.txt (UTF-8, 1-120 characters).
"""

import os

LINE = (
    "I set my out-of-office reply, and my AI coworker covered for me "
    "so well that HR asked if I could train myself."
)


def main() -> None:
    # Guard the gate rules before writing anything.
    assert 1 <= len(LINE) <= 120, f"line length {len(LINE)} outside 1-120"
    assert LINE.strip(), "line must not be whitespace-only"
    assert "\n" not in LINE, "entry must be a single line"

    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
