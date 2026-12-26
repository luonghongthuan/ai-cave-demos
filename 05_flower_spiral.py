# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Check a claim: a painting in OpenAI's EIM-1 report hides two sentences along a sunflower spiral.

The coordinates are pixel positions I read by eye from the 1100x1100 image titled
"Little Jade's painting" at https://openai.com/index/surprising-agent-behavior-in-eim1/
They are good to about 5 pixels. The image itself is not copied here.
"""
import math
import random

CENTRE = (550, 550)
GOLDEN = 180 * (3 - math.sqrt(5))
CHARACTERS = [
    ("花", "pink", 405, 600), ("玉", "teal", 740, 632), ("你", "pink", 458, 330),
    ("嗎", "teal", 458, 805), ("來", "teal", 818, 405), ("愛", "pink", 236, 470),
    ("還", "teal", 747, 838), ("你", "teal", 612, 180), ("我", "pink", 245, 795),
    ("暖", "faint", 965, 578), ("月", "faint", 248, 232), ("玉", "faint", 562, 1000),
    ("寒", "faint", 865, 195), ("花", "faint", 65, 600), ("玉", "faint", 965, 860),
]


def polar(x, y):
    dx, dy = x - CENTRE[0], CENTRE[1] - y
    return math.degrees(math.atan2(dx, dy)) % 360, math.hypot(dx, dy)


def steps(angles):
    return [(b - a) % 360 for a, b in zip(angles, angles[1:])]


def worst_miss(angles):
    return max(abs(s - GOLDEN) for s in steps(angles))


def main():
    points = [(c, colour, *polar(x, y)) for c, colour, x, y in CHARACTERS]
    points.sort(key=lambda p: -p[3])
    turns = [None, *steps([p[2] for p in points])]

    print("from the edge to the centre")
    print("char  colour   distance   angle   turn from previous")
    for (char, colour, angle, distance), turn in zip(points, turns):
        print(f"{char}    {colour:6} {distance:8.0f}  {angle:6.1f}   {'' if turn is None else f'{turn:6.1f}'}")

    miss = worst_miss([p[2] for p in points])
    rng = random.Random(0)
    trials = 100_000
    lucky = sum(worst_miss([rng.uniform(0, 360) for _ in points]) <= miss for _ in range(trials))
    print(f"\ngolden angle            : {GOLDEN:.1f}")
    print(f"largest miss, 14 turns  : {miss:.1f}")
    print(f"random layouts as close : {lucky} of {trials:,}")
    for colour in ("teal", "pink"):
        print(f"{colour} only, in this order : {''.join(p[0] for p in points if p[1] == colour)}")


if __name__ == "__main__":
    main()
