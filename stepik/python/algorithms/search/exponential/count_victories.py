def count_victories(power: int) -> int:
    def total_power(k: int) -> int:
        return k * (k + 1) * (2 * k + 1) // 6

    low, high = 0, 1
    while total_power(high) <= power:
        high *= 2

    while low + 1 < high:
        mid = (low + high) // 2
        if total_power(mid) <= power:
            low = mid
        else:
            high = mid

    return low


if __name__ == '__main__':
    print(count_victories(14))  # 14 - 1 - 4 - 9 = 0
    print(count_victories(10))  # 10 - 1 - 4 = 5
    print(count_victories(1))  # 1 - 1 = 0


# alt
def sum_of_squares(n):
    return n * (n + 1) * (2 * n + 1) // 6


def count_victories(power):
    right = 1
    rivals = -1

    while sum_of_squares(right) <= power:
        right *= 2

    left = right // 2

    while left <= right:
        middle = (left + right) // 2
        if sum_of_squares(middle) <= power:
            rivals = middle
            left = middle + 1
        else:
            right = middle - 1

    return rivals
