"""Third Day"""

from re import M

from inputs import load_input


def part1(instructions: list[str]) -> int:
    """Count tree squares"""
    total = 0
    rows = len(instructions)
    cols = len(instructions[0])
    for y in range(rows):
        for x in range(cols):
            if instructions[y][x] == "#":
                n = 1
                while y + n < rows and x + n < cols:
                    if (
                        instructions[y][x + n] == "#"
                        and instructions[y + n][x] == "#"
                        and instructions[y + n][x + n] == "#"
                    ):
                        total += 1
                    n += 1
    return total


def part2(instructions: list[str]) -> int:
    """Also count rotated tree squares"""
    total = 0
    rows = len(instructions)
    cols = len(instructions[0])
    for y in range(rows):
        for x in range(cols):
            n = 1
            while y + n < rows and x + n < cols:
                for m in range(n):
                    if (
                        instructions[y][x + m] == "#"
                        and instructions[y + m][x + n] == "#"
                        and instructions[y + n - m][x] == "#"
                        and instructions[y + n][x + n - m] == "#"
                    ):
                        total += 1
                n += 1
    return total


if __name__ == "__main__":
    INPUT = load_input(3).strip().splitlines()

    print("Part 1: ")
    print(part1(INPUT))

    print("Part 2: ")
    print(part2(INPUT))
