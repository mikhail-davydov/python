def avg_values(nums: list[int]) -> list[float]:
    result: list[float] = []

    for i, num in enumerate(nums, 1):
        result_element = sum(nums[:i]) / i
        result.append(result_element)

    return result


if __name__ == '__main__':
    print(avg_values([10, 20, 30, 40, 50]))
    print(avg_values([1, 1, 1, 1, 1]))
    print(avg_values([]))

# alt

from itertools import accumulate
from operator import truediv


def average_value(nums: list[int]) -> list[float]:
    return list(map(truediv, accumulate(nums), range(1, len(nums) + 1)))
