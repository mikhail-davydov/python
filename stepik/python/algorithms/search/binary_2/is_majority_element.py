def lower_bound(nums: list[int], target: int) -> int:
    left, right = 0, len(nums) - 1
    result = len(nums)

    while left <= right:
        middle = (left + right) // 2
        if nums[middle] >= target:
            right = middle - 1
            result = middle
        else:
            left = middle + 1

    return result


def upper_bound(nums: list[int], target: int) -> int:
    left, right = 0, len(nums) - 1
    result = len(nums)

    while left <= right:
        middle = (left + right) // 2
        if nums[middle] > target:
            right = middle - 1
            result = middle
        else:
            left = middle + 1

    return result


def is_majority_element(nums: list[int], target: int) -> bool:
    left, right = lower_bound(nums, target), upper_bound(nums, target)

    if left == -1:
        return False

    return (right - left + 1) > len(nums) // 2


if __name__ == "__main__":
    print(is_majority_element([1, 1, 1, 2, 2], 1))
    print(is_majority_element([1, 1, 1, 2, 2, 2], 1))
    print(is_majority_element([1], 1))
    print(is_majority_element([1, 2, 3], 1))  # False
    print(is_majority_element([1, 1, 2, 2, 2, 2, 3, 3], 2))  # False


# alt
from bisect import bisect_left


def is_majority_element(nums: list, target: int) -> bool:
    n = len(nums)
    start = bisect_left(nums, target)
    return start + n // 2 < n and target == nums[start + n // 2]
