type Number = int | float


def func(x) -> Number:
    return -x ** 3 - 2 * x - 1


def real_bi_search() -> tuple[Number, Number]:
    low, high = -1, 0
    epsilon = 1e-6

    while (high - low) > epsilon:
        mid = (low + high) / 2
        value = func(mid)

        if value > 0:
            low = mid
        else:
            high = mid

    return low, high


if __name__ == '__main__':
    print(real_bi_search())
