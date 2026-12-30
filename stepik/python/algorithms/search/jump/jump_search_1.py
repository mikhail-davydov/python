def jump_search(nums: list[int], target: int) -> int:
    n = len(nums)

    if n == 0:
        return -1

    block_size = floor(sqrt(n))
    left, right = 0, block_size - 1

    while nums[right] > target and left < n:
        left = right + 1
        right = min(n - 1, right + block_size)

    for i in range(left, right + 1):
        if nums[i] == target:
            return i

    return -1


if __name__ == '__main__':
    print(jump_search([10, 8, 6, 4, 2], 6))
    print(jump_search([10, 10, 8, 6, 6, 6, 4, 2, 2], 6))
    print(jump_search([10, 10, 8, 6, 6, 6, 4, 2, 2], 1))

# alt
from math import sqrt, floor


def jump_search(nums, target):
    n = len(nums)
    block_size = floor(sqrt(n))
    left, right = 0, block_size - 1

    while nums[right] > target:
        left = right + 1
        right = min(right + block_size, n - 1)

        if left >= n:
            return -1

    for i in range(left, right + 1):
        if nums[i] == target:
            return i

    return -1
