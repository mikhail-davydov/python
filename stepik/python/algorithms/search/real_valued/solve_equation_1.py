from math import log2


def func(x: float) -> float:
    return 2 ** x + x ** 0.5


def solve_equation(a: float):
    low, high = 0, log2(a)
    epsilon = 1e-6

    while high - low >= epsilon:
        mid = (low + high) / 2
        target = func(mid)

        if target == a:
            return mid
        if target < a:
            low = mid
        else:
            high = mid

    return low


if __name__ == '__main__':
    print(solve_equation(10.0))
    print(solve_equation(15.5))
    print(solve_equation(1.0))

# alt
from math import sqrt


def solve_equation(a):
    left = 0
    right = 1
    while 2 ** right + sqrt(right) < a:
        left = right
        right = left * 2
    ep = 0.000001

    while right - left > ep:
        middle = left + (right - left) / 2

        if 2 ** middle + sqrt(middle) < a:
            left = middle
        else:
            right = middle

    return right


# alt
def solve_equation(a):
    left, right = 0, 34

    for _ in range(100):
        middle = (left + right) / 2

        if func(middle) < a:
            left = middle
        else:
            right = middle

    return left
