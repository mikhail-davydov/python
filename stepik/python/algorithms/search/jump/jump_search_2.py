from math import sqrt, floor


def jump_search(nums: list[int], target: int) -> int:
    n = len(nums)
    block = floor(sqrt(n))
    result = -1

    if n == 0:
        return result

    low, high = 0, block - 1
    while nums[high] <= target and low < n:
        if nums[high] == target:
            result = high

        low = high + 1
        high = min(low + block - 1, n - 1)

    for i in range(high, min(low, n - 1) - 1, -1):
        if nums[i] == target:
            return i

    return result


if __name__ == '__main__':
    print(jump_search([1, 3, 5, 7, 9], 5))
    print(jump_search([1, 1, 1, 3, 5, 5, 5, 7, 9, 9, 9], 5))
    print(jump_search([1, 1, 1, 3, 5, 5, 5, 7, 9, 9, 9], 10))
    print(jump_search([1, 1, 1, 1, 1], 1))
    print(jump_search([-1, -1, 0, 0, 1, 1], 0))


# alt
def jump_search(nums, target):
    n = len(nums)
    block_size = floor(sqrt(n))
    left, right = n - block_size, n - 1

    while nums[left] > target:
        right = left - 1
        left = max(left - block_size, 0)

        if right < 0:
            return -1

    for i in range(right, left - 1, -1):
        if nums[i] == target:
            return i

    return -1


# alt
def jump_search(nums, target):
    n = len(nums)
    block = int(n ** 0.5)
    left, right = block - 1, n - 1

    while nums[left] > target and right > 0:
        right = left - 1
        left = max(0, left - block)

    for i in range(right, left - 1, -1):
        if nums[i] == target:
            return i

    return -1
