from collections import Counter
from functools import reduce
from operator import mul

if __name__ == "__main__":
    import os
    __location__ = os.path.realpath(
    os.path.join(os.getcwd(), os.path.dirname(__file__)))
    data = open(os.path.join(__location__, "input.txt"), "r").read()
    numbers = [int(x) for x in data.splitlines()]

    number_count: Counter[int] = Counter()

    for number in numbers:
        number_count[number] += 1

    sorted_by_frequency = [number for number, _ in number_count.most_common()]

    print("Part 1:", reduce(mul, sorted_by_frequency[-3:], 1))
    print("Part 2:", reduce(mul, sorted_by_frequency[:3], 1))