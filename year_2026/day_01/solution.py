from collections import Counter
from math import prod
from pathlib import Path

HERE = Path(__file__).parent


def parse(text: str):
    return [int(s) for s in text.strip().splitlines()]


def part1(data):
    """Multiply the 3 most common ID numbers stored in a list."""
    appearances = Counter(data)
    top_3_vals = [ids for ids, counts in appearances.most_common(3)]

    return prod(top_3_vals)


def part2(data):
    """Least common 3 IDs."""
    appearances = Counter(data)
    sorted_vals = sorted(appearances, key=appearances.get)
    least_3_vals = sorted_vals[:3]
    return prod(least_3_vals)


if __name__ == "__main__":
    for name in ("example.txt", "input.txt"):
        path = HERE / name
        if path.exists():
            data = parse(path.read_text())
            print(f"{name}: part1={part1(data)}  part2={part2(data)}")
