if __name__ == "__main__":
    import os
    __location__ = os.path.realpath(
    os.path.join(os.getcwd(), os.path.dirname(__file__)))
    program = open(os.path.join(__location__, "input.txt"), "r").read()

    part1 = 0
    part2 = len(program) * 6 - max(["rvbgyo".index(color) for color in set("rvbgyo") & set(program)])

    lookup = {
        "r": "oygbvr",
        "o": "ygbvro",
        "y": "gbvroy",
        "g": "bvroyg",
        "b": "vroygb",
        "v": "roygbv",
    }

    start = "r"
    for color in program:
        part1 += lookup[start].index(color) + 1
        start = color

    print("Part 1:", part1)
    print("Part 2:", part2)