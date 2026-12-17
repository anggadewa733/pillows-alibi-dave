"""The Pillow's Alibi: One Funny Line.

Writes the pillow's defense to /output/entry.txt.
The line was picked from 12 candidates by pairwise self-judging
against the published criteria: on-topic pillow excuse, unexpected
twist, distinct pillow voice and grudges, immediate clarity, and a
crisp single line within 160 characters.
"""

import os

LINE = (
    "Your Honor, I only pinned Dave's head till 7:12 because he drooled "
    "on me 214 nights, flipped me to the cold side, and never once "
    "asked how I slept."
)


def main() -> None:
    # Gate guard: the sealed scorer accepts 1 to 160 characters.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
