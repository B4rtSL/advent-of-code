from pathlib import Path
from collections import Counter

HERE = Path(__file__).parent


def parse(text: str):
    return text.strip().splitlines()


def part1(data):
    """
    Multiply the 3 most common ID numbers stored in a list.
    """
    
    appearances = Counter(data)
    top_3_vals = []
    for i in appearances.most_common(3):
        top_3_vals.append(int(i[0]))

    return top_3_vals[0] * top_3_vals[1] * top_3_vals[2]


def part2(data):
    return None


if __name__ == "__main__":
    for name in ("example.txt", "input.txt"):
        path = HERE / name
        if path.exists():
            data = parse(path.read_text())
            print(f"{name}: part1={part1(data)}  part2={part2(data)}")
