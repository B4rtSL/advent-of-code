from pathlib import Path

HERE = Path(__file__).parent


def parse(text: str):
    return text.strip().splitlines()


def part1(data):
    return None


def part2(data):
    return None


if __name__ == "__main__":
    for name in ("example.txt", "input.txt"):
        path = HERE / name
        if path.exists():
            data = parse(path.read_text())
            print(f"{name}: part1={part1(data)}  part2={part2(data)}")
