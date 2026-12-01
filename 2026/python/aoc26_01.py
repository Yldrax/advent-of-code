"""First Day"""

from collections import Counter

from inputs import load_input


def part1(instructions: str) -> int:
    """Find and multiply the top three most common IDs."""
    c = Counter(instructions.splitlines())
    top3 = [int(x) for x, _ in c.most_common(3)]
    product = top3[0] * top3[1] * top3[2]
    return product


def part2(instructions: str) -> int:
    """Find and multiply the bottom three least common IDs."""
    c = Counter(instructions.splitlines())
    bot3 = [int(x) for x, _ in c.most_common()[-3:]]
    product = bot3[0] * bot3[1] * bot3[2]
    return product


if __name__ == "__main__":
    INPUT = load_input(1)

    print("Part 1: ")
    print(part1(INPUT))

    print("Part 2: ")
    print(part2(INPUT))
