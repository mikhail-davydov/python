def max_consecutive_ones(nums: list[int]) -> int:
    count = 0
    current = 0

    for i, num in enumerate(nums):
        if num == 1:
            current += 1
        if num == 0 or i == len(nums) - 1:
            count = max(current, count)
            current = 0

    return count


if __name__ == '__main__':
    print(max_consecutive_ones([1, 1, 0, 1, 1, 1]))
    print(max_consecutive_ones([1, 0, 1, 1, 0, 1]))
    print(max_consecutive_ones([1, 1, 1, 1, 1, 1]))
    print(max_consecutive_ones([0, 0, 0, 0]))

# alt
from itertools import groupby


def max_consecutive_ones(nums):
    return max(map(lambda x: sum(x[1]), groupby(nums, key=lambda x: x == 1)))
