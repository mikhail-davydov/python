def binary_search(nums: list[int], target: int) -> int:
    reverse = nums[0] - nums[-1] > 0
    left, right = 0, len(nums) - 1

    while left <= right:
        middle = left + (right - left) // 2
        item = nums[middle]

        if item == target:
            return middle

        condition = item > target if reverse else item < target
        if condition:
            left = middle + 1
        else:
            right = middle - 1

    return -1


if __name__ == '__main__':
    print(binary_search([10, 20, 30, 40, 50], 20))  # 1
    print(binary_search([50, 40, 30, 20, 10], 20))  # 3
    print(binary_search([10, 20, 30, 40, 50], 25))  # -1


# alt
def binary_search(nums, target):
    left, right = 0, len(nums) - 1
    ascending = nums[left] < nums[right]

    while left <= right:
        middle = (left + right) // 2
        if nums[middle] == target:
            return middle
        if (nums[middle] < target) == ascending:
            left = middle + 1
        else:
            right = middle - 1

    return -1


# alt
from operator import gt, lt
from typing import Callable


def binary_search(nums: list[int], target: int) -> int:
    left, right = 0, len(nums) - 1

    op: Callable[[int, int], bool] = gt if nums[0] > nums[-1] else lt

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            return mid

        if op(nums[mid], target):
            left = mid + 1

        else:
            right = mid - 1

    return -1
