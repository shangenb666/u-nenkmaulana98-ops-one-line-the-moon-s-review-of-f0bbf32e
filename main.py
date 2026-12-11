"""One Line: The Moon's Review of Earth.

Craft: the Moon is an accomplice turned witness. It pulled Earth's tides
in silence for 4.5 billion years, then testifies with evidence: a named
man, an exact year, his verbatim words, and a timed count of what Earth
already left behind by 1972. The last clause is an accomplished fact,
not an attitude or a star rating.
"""

import os

# 137 characters / 137 bytes, inside the 140-character gate and filled
# close to the cap so every clause carries evidence, not filler.
LINE = (
    "4.5 billion years I pulled your tides in silence; in 1969 Armstrong "
    "said 'one small step,' and by 1972 you'd left 96 bags of trash on me."
)


def main() -> None:
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        # Local runs may have no writable /output; the printed line stands.
        pass


if __name__ == "__main__":
    main()
