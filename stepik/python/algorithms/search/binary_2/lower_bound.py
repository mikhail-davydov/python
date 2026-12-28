def lower_bound(nums: list[int], target: int) -> int:
    min_idx = -1
    left, right = 0, len(nums) - 1
    while left <= right:
        middle = left + (right - left) // 2
        item = nums[middle]
        if item == target and (middle < min_idx or min_idx == -1):
            min_idx = middle
        if item < target:
            left = middle + 1
        else:
            right = middle - 1

    return min_idx


if __name__ == "__main__":
    print(lower_bound([10, 11, 12, 13, 14, 15], 14))  # 4
    print(lower_bound([10, 11, 12, 13, 14, 15], 20))  # -1
    print(lower_bound([10, 11, 12, 12, 12, 13], 12))  # 2
    print(lower_bound([1, 1, 1, 1, 1], 1))  # 0


# alt
def lower_bound(nums, target):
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


# alt
def lower_bound(nums, target):
    left, right = 0, len(nums) - 1
    result = -1

    while left <= right:
        middle = (left + right) // 2
        elem = nums[middle]

        if elem < target:
            left = middle + 1
        elif elem > target:
            right = middle - 1
        else:
            result = middle
            right = middle - 1

    return result
