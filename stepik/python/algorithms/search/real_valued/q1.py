type Number = int | float


def func(x) -> Number:
    return 2 * x ** 5 + x - 5


def real_bi_search() -> tuple[Number, Number]:
    low, high = 1, 2
    epsilon = 1e-6

    while (high - low) > epsilon:
        mid = (low + high) / 2
        value = func(mid)

        if value >= 0:
            high = mid
        else:
            low = mid

    return low, high


if __name__ == '__main__':
    print(real_bi_search())
