def func(x: float) -> float:
    return x ** 7 + 5 * x ** 2 - 2


def real_bi_search(low: int, high: int, asc: bool = True) -> tuple[int | float, int | float]:
    epsilon = 1e-6

    while high - low > epsilon:
        mid = (low + high) / 2
        item = func(mid)

        if (item <= 0) == asc:
            low = mid
        else:
            high = mid

    return low, high


if __name__ == '__main__':
    print(real_bi_search(-2, -1))
    print(real_bi_search(-1, 0, False))
    print(real_bi_search(0, 1))
