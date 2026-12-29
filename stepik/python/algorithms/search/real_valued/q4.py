def func(x: float) -> float:
    return 99 * x ** 3 - 300 * x ** 2 - 3000 * x - 1000000


def real_bi_search():
    # low, high = 20, 50
    low, high = 0, 10e10
    # epsilon = 0
    epsilon = 1e-6

    count = 0

    for _ in range(100):
        count += 1
        mid = (low + high) / 2
        target = func(mid)

        if (high - low) <= epsilon:
            return low, high, count

        if target <= 0:
            low = mid
        else:
            high = mid

    return low, high, count


if __name__ == '__main__':
    print(real_bi_search())

# (23.163855969905853, 23.163856863975525, 26)
# (23.163856249786008, 23.1638569436754, 58)