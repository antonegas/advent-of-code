def invert(n, i):
    if n & (1 << i):
        n -= 1 << i
    else:
        n += 1 << i

    return n

def to_bin(l):
    return int(''.join(map(str, l)), 2)

def press(n, p):
    for x in p:
        n = invert(n, x)
    return n

def gauss_jordan(matrix: list[list[float]], rhs: list[float]) -> list[float]:
    """
    Given a linear equation uses Gauss-Jordan elimination to solve to system.

    algorithm: XXX
    time complexity: O(n^3)
    where:
    - n is the number of equations (the width or height of the matrix).
    why:
    - O(n) from chosing a pivot.
    - O(n^2) from going over each element in the matrix after chosing a pivot.
    reference: https://cp-algorithms.com/linear_algebra/linear-system-gauss.html#implementation

    parameters:
    - matrix: a n*n matrix of linear equations, one for each row in the matrix.
    - rhs: a list of the right hand sides of the equations.
    returns:
    - If there is one solution: a list with the solution to the equation system.
    - If there is multiple solutions: a list with the solution to the equation system where inf indicates value which may take multiple values.
    - If there is no solution: an empty list.
    """

    EPSILON = 1e-9

    a = [matrix[i] + [rhs[i]] for i in range(len(rhs))]
    n = len(rhs)
    
    where = [-1] * n
    row = 0

    for column in range(n):
        pivot = row

        for i in range(row, n):
            if abs(a[i][column]) > abs(a[pivot][column]):
                pivot = i

        if abs(a[pivot][column]) < EPSILON:
            continue

        for i in range(column, n + 1):
            a[pivot][i], a[row][i] = a[row][i], a[pivot][i]

        where[column] = row

        for i in range(n):
            if i == row:
                continue

            c = a[i][column] / a[row][column]

            for j in range(column, n + 1):
                a[i][j] -= a[row][j] * c

        row += 1

    result = [0.0] * n

    for i in range(n):
        if where[i] != -1:
            result[i] = a[where[i]][n] / a[where[i]][i]

    for i in range(n):
        s = sum([result[j] * a[i][j] for j in range(n)])

        if abs(s - a[i][n]) > EPSILON:
            return []
    
    for i in range(n):
        if where[i] != -1:
            continue
        result[i] = float("inf")
        for j in range(n):
            if abs(a[j][i]) < EPSILON:
                continue
            result[where.index(j)] = float("inf")

    return result

if __name__ == "__main__":
    from os import path
    data = open(path.join(path.dirname(__file__), "input.txt"), "r").read()

    manual = list()

    for x, *y, z in [[*x.split(" ")] for x in data.split("\n")]:
        x = tuple(reversed([1 if a == "#" else 0 for a in x[1:-1]]))
        y = tuple([tuple(map(int, a[1:-1].split(","))) for a in y])
        z = tuple([*map(int, z[1:-1].split(","))])
        manual.append((x, y, z))

    part1 = 0
    part2 = 0

    for target, options, joltages in manual:
        table = [0] * 2**len(target)
        table[0] = 1

        depth = 0

        while table[to_bin(target)] == 0:
            other = table[:]
            for n in range(2**len(target)):
                if table[n] == 0:
                    continue
                if n == 25:
                    pass

                for option in options:
                    index = press(n, option)
                    other[index] = 1

            table = other

            depth += 1

        part1 += depth

        matrix = [[0] * len(joltages) for _ in options]

        print(gauss_jordan([[]], joltages))

    print("Part 1:", part1)
    print("Part 2:", part2)