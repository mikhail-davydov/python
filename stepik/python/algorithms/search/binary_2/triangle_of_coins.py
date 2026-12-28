import math


def triangle_of_coins(n: int) -> int:
    # k(k + 1) / 2 <= n  <=>  (2k + 1)^2 <= 8n + 1
    return (math.isqrt(8 * n + 1) - 1) // 2


if __name__ == '__main__':
    print(triangle_of_coins(3))
    print(triangle_of_coins(5))
    print(triangle_of_coins(6))
    print(triangle_of_coins(9))


# alt
def triangle_of_coins(n):
    left, right = 1, n

    while left <= right:
        middle = (left + right) // 2
        sum_mid = middle * (middle + 1) // 2

        if sum_mid == n:
            return middle
        elif sum_mid < n:
            left = middle + 1
        else:
            right = middle - 1

    return right


# alt
def triangle_of_coins(n: int) -> int:
    D = 1 + 8 * n
    return int((-1 + D ** 0.5) // 2)
