import math
from itertools import pairwise


def get_divisors(n: int):
    divs = set()
    limit = int(math.isqrt(n))  # целая часть квадратного корня
    for d in range(1, limit + 1):
        if n % d == 0:
            divs.add(d)
            divs.add(n // d)  # парный делитель
    return sorted(divs)


def min_difference(num: int) -> int:
    divisors = get_divisors(num)
    return min(map(lambda x: x[1] - x[0], pairwise(divisors)))


if __name__ == '__main__':
    print(min_difference(18))
    print(min_difference(15))
    print(min_difference(25))
    print(min_difference(13))


# alt
def min_difference(n):
    min_diff = float('inf')
    prev_num = 1
    for num in range(2, n // 2 + 1):
        if n % num == 0:
            cur_diff = num - prev_num
            min_diff = min(min_diff, cur_diff)
            prev_num = num
    return min(min_diff, n - prev_num)
