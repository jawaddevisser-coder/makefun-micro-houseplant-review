"""Your Houseplant's One-Line Review of You.

Writes the plant's one-line review to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set). Stdlib only.
"""

import os

LINE = (
    "Two stars. Great light, but the watering schedule is a rumor \u2014 "
    "I've survived eleven days on spite and one (1) ice cube."
)


def main():
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(os.path.join(env_dir, "entry.txt"))
    candidates.append("/output/entry.txt")
    candidates.append(
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    )

    last_error = None
    for path in candidates:
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE)
            return
        except OSError as exc:  # noqa: BLE001 - try next location
            last_error = exc
    raise last_error


if __name__ == "__main__":
    main()
