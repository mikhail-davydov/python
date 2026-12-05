import math


def solve(a: int, b: int, c: int) -> set[int | float]:
    d = b ** 2 - 4 * a * c
    if d < 0:
        return set()
    return {
        (-b + x * math.sqrt(d)) / (2 * a)
        for x in (1, -1)
    }


if __name__ == '__main__':
    print(solve(1, -5, 6))
