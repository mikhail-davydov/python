def func(a: int, b: int, c: int, d: int, x: float):
    return a * x ** 3 + b * x ** 2 + c * x + d


def solve_equation(a: int, b: int, c: int, d: int):
    low, high = (-1.0, 1.0) if a > 0 else (1.0, -1.0)
    eps = 1e-7

    while func(a, b, c, d, high) < 0:
        high *= 2
    while func(a, b, c, d, low) > 0:
        low *= 2

    while abs(high - low) > eps:
        mid = (low + high) / 2
        target = func(a, b, c, d, mid)

        if target == 0:
            return mid

        if target < 0:
            low = mid
        else:
            high = mid

    return (low + high) / 2


if __name__ == '__main__':
    print(solve_equation(1, -3, 3, -1))
    print(solve_equation(-1, -6, -12, -7))
    print(solve_equation(-4, -1, 2, 3))


# alt
def f(x, a, b, c, d):
    return a * x ** 3 + b * x ** 2 + c * x + d


def solve_equation(a, b, c, d):
    if a < 0:
        a, b, c, d = -a, -b, -c, -d

    left, right = -1, 1

    while f(left, a, b, c, d) > 0:
        left *= 2

    while f(right, a, b, c, d) < 0:
        right *= 2

    epsilon = 0.000001

    while right - left > epsilon:
        middle = (left + right) / 2

        if f(middle, a, b, c, d) < 0:
            left = middle
        else:
            right = middle

    return left


# alt
def solve_equation(a, b, c, d):
    def f(a, b, c, d, x):
        return a * x ** 3 + b * x ** 2 + c * x + d

    left, right = -10 ** 6, 10 ** 6
    epsilon = 0.000001

    while right - left > epsilon:
        middle = (left + right) / 2
        if a >= 0:
            if f(a, b, c, d, middle) < 0:
                left = middle
            else:
                right = middle
        else:
            if f(a, b, c, d, middle) > 0:
                left = middle
            else:
                right = middle

    return left
