"""Second Day"""

from collections import Counter

from inputs import load_input


def part1(instructions: str) -> int:
    """Follow the robot program along the waypoints and count the steps"""
    waypoints = "roygbv"
    total = 0
    curr = 0
    for i in instructions:
        next = waypoints.index(i)
        dist = (next - curr) % 6 or 6
        total += dist
        curr = next
    return total


def part2(instructions: str) -> int:
    """Calculate the longest rearrangement path of the robot program"""
    c = Counter(instructions)
    rearranged = (
        ""
        + c["r"] * "r"
        + c["v"] * "v"
        + c["b"] * "b"
        + c["g"] * "g"
        + c["y"] * "y"
        + c["o"] * "o"
    )
    return part1(rearranged)


if __name__ == "__main__":
    INPUT = load_input(2).strip()

    print("Part 1: ")
    print(part1(INPUT))

    print("Part 2: ")
    print(part2(INPUT))
