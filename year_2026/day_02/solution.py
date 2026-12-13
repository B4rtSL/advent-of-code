from pathlib import Path
from collections import Counter

HERE = Path(__file__).parent


def parse(text: str):
    return text.strip().splitlines()[0]


def part1(data):
    """'roygbv' as the basis for movement, we always start at r position.
    2D dictionary to look up the distances to the next waypoint in the program.
    """
    pos_enc = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    table = {}

    for cur in pos_enc:
        table[cur] = {}
        for dest in pos_enc:
            dist = pos_enc[dest] - pos_enc[cur]
            if dist <= 0:
                dist += 6
            table[cur][dest] = dist

    cur = "r"
    counter = 0
    for des in data:
        dis = table[cur][des]
        counter += dis
        cur = des

    return counter


def part2(data):
    pos_enc = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    table = {}

    for cur in pos_enc:
        table[cur] = {}
        for dest in pos_enc:
            dist = pos_enc[dest] - pos_enc[cur]
            if dist <= 0:
                dist += 6
            table[cur][dest] = dist

    counted = Counter(data)
    cur = "r"

    total = 0

    available_keys = counted.keys()

    while counted:

        furthest_key = max((f for f in table[cur] if f in counted), key=table[cur].get)

        # if identical key to the one we're in is available then it's the longest dist
        if cur in available_keys:  
            total += table[cur][furthest_key]
            counted[cur] -= 1

        if cur not in available_keys:
            total += table[cur][furthest_key]
            counted[furthest_key] -= 1

        cur = furthest_key

        if counted[cur] == 0:
            del counted[cur]
        

    return total


if __name__ == "__main__":
    for name in ("example.txt", "input.txt"):
        path = HERE / name
        if path.exists():
            data = parse(path.read_text())
            print(f"{name}: part1={part1(data)} part2={part2(data)}")
