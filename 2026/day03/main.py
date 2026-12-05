if __name__ == "__main__":
    import os
    __location__ = os.path.realpath(
    os.path.join(os.getcwd(), os.path.dirname(__file__)))
    tree_map = open(os.path.join(__location__, "input.txt"), "r").read().splitlines()

    part1 = 0
    part2 = 0

    trees: list[tuple[int, int]] = list()

    for x in range(len(tree_map[0])):
        for y in range(len(tree_map)):
            if tree_map[y][x] == "#":
                trees += [(x, y)]

    for x1, y1 in trees:
        for x2 in range(x1 + 1, min(len(tree_map[0]), len(tree_map) - y1 + x1)):
            x_diff = x2 - x1

            for y2 in range(y1 + 1, min(len(tree_map), len(tree_map) - x_diff, x1 + y1 + 1)):
                if tree_map[y2][x2] != "#":
                    continue

                y_diff = y2 - y1

                if tree_map[y2 + x_diff][x2 - y_diff] != "#":
                    continue
                if tree_map[y1 + x_diff][x1 - y_diff] == "#":
                    part2 += 1

            if tree_map[y1][x2] != "#":
                continue
            if tree_map[y1 + x_diff][x2] != "#":
                continue
            if tree_map[y1 + x_diff][x1] == "#":
                part1 += 1

    print("Part 1:", part1)
    print("Part 2:", part2 + part1)