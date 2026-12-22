def max_nearby_product(nums: list[int]) -> int:
    max_product = nums[0] * nums[1]

    for i in range(1, len(nums) - 1):
        current_product = nums[i] * nums[i + 1]
        max_product = max(current_product, max_product)

    return max_product


if __name__ == '__main__':
    print(max_nearby_product([3, 1, 6, 4, -2, -7]))  # 6 и 4
    print(max_nearby_product([-4, 7, 5, 2, 1, 2, -22]))  # 5 и 7
    print(max_nearby_product([0, -1, 1, 24, 1, 8, 10, -4]))  # 8 и 10
    print(max_nearby_product([1, 1, 1, 1, 1]))  # 1 и 1


# alt
from itertools import pairwise, starmap
from operator import mul


def max_nearby_product(nums):
    pairs = pairwise(nums)
    mul_pairs = starmap(mul, pairs)
    return max(mul_pairs)
