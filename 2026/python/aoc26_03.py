"""Third Day"""

from inputs import load_input


def part1(instructions: list[str]) -> int:
    """Count tree squares"""
    total = 0
    trees = {}
    for y, row in enumerate(instructions):
        for x, lot in enumerate(row):
            if lot == "#":
                trees[(x,y)] = None
    for topleft in trees:
        for topright in trees:
            if topleft == topright:
                continue
            if topleft[1] != topright[1]:
                continue
            size = topright[0]-topleft[0]
            if (topleft[0],topleft[1]+size) in trees and (topright[0], topright[1]+size) in trees:
                total += 1
    return total//2


def part2(instructions: list[str]) -> int:
    return -1


if __name__ == "__main__":
    INPUT = load_input(3).strip().splitlines()

    print("Part 1: ")
    print(part1(INPUT))
    #TESTINPUT = ["#...#",".....",".....",".....","#...#"]
    #print(part1(TESTINPUT))

    print("Part 2: ")
    print(part2(INPUT))
