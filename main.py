"""The Funniest Gym Excuse — make.fun entry.

Writes one line, the funniest excuse for skipping the gym today,
to /output/entry.txt. The grader checks the file is UTF-8 text of
1 to 200 characters, not only whitespace.
"""

import os

LINE = (
    "Skipping the gym today \u2014 my legs are still sore from the workout "
    "I did in my head last night, so I'm taking a rest day to recover."
)


def main() -> None:
    # Gate guard: the entry must be 1 to 200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line is only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
